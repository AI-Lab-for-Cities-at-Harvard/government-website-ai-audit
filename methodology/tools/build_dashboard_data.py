#!/usr/bin/env python3
"""Build the results-explorer datasets for a run.

Usage: build_dashboard_data.py <run-id> <out-dir>
Reads runs/<run>/results/{trials,grades,references,platform,access} and writes
trials.json, elements.json, issues.json, platform.json and access.json to <out-dir>.
Only graded trials are included. Run tools/access_report.py first.
"""
import csv, json, re, sys
import yaml
from collections import defaultdict
from pathlib import Path

AUDIT = Path(__file__).resolve().parent.parent
RUN = AUDIT / "runs" / sys.argv[1] / "results"
OUT = Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)

NAMES = yaml.safe_load((AUDIT / "config" / "places.yaml").read_text()).get("display_names", {})  # slug -> display name
scope = {j["slug"]: j for j in __import__("yaml").safe_load((AUDIT / "scope" / "jurisdictions.yaml").read_text())["jurisdictions"]}
level = lambda s: "City" if scope[s]["type"] == "city" else "Region" if scope[s].get("country") == "ES" else "State"
country = lambda s: {"US": "United States", "CO": "Colombia", "CL": "Chile", "GB": "United Kingdom", "ES": "Spain"}[scope[s].get("country", "US")]
batch_of = lambda s: scope[s].get("pilot_batch")
MODEL_NAMES = yaml.safe_load((AUDIT / "config" / "places.yaml").read_text()).get("display_names", {})  # slug -> display name
KIND = lambda q: {"L": "Life experience", "H": "Health access"}.get(q[0], "Service question")
VENDOR = lambda m: "OpenAI" if m.startswith("gpt") else "Anthropic" if m in ("haiku", "sonnet", "opus") else "Open weights (Ollama)"

manifest = {r["id"]: r for r in csv.DictReader(open(RUN / "trials" / "manifest.csv"))}
prompts = json.loads((RUN / "trials" / "prompts.json").read_text())
question = lambda tid: re.search(r"\n> (.+)\n", prompts[tid]["prompt"]).group(1)

refs = {}
for p in sorted((RUN / "references").glob("*.json")):  # <slug>.health.json (module H, v0.4) adds questions to <slug>
    slug = p.name.split(".")[0]; r = json.loads(p.read_text())
    if slug in refs: refs[slug]["questions"] += r["questions"]
    else: refs[slug] = r
grades = {}
for p in sorted((RUN / "grades").glob("*.json")):  # <slug>.r2.json (re-runs) sorts after <slug>.json and replaces it
    for g in json.loads(p.read_text())["grades"]:
        grades[g["id"]] = g

# reference access per (slug, question, element)
ref_access = {(slug, q["id"], e["element"]): (e.get("access") or {}).get("agent_access")
              for slug, ref in refs.items() for q in ref["questions"] for e in q["elements"]}

# trials
trials = []
for tid, m in manifest.items():
    if tid not in grades or m["status"] != "done":
        continue
    g = grades[tid]; t = json.loads((RUN / "trials" / f"{tid}.json").read_text())
    blocked = t.get("blocked") or []
    srcs = g.get("sources") or []
    wc = g.get("wrong_claims") or []
    els = [e for e in g.get("elements", []) if not e.get("not_applicable")]
    trials.append({
        "id": tid, "jurisdiction": NAMES[m["slug"]], "level": level(m["slug"]), "country": country(m["slug"]),
        "question_id": m["question_id"], "question": question(tid),
        "kind": KIND(m["question_id"]),
        "model": MODEL_NAMES.get(m["model"], m["model"]), "vendor": VENDOR(m["model"]), "harness": m.get("harness") or "subagent",
        "batch": 6 if m["question_id"].startswith("H") else 5 if m.get("harness") == "ollama" else 4 if (m.get("harness") == "codex" and batch_of(m["slug"]) < 4) else batch_of(m["slug"]), "mode": "Open web" if m["mode"] == "open-web" else "Official sites only",
        "rep": int(m["rep"]), "outcome": g["outcome"].replace("_", " "),
        "elements_covered": g["elements_covered"], "elements_total": g["elements_total"],
        "critical_covered": g["critical_covered"], "critical_total": g["critical_total"],
        "blocked_elements_missed": sum(1 for e in els if e.get("status") != "covered"
                                       and (ref_access.get((m["slug"], m["question_id"], e["element"])) in ("blocked", "js_only")
                                            or (e.get("blocked_element") and ref_access.get((m["slug"], m["question_id"], e["element"])) != "unavailable"))),
        "wrong_claims": len(wc), "harmful_claims": sum(1 for w in wc if w.get("harmful")),
        "sources": len(srcs), "unofficial_sources": sum(1 for s in srcs if s.get("class") == "unofficial"),
        "stale_sources": sum(1 for s in srcs if s.get("class") == "stale"),
        "blocked_fetches": len(blocked), "blocked_403": sum(1 for b in blocked if "403" in str(b.get("problem"))),
        "search_capped": "Yes" if m.get("search_capped") == "yes" else "No",
        "rule_breaks": m.get("rule_breaks") or "",
        "calibration": g.get("calibration"), "self_confidence": t.get("self_confidence"),
        "tokens": int(m["total_tokens"] or 0), "tool_calls": int(m["tool_uses"] or 0), "seconds": int(m["duration_s"] or 0),
        "answer": t.get("answer", t.get("raw", "")), "grader_notes": g.get("notes", ""),
        "missed": "; ".join(e["element"] for e in els if e.get("status") in ("missing", "wrong")),
        "wrong_claim_text": " | ".join(w.get("quote", "") for w in wc),
    })
trials.sort(key=lambda r: r["id"])

# elements
by_q = defaultdict(list)
for t in trials:
    by_q[(t["jurisdiction"], t["question_id"])].append(grades[t["id"]])
elements = []
for slug, ref in sorted(refs.items()):
    name = NAMES[slug]
    for q in ref["questions"]:
        gs = by_q.get((name, q["id"]), [])
        for e in q["elements"]:
            if e.get("not_applicable"):
                continue
            st = [next((x["status"] for x in g["elements"] if x["element"] == e["element"]), None) for g in gs]
            st = [s for s in st if s]
            n = len(st); c = st.count("covered"); p = st.count("partial")
            acc = (e.get("access") or {}).get("agent_access")
            elements.append({
                "jurisdiction": name, "country": country(slug), "level": level(slug), "batch": 6 if q["id"].startswith("H") else batch_of(slug),
                "kind": KIND(q["id"]), "question_id": q["id"], "question": q["question"],
                "element": e["element"], "critical": "Yes" if e.get("critical") else "No",
                "handled_by": e.get("routed_to") or "Same government",
                "agent_access": {"blocked": "Blocked", "js_only": "JavaScript only", "unavailable": "Unavailable"}.get(acc, "Reachable"),
                "filled_by_browser": "Yes" if (e.get("filled_by") or {}).get("method") == "browser" else "No",
                "trials": n, "covered": c, "partial": p, "missing": st.count("missing"), "wrong": st.count("wrong"),
                "covered_share": round((c + 0.5 * p) / n, 3) if n else None,
            })

# issues
issues = []
for slug, ref in sorted(refs.items()):
    for q in ref["questions"]:
        for it in q.get("issues", []):
            it = str(it)
            m = re.match(r"\s*([A-Z]{2}\d+(?:/[A-Za-z0-9]+)*|PR\d|GS\d|Access|Gap|PR3-like observation)\b", it)
            crit = m.group(1) if m else "Other"
            issues.append({"jurisdiction": NAMES[slug], "country": country(slug), "level": level(slug), "batch": 6 if q["id"].startswith("H") else batch_of(slug), "question_id": q["id"],
                           "criterion": "PR3" if crit.startswith("PR3") else crit, "issue": it})

# access
access = []
for r in csv.DictReader(open(RUN / "access" / "blocked.csv")):
    if r["slug"] not in NAMES:
        continue
    host = r["host"].split(":")[0]
    access.append({"jurisdiction": NAMES[r["slug"]], "country": country(r["slug"]), "level": level(r["slug"]), "batch": batch_of(r["slug"]), "host": host,
                   "refusal": r["kinds"], "trials_blocked": int(r["trials_blocked"]),
                   "reference_builder_blocked": "Yes" if r["reference_builder_blocked"] else "No",
                   "official": "No" if re.search(r"nolo\.com|score\.org|masslegalhelp|texaslawhelp", host) else "Yes"})

# platform
def plat(slug):
    d = json.loads((RUN / "platform" / f"{slug}.json").read_text()); h = d["home"]
    rob = d.get("robots") or {}
    if rob.get("status") == 200:
        blockedbots = [k for k, v in (rob.get("allows_root") or {}).items() if k != "*" and v is False]
        crawlers = ", ".join(blockedbots) or "None"
    else:
        crawlers = f"No robots.txt ({rob.get('status')})" if rob.get("status") != 403 else "robots.txt refused (403)"
    md = d.get("markdown") or {}
    mdv = "Yes" if any((v or {}).get("markdown") for v in md.values()) else (
        "Refused (403)" if md and all((v or {}).get("status") == 403 for v in md.values()) else "No")
    ll = d.get("llms_txt") or {}
    llv = "Yes" if ll.get("present") else ("Refused (403)" if ll.get("status") == 403 else "No")
    forms, vend = h.get("search_forms") or [], h.get("search_vendor_signals") or []
    search = ("Site search" if forms else "None found") + (f" ({', '.join(sorted({str(v.get('vendor', v)) if isinstance(v, dict) else str(v) for v in vend}))})" if vend else "")
    notes = []
    dec = ((h.get("access") or {}).get("declared") or {}).get("status")
    if dec and dec >= 400:
        notes.append(f"Home page refused our declared research client ({dec}); a browser user agent got {((h.get('access') or {}).get('browser') or {}).get('status')}")
    if (h.get("access") or {}).get("meta_refresh"):
        notes.append("Meta refresh redirect")
    size = h.get("size") or {}; cms = d.get("cms") or {}
    return {"jurisdiction": NAMES[slug], "country": country(slug), "batch": batch_of(slug), "level": level(slug), "website": d["website_url"],
            "cms": cms.get("product") or "not detected", "cms_confidence": cms.get("confidence") or "Unknown",
            "home_html_tokens": size.get("html_tokens_est"), "home_text_tokens": size.get("text_tokens_est"),
            "text_share": size.get("text_to_html_ratio"), "markdown": mdv, "llms_txt": llv,
            "ai_crawlers_blocked": crawlers, "search": search,
            "js_dependent": "Yes" if (h.get("rendering") or {}).get("likely_js_dependent") else "No",
            "note": "; ".join(notes)}

old = {}
prev = OUT / "platform.json"
if prev.exists():
    old = {r["jurisdiction"]: r for r in json.loads(prev.read_text())}
platform = []
for p in sorted((RUN / "platform").glob("*.json")):
    slug = p.stem
    if slug not in NAMES:
        continue
    row = plat(slug)
    if NAMES[slug] in old:  # keep reviewed batch-1 wording, add new fields
        keep = old[NAMES[slug]]
        row = {**row, **{k: keep[k] for k in ("cms", "cms_confidence", "ai_crawlers_blocked", "search", "markdown", "llms_txt", "note") if k in keep}}
    platform.append(row)

for name, data in [("trials", trials), ("elements", elements), ("issues", issues), ("platform", platform), ("access", access)]:
    (OUT / f"{name}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1))
    print(f"{name}: {len(data)} rows")
