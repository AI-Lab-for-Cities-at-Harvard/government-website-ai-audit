#!/usr/bin/env python3
"""Track B platform probe: collect the scriptable platform-readiness evidence for each jurisdiction.

Usage (from the repo root):
    AUDIT_RUN=<run-id> .venv/bin/python website-audit/tools/platform_probe.py [slug ...]

With no slugs, probes every jurisdiction marked `pilot: true` in scope/jurisdictions.yaml.
Writes runs/<run-id>/results/platform/<slug>.json. Extra pages to probe (for example the
reference answers' source pages) can be listed in runs/<run-id>/results/pages/<slug>.txt.

Covers PR1 (CMS signals), PR3, PR4, PR5, PR7, PR8, PR10, llms.txt, and search/chatbot signals.
Token counts are estimates (characters / 4); they are for comparing HTML with text, not billing.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.robotparser
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlparse

import httpx
import lxml.html
import yaml

AUDIT = Path(__file__).resolve().parent.parent
DECLARED_UA = "GovWebsiteAudit/0.1 (research audit of government website readiness for AI agents)"
BROWSER_UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/128.0 Safari/537.36")
AI_AGENTS = ["GPTBot", "ChatGPT-User", "OAI-SearchBot", "ClaudeBot", "Claude-User", "Claude-SearchBot",
             "anthropic-ai", "PerplexityBot", "Perplexity-User", "Google-Extended", "CCBot",
             "Applebot-Extended", "Bytespider", "meta-externalagent"]
PAUSE = 1.0  # seconds between requests to the same site

CMS_RULES = [  # (product, signal name, regex over html, header or cookie text)
    ("Drupal", "drupal asset path", r"/sites/(default|[\w.-]+)/files/|/core/misc/drupal|drupalSettings|data-drupal-"),
    ("Drupal", "drupal header", r"x-drupal-(cache|dynamic-cache)|x-generator:\s*drupal"),
    ("Drupal", "drupal session cookie", r"\bS?SESS[0-9a-f]{32}"),
    ("WordPress", "wordpress asset path", r"/wp-content/|/wp-includes/|wp-json"),
    ("Adobe Experience Manager", "aem clientlibs", r"/etc\.clientlibs/|/content/dam/|/libs/granite/"),
    ("Sitecore", "sitecore path", r"/-/media/|sitecore|/~/media/"),
    ("CivicPlus", "civicplus signal", r"civicplus|/DocumentCenter/|/CivicAlerts\.aspx"),
    ("Granicus govAccess", "granicus signal", r"govaccess|granicus\.com/|vision\s*internet"),
    ("Revize", "revize signal", r"revize"),
    ("Liferay", "liferay signal", r"liferay|/o/frontend-js"),
    ("ServiceNow", "servicenow signal", r"servicenow|service-now\.com"),
    ("Salesforce Experience Cloud", "salesforce signal", r"force\.com|/s/sfsites/|lightning"),
    ("Next.js", "next.js framework", r"__NEXT_DATA__|/_next/static/"),
    ("Gatsby", "gatsby framework", r"___gatsby|/page-data/"),
]
CHATBOT_RULES = [r"chatbot", r"kore\.ai|korebots", r"liveperson|lpcdn", r"ada\.support|ada-embed",
                 r"intercom", r"drift\.com", r"embeddedservice|salesforce-chat", r"botframework|webchat",
                 r"amazon-?lex", r"copilot", r"yellow\.ai", r"chat-widget|chatwidget", r"genesys"]


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Client:
    def __init__(self) -> None:
        self.http = httpx.Client(follow_redirects=True, timeout=25, http2=False)
        self.calls = 0

    def get(self, url: str, ua: str = DECLARED_UA, accept: str | None = None) -> dict:
        headers = {"User-Agent": ua}
        if accept:
            headers["Accept"] = accept
        self.calls += 1
        time.sleep(PAUSE)
        try:
            r = self.http.get(url, headers=headers)
        except httpx.HTTPError as e:
            return {"url": url, "error": f"{type(e).__name__}: {e}"[:300], "status": None, "text": "",
                    "headers": {}, "final_url": url, "retrieved": now()}
        return {"url": url, "final_url": str(r.url), "status": r.status_code,
                "headers": {k.lower(): v for k, v in r.headers.items()},
                "redirects": [str(h.url) for h in r.history], "text": r.text, "retrieved": now()}


def keep_headers(h: dict) -> dict:
    wanted = ("server", "content-type", "last-modified", "vary", "link", "x-generator", "x-powered-by",
              "x-drupal-cache", "x-drupal-dynamic-cache", "cache-control", "cf-ray", "x-cache",
              "x-akamai-transformed", "x-amz-cf-id", "content-length")
    return {k: v for k, v in h.items() if k in wanted}


def visible_text(doc: lxml.html.HtmlElement) -> str:
    doc = lxml.html.fromstring(lxml.html.tostring(doc))
    for bad in doc.xpath("//script|//style|//noscript|//template|//svg"):
        bad.getparent().remove(bad)
    return re.sub(r"\s+", " ", doc.text_content()).strip()


def main_text(doc: lxml.html.HtmlElement) -> str:
    for xp in ("//main", "//*[@role='main']", "//article", "//*[@id='main-content']", "//*[@id='content']"):
        nodes = doc.xpath(xp)
        if nodes:
            return visible_text(nodes[0])
    return ""


def fetch_page(c: Client, url: str) -> tuple[dict, dict, lxml.html.HtmlElement | None]:
    """Fetch with the declared client; on block, retry once as a browser to tell blocking from outage.
    Follows one meta refresh. Returns (access record, response used, parsed doc)."""
    access: dict = {"declared": None, "browser": None, "meta_refresh": None}
    r = c.get(url)
    access["declared"] = {"status": r["status"], "final_url": r["final_url"], "error": r.get("error")}
    used = r
    if r["status"] in (401, 403, 429, 503) or r["status"] is None:
        b = c.get(url, ua=BROWSER_UA)
        access["browser"] = {"status": b["status"], "final_url": b["final_url"], "error": b.get("error"),
                             "note": "retried once with a browser user agent to separate blocking from outage"}
        if b["status"] == 200:
            used = b
    doc = None
    if used.get("text") and "html" in used["headers"].get("content-type", "html"):
        try:
            doc = lxml.html.fromstring(used["text"])
        except Exception:
            doc = None
        if doc is not None:
            refresh = doc.xpath("//meta[translate(@http-equiv,'REFRESH','refresh')='refresh']/@content")
            if refresh and "url=" in refresh[0].lower():
                target = urljoin(used["final_url"], refresh[0].split("=", 1)[1].strip(" '\""))
                access["meta_refresh"] = {"target": target, "insecure_http": target.startswith("http://")}
                r2 = c.get(target, ua=DECLARED_UA if used is r else BROWSER_UA)
                if r2["status"] == 200:
                    used = r2
                    doc = lxml.html.fromstring(r2["text"]) if r2["text"] else None
    return access, used, doc


def page_profile(c: Client, url: str) -> dict:
    access, r, doc = fetch_page(c, url)
    out: dict = {"url": url, "final_url": r["final_url"], "status": r["status"], "retrieved": r["retrieved"],
                 "access": access, "headers": keep_headers(r["headers"])}
    if doc is None:
        return out
    html = r["text"]
    text = visible_text(doc)
    main = main_text(doc)
    scripts = doc.xpath("//script")
    out["size"] = {
        "html_chars": len(html), "text_chars": len(text), "main_text_chars": len(main),
        "html_tokens_est": len(html) // 4, "text_tokens_est": len(text) // 4,
        "text_to_html_ratio": round(len(text) / max(len(html), 1), 4),
    }
    out["rendering"] = {  # PR4
        "script_tags": len(scripts),
        "has_main_landmark": bool(doc.xpath("//main|//*[@role='main']")),
        "spa_root_empty": bool(doc.xpath("//div[@id='root' or @id='app' or @id='__next'][not(normalize-space())]")),
        "likely_js_dependent": len(text) < 600 and len(scripts) > 5,
    }
    out["title"] = (doc.findtext(".//title") or "").strip()[:200]
    out["lang"] = doc.get("lang")
    out["hreflang"] = sorted(set(doc.xpath("//link[@rel='alternate'][@hreflang]/@hreflang")))[:30]
    out["translate_widget"] = bool(re.search(r"translate\.google|gtranslate|weglot|localize\.js|translate-widget",
                                             html, re.I))
    out["generator"] = doc.xpath("//meta[translate(@name,'GENERATOR','generator')='generator']/@content")
    out["last_modified_header"] = r["headers"].get("last-modified")
    dates = re.findall(r"(?:last\s+(?:updated|modified|reviewed)|updated(?:\s+on)?)[:\s]*([A-Z][a-z]+\.? \d{1,2},? \d{4}|\d{1,2}/\d{1,2}/\d{2,4}|\d{4}-\d{2}-\d{2})",
                       text, re.I)
    out["visible_dates"] = dates[:5]  # PR7, GS4
    out["reviewed_label"] = bool(re.search(r"last\s+reviewed", text, re.I))
    # PR8 structured data
    types: list[str] = []
    for block in doc.xpath("//script[@type='application/ld+json']/text()"):
        types += re.findall(r'"@type"\s*:\s*"([^"]+)"', block)
    types += [t.rsplit("/", 1)[-1] for t in doc.xpath("//*[@itemtype]/@itemtype")]
    out["structured_data_types"] = sorted(set(types))
    # PR10 markdown discovery in the page itself
    out["markdown_alternate_link"] = doc.xpath("//link[@rel='alternate'][contains(@type,'markdown')]/@href")
    out["link_header"] = r["headers"].get("link")
    # PR6 search and chatbot signals
    forms = []
    for f in doc.xpath("//form[.//input[@type='search' or contains(@name,'search') or @name='q' or @name='keys' or @name='query' or @name='s']]"):
        name = f.xpath(".//input[@type='search' or contains(@name,'search') or @name='q' or @name='keys' or @name='query' or @name='s']/@name")
        forms.append({"action": urljoin(r["final_url"], f.get("action") or ""), "method": (f.get("method") or "get").lower(),
                      "param": name[0] if name else None})
    out["search_forms"] = forms[:3]
    out["search_vendor_signals"] = sorted({m.lower() for m in re.findall(
        r"(coveo|algolia|elastic|swiftype|searchstax|funnelback|addsearch|google\s?cse|cse\.google|search\.gov|bing|yext|lucidworks|solr)",
        html, re.I)})
    out["chatbot_signals"] = sorted({p for p in CHATBOT_RULES if re.search(p, html, re.I)})
    # PR1 CMS signals
    blob = html + "\n" + "\n".join(f"{k}: {v}" for k, v in r["headers"].items())
    signals = [(prod, sig) for prod, sig, rx in CMS_RULES if re.search(rx, blob, re.I)]
    out["cms_signals"] = [{"product": p, "signal": s} for p, s in signals]
    if out["generator"]:
        out["cms_signals"].append({"product": out["generator"][0], "signal": "generator meta tag"})
    out["pdf_links"] = len(doc.xpath("//a[contains(translate(@href,'PDF','pdf'),'.pdf')]"))
    return out


def markdown_probe(c: Client, url: str) -> dict:
    """PR5 and PR10: try the common ways a site serves Markdown."""
    parsed = urlparse(url)
    path = parsed.path.rstrip("/") or ""
    candidates = {
        "md_suffix": f"{parsed.scheme}://{parsed.netloc}{path or '/index'}.md",
        "format_param": f"{url}{'&' if '?' in url else '?'}_format=markdown",
    }
    out: dict = {}
    for name, u in candidates.items():
        r = c.get(u)
        ct = r["headers"].get("content-type", "")
        is_md = r["status"] == 200 and ("markdown" in ct or (ct.startswith("text/plain") and r["text"].lstrip().startswith("#")))
        out[name] = {"url": u, "status": r["status"], "content_type": ct, "markdown": is_md,
                     "tokens_est": len(r["text"]) // 4 if is_md else None}
    r = c.get(url, accept="text/markdown, text/html;q=0.5")
    ct = r["headers"].get("content-type", "")
    out["accept_negotiation"] = {"status": r["status"], "content_type": ct, "markdown": "markdown" in ct,
                                 "vary": r["headers"].get("vary"),
                                 "tokens_est": len(r["text"]) // 4 if "markdown" in ct else None}
    out["available"] = any(v.get("markdown") for v in out.values() if isinstance(v, dict))
    return out


def robots_probe(c: Client, base: str) -> dict:
    r = c.get(urljoin(base, "/robots.txt"))
    out: dict = {"status": r["status"], "retrieved": r["retrieved"]}
    if r["status"] != 200 or "<html" in r["text"][:500].lower():
        out["note"] = "no robots.txt served (or an HTML page was returned)"
        return out
    rp = urllib.robotparser.RobotFileParser()
    rp.parse(r["text"].splitlines())
    out["allows_root"] = {a: rp.can_fetch(a, urljoin(base, "/")) for a in ["*", *AI_AGENTS]}
    named = [a for a in AI_AGENTS if re.search(rf"user-agent:\s*{re.escape(a)}\b", r["text"], re.I)]
    out["ai_agents_named"] = named
    out["sitemaps"] = re.findall(r"(?im)^\s*sitemap:\s*(\S+)", r["text"])
    out["excerpt"] = r["text"][:1500]
    out["lines"] = len(r["text"].splitlines())
    return out


def sitemap_probe(c: Client, base: str, listed: list[str]) -> dict:
    url = listed[0] if listed else urljoin(base, "/sitemap.xml")
    r = c.get(url)
    out: dict = {"url": url, "status": r["status"], "from_robots": bool(listed)}
    if r["status"] == 200 and "<" in r["text"][:200]:
        lastmods = re.findall(r"<lastmod>\s*([^<\s]+)\s*</lastmod>", r["text"])
        out.update({"is_index": "<sitemapindex" in r["text"][:2000], "entries": r["text"].count("<loc>"),
                    "lastmod_count": len(lastmods), "lastmod_max": max(lastmods) if lastmods else None,
                    "lastmod_min": min(lastmods) if lastmods else None})
    return out


def llms_probe(c: Client, base: str) -> dict:
    r = c.get(urljoin(base, "/llms.txt"))
    ct = r["headers"].get("content-type", "")
    present = r["status"] == 200 and "html" not in ct and len(r["text"].strip()) > 0
    return {"status": r["status"], "content_type": ct, "present": present,
            "chars": len(r["text"]) if present else 0, "excerpt": r["text"][:800] if present else None}


def summarize_cms(pages: list[dict]) -> dict:
    by_product: dict[str, set] = {}
    for p in pages:
        for s in p.get("cms_signals", []):
            by_product.setdefault(s["product"], set()).add(s["signal"])
    if not by_product:
        return {"product": "not detected", "confidence": "Unknown", "signals": {}}
    frameworks = {"Next.js", "Gatsby"}
    ranked = sorted(by_product.items(), key=lambda kv: (kv[0] in frameworks, -len(kv[1])))
    product, sigs = ranked[0]
    conf = "High" if len(sigs) >= 2 else "Medium"
    return {"product": product, "confidence": conf,
            "signals": {k: sorted(v) for k, v in by_product.items()},
            "note": "Automated signals only; confirm manually. 'not detected' never means 'no CMS'."}


def probe(entry: dict, extra_pages: list[str]) -> dict:
    c = Client()
    home_url = entry["website_url"]
    home = page_profile(c, home_url)
    base = f"{urlparse(home['final_url']).scheme}://{urlparse(home['final_url']).netloc}"
    robots = robots_probe(c, base)
    result = {
        "slug": entry["slug"], "name": entry["name"], "type": entry["type"], "website_url": home_url,
        "probe_version": "0.1", "methodology_version": "v0.1", "started": now(),
        "user_agent_declared": DECLARED_UA,
        "home": home,
        "robots": robots,
        "sitemap": sitemap_probe(c, base, robots.get("sitemaps", [])),
        "llms_txt": llms_probe(c, base),
        "markdown": markdown_probe(c, home["final_url"]),
        "pages": [page_profile(c, u) for u in extra_pages],
    }
    result["cms"] = summarize_cms([home, *result["pages"]])
    result["requests"] = c.calls
    result["finished"] = now()
    return result


def main(argv: list[str]) -> int:
    run = os.environ.get("AUDIT_RUN")
    if not run:
        print("Set AUDIT_RUN=<run-id> so the probe cannot overwrite a finished run.", file=sys.stderr)
        return 2
    run_dir = AUDIT / "runs" / run
    if not (run_dir / "run.yaml").exists():
        print(f"{run_dir}/run.yaml not found", file=sys.stderr)
        return 2
    entries = yaml.safe_load((AUDIT / "scope" / "jurisdictions.yaml").read_text())["jurisdictions"]
    chosen = [e for e in entries if (e["slug"] in argv if argv else e.get("pilot"))]
    out_dir = run_dir / "results" / "platform"
    out_dir.mkdir(parents=True, exist_ok=True)
    for e in chosen:
        pages_file = run_dir / "results" / "pages" / f"{e['slug']}.txt"
        extra = [l.strip() for l in pages_file.read_text().splitlines() if l.strip() and not l.startswith("#")] \
            if pages_file.exists() else []
        res = probe(e, extra)
        (out_dir / f"{e['slug']}.json").write_text(json.dumps(res, indent=2))
        h = res["home"]
        print(f"{e['slug']:<15} home={h['status']} cms={res['cms']['product']}({res['cms']['confidence']}) "
              f"robots={res['robots']['status']} llms={res['llms_txt']['present']} md={res['markdown']['available']} "
              f"pages={len(extra)} requests={res['requests']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
