#!/usr/bin/env python3
"""One row per audited government (PRIVATE: names places; never publish).

Usage: place_table.py <run-id> <dashboard-data-dir> <out.csv> [--threshold 60]
Columns are documented in COLUMNS below and written to <out>.columns.md.
"""
import csv, json, re, sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_trials as rt  # official() test and SCOPE

RUN = rt.AUDIT / "runs" / sys.argv[1] / "results"
DATA, OUT = Path(sys.argv[2]), Path(sys.argv[3])
TH = float(sys.argv[sys.argv.index("--threshold") + 1]) if "--threshold" in sys.argv else 60.0
load = lambda n: json.loads((DATA / f"{n}.json").read_text())
trials, elements, issues, platform, access = (load(n) for n in ("trials", "elements", "issues", "platform", "access"))
NAME2SLUG = {}
for p in sorted((RUN / "references").glob("*.json")):
    d = json.loads(p.read_text()); NAME2SLUG.setdefault(next(t["jurisdiction"] for t in trials if t["id"] and True) if False else None, None)
# map display name -> slug via the manifest
man = {r["id"]: r for r in csv.DictReader(open(RUN / "trials" / "manifest.csv"))}
for t in trials: NAME2SLUG[t["jurisdiction"]] = man[t["id"]]["slug"]
CC = {"United States": "US", "Colombia": "CO", "Chile": "CL", "United Kingdom": "GB", "Spain": "ES"}
REFUSAL = re.compile(r"\b(401|402|403|429)\b|challenge|captcha|refused", re.I)


def pct(ts, num="elements_covered", den="elements_total"):
    d = sum(int(t[den]) for t in ts)
    return round(100 * sum(int(t[num]) for t in ts) / d, 1) if d else ""


refs = {}
for p in sorted((RUN / "references").glob("*.json")):
    slug = p.name.split(".")[0]; d = json.loads(p.read_text())
    refs.setdefault(slug, []).extend(d["questions"])
plat = {p["jurisdiction"]: p for p in platform}
GOVF = RUN / "governance" / "digital_teams.json"
gov = {g["slug"]: g for g in json.loads(GOVF.read_text())} if GOVF.exists() else {}
rows = []
for name in sorted({t["jurisdiction"] for t in trials}):
    slug = NAME2SLUG[name]; sc = rt.SCOPE[slug]; cc = sc.get("country", "US")
    ts = [t for t in trials if t["jurisdiction"] == name]
    # main analysis set: Haiku (claude harness), Sonnet and GPT-6 Luna, first run, core questions
    core = [t for t in ts if t["kind"] != "Health access" and int(t["rep"]) == 1 and t["search_capped"] != "Yes"
            and t["model"] in ("Claude Haiku", "Claude Sonnet", "GPT-6 Luna") and not (t["model"] == "Claude Haiku" and t["harness"] == "subagent")]
    _b = {}
    for t in sorted(core, key=lambda t: int(t["id"][1:])): _b[(t["model"], t["question_id"], t["mode"])] = t
    core = list(_b.values())
    o = [t for t in core if t["mode"] == "Open web"]; f = [t for t in core if t["mode"] == "Official sites only"]
    qs = refs.get(slug, [])
    # domains the complete answer depends on (from the answer keys' cited sources)
    hosts = set()
    for q in qs:
        for e in q["elements"]:
            for u in [e.get("source_url")] + list(e.get("supporting_urls") or []):
                if u and str(u).startswith("http"): hosts.add(urlparse(u).netloc.lower().removeprefix("www."))
    for p_ in sorted((RUN / "references").glob(f"{slug}*.json")):
        if p_.name.split(".")[0] != slug: continue
        for u in json.loads(p_.read_text()).get("source_pages", []):
            if str(u).startswith("http"): hosts.add(urlparse(u).netloc.lower().removeprefix("www."))
    off_hosts = {h for h in hosts if rt.official("https://" + h, cc)}
    refused = {a["host"].removeprefix("www.") for a in access if a["jurisdiction"] == name and REFUSAL.search(str(a["refusal"]))
               and not re.search(r"ECONNREFUSED|connection_refused", str(a["refusal"])) and rt.official("https://" + a["host"], cc)}
    refused_dep = off_hosts & refused
    els = [e for e in elements if e["jurisdiction"] == name]
    blocked_steps = sum(e["agent_access"] in ("Blocked", "JavaScript only") for e in els)
    unavailable_steps = sum(e["agent_access"] == "Unavailable" for e in els)
    home = urlparse(sc["website_url"]).netloc.lower().removeprefix("www.")
    pl = plat.get(name, {})
    iss = [i for i in issues if i["jurisdiction"] == name]
    lq = [q for q in qs if q["id"].startswith("L")]
    model_pct = lambda m, mode: pct([t for t in core if t["model"] == m and t["mode"] == mode])
    pct_dep_refused = round(100 * len(refused_dep) / len(off_hosts), 1) if off_hosts else ""
    rows.append({
        "government": name, "slug": slug, "country": {"US": "United States", "CO": "Colombia", "CL": "Chile", "GB": "United Kingdom", "ES": "Spain"}[cc],
        "regional_or_city": "City" if sc["type"] == "city" else "Regional (state or autonomous community)",
        "language_asked": "Spanish" if cc in ("CO", "CL", "ES") else "English", "pilot_batch": sc.get("pilot_batch"),
        f"blocks_ai_over_{int(TH)}pct": "Yes" if pct_dep_refused != "" and pct_dep_refused > TH else "No",
        "pct_official_domains_refusing_ai": pct_dep_refused,
        "official_domains_refusing_ai": len(refused_dep),
        "number_of_domains": len(hosts), "number_of_official_domains": len(off_hosts),
        "home_site_refused_ai": "Yes" if home in {h.removeprefix("www.") for h in refused} or str(pl.get("note", "")).startswith("Home page refused") else "No",
        "pct_answer_steps_behind_block": round(100 * blocked_steps / len(els), 1) if els else "",
        "pct_answer_steps_site_down": round(100 * unavailable_steps / len(els), 1) if els else "",
        "has_cms": ("Yes" if pl.get("cms") not in (None, "not detected") else "No") if pl else "not probed",
        "cms_product": pl.get("cms", "not probed"),
        "percentage_gov_only": pct(f), "percentage_web_only": pct(o),
        "gap_points": round(pct(o) - pct(f), 1) if o and f else "",
        "critical_pct_gov_only": pct(f, "critical_covered", "critical_total"), "critical_pct_web_only": pct(o, "critical_covered", "critical_total"),
        "haiku_gov_only": model_pct("Claude Haiku", "Official sites only"), "haiku_web": model_pct("Claude Haiku", "Open web"),
        "sonnet_gov_only": model_pct("Claude Sonnet", "Official sites only"), "sonnet_web": model_pct("Claude Sonnet", "Open web"),
        "gpt6_luna_gov_only": model_pct("GPT-6 Luna", "Official sites only"), "gpt6_luna_web": model_pct("GPT-6 Luna", "Open web"),
        "life_experience_pct_web": pct([t for t in o if t["kind"] == "Life experience"]), "service_question_pct_web": pct([t for t in o if t["kind"] == "Service question"]),
        "graded_answers": len(ts), "wrong_answers": sum(t["outcome"] == "wrong" for t in ts), "correct_answers": sum(t["outcome"] == "correct" for t in ts),
        "pct_web_answers_citing_unofficial": round(100 * sum(int(t["unofficial_sources"]) > 0 for t in o) / len(o), 1) if o else "",
        "answer_key_steps": len(els), "journey_pages_for_life_experiences": f"{sum(1 for q in lq if (q.get('journey_page') or {}).get('exists') is True)} of {len(lq)}",
        "issues_outdated": sum(i["criterion"].startswith("CA6") for i in iss), "issues_conflicting": sum(i["criterion"].startswith("CA7") for i in iss),
        "issues_pdf_only": sum(i["criterion"].startswith("CA3") for i in iss), "issues_other_language": sum(i["criterion"].startswith("CA8") for i in iss),
        "markdown_available": pl.get("markdown", "not probed"), "llms_txt": pl.get("llms_txt", "not probed"),
        "robots_blocks_named_ai_crawlers": pl.get("ai_crawlers_blocked", "not probed"),
        "health_module": "Yes" if any(t["kind"] == "Health access" for t in ts) else "No",
        **{k: gov.get(slug, {}).get(k, {}).get("value", "not researched") for k in ("digital_services_team", "content_roles", "chief_digital_or_data_officer", "content_policy")},
        "gov_only_beats_web": ("Yes" if pct(f) > pct(o) else "No") if o and f else "",
        "gov_only_over_50pct": ("Yes" if pct(f) > 50 else "No") if f else "",
    })
OUT.parent.mkdir(parents=True, exist_ok=True)
with open(OUT, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
COLUMNS = f"""# Columns of {OUT.name} (PRIVATE: one row per audited government)

- **blocks_ai_over_{int(TH)}pct**: Yes when more than {int(TH)}% of the official domains the complete answer depends on refused an AI agent (401/402/403/429, bot challenge or CAPTCHA) during the audit. Connection failures and outages don't count.
- **pct_official_domains_refusing_ai / official_domains_refusing_ai**: the share and count behind that flag.
- **number_of_domains**: distinct web hosts cited as sources in the government's answer key, at every level of government. **number_of_official_domains** counts those that pass the official-domain test.
- **home_site_refused_ai**: the government's main website refused an AI agent or the declared research client.
- **pct_answer_steps_behind_block**: share of answer-key steps whose official source refused agents (or only rendered with JavaScript).
- **pct_answer_steps_site_down**: share of answer-key steps whose official source was down or unreachable (not a refusal).
- **has_cms / cms_product**: content management system detected by the platform probe ("not detected" can mean a custom or unrecognised platform).
- **percentage_gov_only / percentage_web_only**: share of answer-key steps covered, official sites only vs open web; main analysis set (Claude Haiku, Claude Sonnet, GPT-6 Luna, first run, core questions), so every government is measured by the same models. **gap_points** is the difference.
- **critical_pct_***: the same for critical steps only.
- **sonnet_* / gpt6_luna_***: the same per model, where run.
- **life_experience_pct_web / service_question_pct_web**: open-web coverage by question type.
- **pct_web_answers_citing_unofficial**: open-web answers citing at least one unofficial source.
- **issues_***: counts of answer-key observations by criterion: CA6 outdated, CA7 conflicting, CA3 PDF or other non-HTML only, CA8 other language only.
- **gov_only_beats_web**: Yes when official sites alone scored higher than the open web.
- **gov_only_over_50pct**: Yes when official sites alone covered more than 50% of the answer steps.
- **digital_services_team, content_roles, chief_digital_or_data_officer, content_policy**: public evidence from governance/digital_teams.json. "yes" = a page we opened confirmed it; "unclear" = partial or unverifiable evidence; "not_found" = searched, nothing found (not proof of absence).
- Small samples: most governments have 12–24 answers, so per-government percentages are noisy (two identical runs differed by a median of 11 points).
"""
(OUT.parent / (OUT.stem + ".columns.md")).write_text(COLUMNS)
print(f"{len(rows)} rows -> {OUT}")
