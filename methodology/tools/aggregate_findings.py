#!/usr/bin/env python3
"""Aggregate, place-free findings for publication.

Usage: aggregate_findings.py <run-id> <dashboard-data-dir> <out-dir>

Reads the dashboard datasets written by build_dashboard_data.py (trials, elements, issues, platform, access)
plus the run's grades and references, and writes to <out-dir>:
  findings_tables.json   every figure used in the findings text, with its n
  findings_tables.md     the same as readable tables
  chart_*.csv            chart-ready series
No jurisdiction name, slug or host is written. Cells with fewer than MIN_N observations are suppressed.
"""
import csv, json, re, sys
from collections import Counter, defaultdict
from pathlib import Path

MIN_N = 20
AUDIT = Path(__file__).resolve().parent.parent
RUN = AUDIT / "runs" / sys.argv[1] / "results"
DATA, OUT = Path(sys.argv[2]), Path(sys.argv[3])
OUT.mkdir(parents=True, exist_ok=True)
load = lambda n: json.loads((DATA / f"{n}.json").read_text())
trials, elements, issues, platform, access = (load(n) for n in ("trials", "elements", "issues", "platform", "access"))

POP = lambda r: {("United States", "State"): "US states", ("United States", "City"): "US cities",
                 ("Colombia", "City"): "Latin American cities", ("Chile", "City"): "Latin American cities",
                 ("United Kingdom", "City"): "UK local authorities", ("Spain", "City"): "Spanish cities",
                 ("Spain", "Region"): "Spanish regions"}[(r["country"], r["level"])]
POPS = ["US states", "US cities", "Latin American cities", "UK local authorities", "Spanish cities", "Spanish regions"]
VENDOR_LABEL = {"Anthropic": "Anthropic (Claude)", "OpenAI": "OpenAI (GPT)", "Open weights (Ollama)": "Open-weight model"}
OPEN, OFF = "Open web", "Official sites only"
core = [t for t in trials if t["kind"] != "Health access"]
health = [t for t in trials if t["kind"] == "Health access"]
# Main analysis set: the three models that answered every core question for every government in both setups.
# Other models, repeat runs and the health module are reported separately.
MAIN_MODELS = ("Claude Haiku", "Claude Sonnet", "GPT-6 Luna")
in_main = lambda t: t["model"] in MAIN_MODELS and not (t["model"] == "Claude Haiku" and t["harness"] == "subagent")
first_all = [t for t in core if int(t["rep"]) == 1 and t["search_capped"] != "Yes"]
def _dedupe(ts):  # one answer per model, government, question and setup (latest trial id wins)
    best = {}
    for t in sorted(ts, key=lambda t: int(t["id"][1:])): best[(t["model"], t["jurisdiction"], t["question_id"], t["mode"])] = t
    return list(best.values())
first = _dedupe([t for t in first_all if in_main(t)])


def share(ts, num="elements_covered", den="elements_total"):
    d = sum(int(t[den]) for t in ts)
    return round(100 * sum(int(t[num]) for t in ts) / d, 1) if d else None


def cell(ts, **kw):
    return {"pct": share(ts, **kw), "n": len(ts)} if len(ts) >= MIN_N else {"pct": None, "n": len(ts), "suppressed": True}


F = {}
# ---------- sample ----------
places = {t["jurisdiction"]: POP(t) for t in trials}
F["sample"] = {
    "places": len(places), "places_by_population": dict(Counter(places.values())),
    "graded_trials": len(trials), "core_trials": len(core), "health_trials": len(health),
    "models": sorted({t["model"] for t in trials}), "vendors": sorted({VENDOR_LABEL[t["vendor"]] for t in trials}),
    "harnesses": sorted({t["harness"] for t in trials}), "questions_core": 6, "questions_health": 3,
    "reference_steps": len([e for e in elements]),
    "trials_by_model": dict(Counter(t["model"] for t in trials)),
    "trials_by_mode": dict(Counter(t["mode"] for t in trials)),
}

# ---------- headline ----------
main_core = first
F["headline"] = {
    "analysis_set": "Claude Haiku, Claude Sonnet and GPT-6 Luna; 39 governments; 6 core questions; both setups; first run",
    "answers": len(main_core),
    "steps_covered_all": cell(main_core), "critical_covered_all": cell(main_core, num="critical_covered", den="critical_total"),
    "correct_answers": sum(t["outcome"] == "correct" for t in main_core), "wrong_answers": sum(t["outcome"] == "wrong" for t in main_core),
    "correct_rate_pct": round(100 * sum(t["outcome"] == "correct" for t in main_core) / len(main_core), 1),
    "wrong_rate_pct": round(100 * sum(t["outcome"] == "wrong" for t in main_core) / len(main_core), 1),
    "harmful_claims": sum(int(t["harmful_claims"]) for t in main_core),
    "missed_steps_behind_block_pct": round(100 * sum(int(t["blocked_elements_missed"]) for t in main_core) /
                                           sum(int(t["elements_total"]) - int(t["elements_covered"]) for t in main_core), 1),
    "all_models_all_runs": {"answers": len(core), "steps_covered": share(core), "wrong_rate_pct": round(100 * sum(t["outcome"] == "wrong" for t in core) / len(core), 1)},
}

# ---------- tool setup: open web vs official, with and without blocks ----------
# question-level: does the reference for (place, question) have any step whose official source refused agents or was down?
blocked_q = defaultdict(bool)
for e in elements:
    if e["agent_access"] in ("Blocked", "JavaScript only"): blocked_q[(e["jurisdiction"], e["question_id"])] = True
for t in first: t["_qblocked"] = blocked_q[(t["jurisdiction"], t["question_id"])]
F["tool_setup"] = {
    "all": {OPEN: cell([t for t in first if t["mode"] == OPEN]), OFF: cell([t for t in first if t["mode"] == OFF])},
    "question_has_blocked_source": {OPEN: cell([t for t in first if t["mode"] == OPEN and t["_qblocked"]]),
                                    OFF: cell([t for t in first if t["mode"] == OFF and t["_qblocked"]])},
    "question_fully_reachable": {OPEN: cell([t for t in first if t["mode"] == OPEN and not t["_qblocked"]]),
                                 OFF: cell([t for t in first if t["mode"] == OFF and not t["_qblocked"]])},
    "by_population": {p: {m: cell([t for t in first if POP(t) == p and t["mode"] == m]) for m in (OPEN, OFF)} for p in POPS},
}

# step-level: coverage of steps behind a block vs reachable steps, by tool setup (from per-trial grades)
grades = {}
for p in sorted((RUN / "grades").glob("*.json")):
    for g in json.loads(p.read_text())["grades"]: grades[g["id"]] = g
acc = {(e["jurisdiction"], e["question_id"], e["element"].strip().lower()): e["agent_access"] for e in elements}
step = defaultdict(lambda: [0.0, 0])
for t in first:
    g = grades.get(t["id"])
    if not g: continue
    for e in g.get("elements", []):
        if e.get("not_applicable") or e.get("status") not in ("covered", "partial", "missing", "wrong"): continue
        a = "Blocked" if (e.get("blocked_element") or acc.get((t["jurisdiction"], t["question_id"], e["element"].strip().lower())) in ("Blocked", "JavaScript only")) else "Reachable"
        k = (t["mode"], a); step[k][0] += {"covered": 1, "partial": .5}.get(e["status"], 0); step[k][1] += 1
F["steps_by_access_and_mode"] = {f"{m} | {a}": {"pct": round(100 * v[0] / v[1], 1), "n_step_grades": v[1]} for (m, a), v in sorted(step.items())}

# ---------- sources cited (unofficial / stale), by tool setup ----------
F["sources_cited"] = {m: {"answers": len(ts := [t for t in first if t["mode"] == m]),
                          "pct_citing_unofficial": round(100 * sum(int(t["unofficial_sources"]) > 0 for t in ts) / len(ts), 1),
                          "pct_citing_stale_official": round(100 * sum(int(t["stale_sources"]) > 0 for t in ts) / len(ts), 1),
                          "mean_sources": round(sum(int(t["sources"]) for t in ts) / len(ts), 1)} for m in (OPEN, OFF)}
F["sources_cited"]["blocked_questions_open_web_pct_citing_unofficial"] = round(100 * sum(int(t["unofficial_sources"]) > 0 for t in first if t["mode"] == OPEN and t["_qblocked"]) / max(1, sum(1 for t in first if t["mode"] == OPEN and t["_qblocked"])), 1)
F["sources_cited"]["reachable_questions_open_web_pct_citing_unofficial"] = round(100 * sum(int(t["unofficial_sources"]) > 0 for t in first if t["mode"] == OPEN and not t["_qblocked"]) / max(1, sum(1 for t in first if t["mode"] == OPEN and not t["_qblocked"])), 1)

# ---------- CMS detected vs not (Foundation 1), official-only mode ----------
cms = {p["jurisdiction"]: p["cms"] not in ("not detected", None) for p in platform if p["jurisdiction"] in places}
F["cms_split"] = {lab: {m: cell([t for t in first if t["jurisdiction"] in cms and cms[t["jurisdiction"]] == flag and t["mode"] == m]) | {"places": sum(1 for v in cms.values() if v == flag)}
                        for m in (OPEN, OFF)} for lab, flag in (("CMS detected", True), ("No CMS detected", False))}

# ---------- question type (Foundation 3) ----------
F["question_type"] = {k: {m: cell([t for t in first if t["kind"] == k and t["mode"] == m]) for m in (OPEN, OFF)}
                      for k in ("Life experience", "Service question")}
jp = [q.get("journey_page", {}).get("exists") for p in (RUN / "references").glob("*.json")
      for q in json.loads(p.read_text())["questions"] if q["id"].startswith("L")]
F["journey_pages"] = {"life_experience_slots": len(jp), "with_journey_page": sum(1 for x in jp if x is True),
                      "without": sum(1 for x in jp if x is False), "unknown": sum(1 for x in jp if x not in (True, False))}

# ---------- models and vendors ----------
paired = defaultdict(dict)
for t in first_all:
    if t["model"] == "Claude Haiku" and t["harness"] == "subagent": continue  # early open-web-only runs; the matched set uses the claude harness
    paired[(t["model"], t["jurisdiction"], t["question_id"])][t["mode"]] = t
F["models"] = {}
for m in sorted({t["model"] for t in first_all}):
    pts = [v for k, v in paired.items() if k[0] == m and OPEN in v and OFF in v]
    if len(pts) < MIN_N: continue
    o = [v[OPEN] for v in pts]; f = [v[OFF] for v in pts]
    F["models"][m] = {"paired_slots": len(pts), OPEN: share(o), OFF: share(f),
                      "wrong_open": sum(t["outcome"] == "wrong" for t in o), "wrong_official": sum(t["outcome"] == "wrong" for t in f),
                      "tool_calls_open": round(sum(t["tool_calls"] for t in o) / len(o), 1), "tool_calls_official": round(sum(t["tool_calls"] for t in f) / len(f), 1)}
# three-way comparison on exactly the same questions in both setups
TRIO = ["Claude Haiku", "Claude Sonnet", "GPT-6 Luna"]
slots3 = {k[1:] for k, v in paired.items() if k[0] == TRIO[0] and OPEN in v and OFF in v}
for m in TRIO[1:]: slots3 &= {k[1:] for k, v in paired.items() if k[0] == m and OPEN in v and OFF in v}
F["three_models"] = {"same_questions": len(slots3)}
for m in TRIO:
    o = [paired[(m,) + k][OPEN] for k in slots3]; f = [paired[(m,) + k][OFF] for k in slots3]
    if not o: continue
    F["three_models"][m] = {OPEN: share(o), OFF: share(f), "gap": round(share(o) - share(f), 1),
                            "critical_open": share(o, "critical_covered", "critical_total"), "critical_official": share(f, "critical_covered", "critical_total"),
                            "wrong_open": sum(t["outcome"] == "wrong" for t in o), "wrong_official": sum(t["outcome"] == "wrong" for t in f),
                            "correct_open": sum(t["outcome"] == "correct" for t in o), "correct_official": sum(t["outcome"] == "correct" for t in f),
                            "tool_calls_open": round(sum(t["tool_calls"] for t in o) / len(o), 1), "tool_calls_official": round(sum(t["tool_calls"] for t in f) / len(f), 1),
                            "pct_open_citing_unofficial": round(100 * sum(int(t["unofficial_sources"]) > 0 for t in o) / len(o), 1)}
with open(OUT / "chart_three_models.csv", "w", newline="") as fh:
    w_ = csv.writer(fh); w_.writerow(["model", "open_web_pct", "official_only_pct", "tool_calls_open", "tool_calls_official", "wrong_open", "wrong_official", "n_questions"])
    for m in TRIO:
        d = F["three_models"].get(m)
        if d: w_.writerow([m, d[OPEN], d[OFF], d["tool_calls_open"], d["tool_calls_official"], d["wrong_open"], d["wrong_official"], len(slots3)])

F["vendors"] = {VENDOR_LABEL[v]: {m: cell([t for t in first_all if t["vendor"] == v and t["mode"] == m]) for m in (OPEN, OFF)}
                for v in sorted({t["vendor"] for t in first_all})}

# ---------- wrong answers ----------
wr = [t for t in main_core if t["outcome"] == "wrong"]
txt = lambda t: (t["wrong_claim_text"] + " " + t["grader_notes"]).lower()
F["wrong_answers"] = {"n": len(wr), "of": len(main_core),
                      "approx_about_eligibility_or_amounts": sum(bool(re.search(r"eligib|qualif|income|limit|amount|fee|\$|£|€", txt(t))) for t in wr),
                      "approx_about_outdated_or_changed_rules": sum(bool(re.search(r"outdated|expired|ended|no longer|repeal|annul|stale|old |former|replaced|closed", txt(t))) for t in wr),
                      "note": "Category counts are keyword-based approximations over grader notes; a wrong answer can fall in both."}

# ---------- access ----------
REFUSAL = re.compile(r"\b(401|402|403|429)\b|challenge|captcha|refused", re.I)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_trials as _rt  # official-domain test per country (same as the trial runner)
CC = {"United States": "US", "Colombia": "CO", "Chile": "CL", "United Kingdom": "GB", "Spain": "ES"}
offic = [a for a in access if _rt.official("https://" + a["host"], CC[a["country"]]) and REFUSAL.search(str(a["refusal"])) and not re.search(r"ECONNREFUSED|connection_refused", str(a["refusal"]))]
F["access"] = {
    "places_with_official_host_refusing_agents": len({a["jurisdiction"] for a in offic}), "of_places": len(places),
    "places_where_trial_agents_were_refused": len({a["jurisdiction"] for a in offic if a["trials_blocked"] > 0}),
    "refusal_kinds": dict(Counter(("403" if "403" in str(a["refusal"]) else "challenge/CAPTCHA" if re.search("challenge|captcha", str(a["refusal"]), re.I) else str(a["refusal"])) for a in offic)),
    "reference_steps_behind_block_pct": round(100 * sum(e["agent_access"] in ("Blocked", "JavaScript only") for e in elements) / len(elements), 1),
    "reference_steps_on_unavailable_sites_pct": round(100 * sum(e["agent_access"] == "Unavailable" for e in elements) / len(elements), 1),
    "reference_steps_behind_block_by_population": {p: round(100 * sum(e["agent_access"] in ("Blocked", "JavaScript only") for e in es) / len(es), 1)
                                                   for p in POPS if (es := [e for e in elements if POP(e) == p])},
    "reference_steps_filled_in_browser": sum(e["filled_by_browser"] == "Yes" for e in elements),
}

# ---------- content issues (answer-key observations) ----------
crit_map = {"CA3": "Facts only in a PDF or other non-HTML file", "CA5": "No task or journey page", "CA6": "Outdated official content",
            "CA7": "Conflicting official pages", "CA8": "Content only in another language", "PR2": "Answer spread over separate departmental sites"}
by_c = defaultdict(set)
for i in issues:
    c = i["criterion"].split("/")[0]
    if c in crit_map: by_c[c].add(i["jurisdiction"])
    if re.search(r"\b404\b|dead link|page not found|no longer available", i["issue"], re.I): by_c["DEAD"].add(i["jurisdiction"])
crit_map["DEAD"] = "Dead links or retired pages still linked or indexed"
slots = {(e["jurisdiction"], e["question_id"]) for e in elements}
by_slot = defaultdict(set)
for i in issues:
    c = i["criterion"].split("/")[0]
    if c in crit_map: by_slot[c].add((i["jurisdiction"], i["question_id"]))
    if re.search(r"\b404\b|dead link|page not found|no longer available", i["issue"], re.I): by_slot["DEAD"].add((i["jurisdiction"], i["question_id"]))
F["content_issues"] = {crit_map[c]: {"places": len(v), "of": len(places), "pct_places": round(100 * len(v) / len(places)),
                                     "question_slots": len(by_slot[c]), "of_slots": len(slots), "pct_slots": round(100 * len(by_slot[c]) / len(slots))}
                       for c, v in sorted(by_c.items(), key=lambda x: -len(by_slot[x[0]]))}

# ---------- platform ----------
pl = [p for p in platform if p["jurisdiction"] in places]  # only governments in the graded sample
F["platform"] = {"places_probed": len(pl),
                 "cms_detected": sum(1 for p in pl if p["cms"] not in ("not detected", None)),
                 "markdown_available": sum(1 for p in pl if p["markdown"] == "Yes"),
                 "llms_txt": sum(1 for p in pl if p["llms_txt"] == "Yes"),
                 "robots_blocks_named_ai_crawlers": sum(1 for p in pl if p["ai_crawlers_blocked"] not in ("None",) and not str(p["ai_crawlers_blocked"]).startswith(("No robots", "robots.txt refused"))),
                 "robots_refused_or_missing": sum(1 for p in pl if str(p["ai_crawlers_blocked"]).startswith(("No robots", "robots.txt refused"))),
                 "home_refused_declared_client": sum(1 for p in pl if "refused our declared" in str(p["note"])),
                 "js_dependent_home": sum(1 for p in pl if p["js_dependent"] == "Yes"),
                 "median_text_share_of_html": sorted(p["text_share"] for p in pl if p["text_share"])[len(pl) // 2] if pl else None}

# ---------- health module ----------
if health:
    F["health"] = {"trials": len(health), "places": len({t["jurisdiction"] for t in health}),
                   OPEN: {"pct": share([t for t in health if t["mode"] == OPEN]), "n": sum(t["mode"] == OPEN for t in health)},
                   OFF: {"pct": share([t for t in health if t["mode"] == OFF]), "n": sum(t["mode"] == OFF for t in health)},
                   "small_sample": True,
                   "wrong": sum(t["outcome"] == "wrong" for t in health)}
    ch = [e for e in elements if e.get("kind") == "Health access" and re.search(r"2027", e["element"])]
    tr = sum(e["trials"] for e in ch)
    F["health"]["changes_2027_step_covered_pct"] = round(100 * sum(e["covered"] + .5 * e["partial"] for e in ch) / tr, 1) if tr else None

# ---------- consolidation (from the private per-government table; only aggregates are written) ----------
PT = AUDIT / "runs" / sys.argv[1] / "results" / "places_table.csv"
if PT.exists():
    import statistics as _st
    pt = list(csv.DictReader(open(PT)))
    def _rank(v):
        s_ = sorted(range(len(v)), key=lambda i: v[i]); r_ = [0.0] * len(v); i = 0
        while i < len(s_):
            j = i
            while j + 1 < len(s_) and v[s_[j + 1]] == v[s_[i]]: j += 1
            for k in range(i, j + 1): r_[s_[k]] = (i + j) / 2
            i = j + 1
        return r_
    def _rho(x, y):
        rx, ry = _rank(x), _rank(y); mx, my = _st.mean(rx), _st.mean(ry)
        return round(sum((a - mx) * (b - my) for a, b in zip(rx, ry)) / (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** .5, 2)
    top = [r for r in pt if float(r["percentage_gov_only"]) > 50]; rest = [r for r in pt if r not in top]
    grp = lambda g: {"governments": len(g), "median_websites": _st.median(int(r["number_of_domains"]) for r in g),
                     "median_pct_steps_behind_block": _st.median(float(r["pct_answer_steps_behind_block"]) for r in g),
                     "pct_main_site_refused_ai": round(100 * sum(r["home_site_refused_ai"] == "Yes" for r in g) / len(g)),
                     "pct_with_cms": round(100 * sum(r["has_cms"] == "Yes" for r in g) / len(g)),
                     "all_cities": all(r["regional_or_city"] == "City" for r in g)}
    sets = {"US cities": [r for r in pt if r["country"] == "United States" and r["regional_or_city"] == "City"],
            "Cities outside the US": [r for r in pt if r["country"] != "United States" and r["regional_or_city"] == "City"],
            "Regional governments": [r for r in pt if r["regional_or_city"] != "City"]}
    F["consolidation"] = {
        "official_only_beats_open_web": sum(float(r["percentage_gov_only"]) > float(r["percentage_web_only"]) for r in pt),
        "official_only_within_3_points_or_better": sum(float(r["percentage_gov_only"]) >= float(r["percentage_web_only"]) - 3 for r in pt),
        "official_only_over_50pct": grp(top), "everyone_else": grp(rest),
        "rank_correlation_websites_vs_official_only": {k: {"n": len(v), "rho": _rho([int(r["number_of_domains"]) for r in v], [float(r["percentage_gov_only"]) for r in v]),
                                                          "median_websites": _st.median(int(r["number_of_domains"]) for r in v)} for k, v in sets.items()},
        "note": "Websites = distinct web hosts cited in a government's official answer key. Per-government scores rest on 12-24 answers each.",
    }
    gk = ("digital_services_team", "content_roles", "chief_digital_or_data_officer", "content_policy")
    if all(k in pt[0] for k in gk):
        F["governance_signals"] = {k: {v: {"governments": len(g), "official_only_mean": round(_st.mean(float(r["percentage_gov_only"]) for r in g), 1),
                                           "open_web_mean": round(_st.mean(float(r["percentage_web_only"]) for r in g), 1)}
                                       for v in ("yes", "unclear", "not_found") if (g := [r for r in pt if r[k] == v])} for k in gk}
        F["governance_signals"]["note"] = "Public evidence only; 'yes' was confirmed on a page we opened, most governments are 'unclear'. Directional."
    with open(OUT / "chart_websites_vs_official.csv", "w", newline="") as fh:  # unlabeled points, cities only
        # websites = distinct hosts across a government's six answer keys; official = those passing the official-domain test
        w_ = csv.writer(fh); w_.writerow(["group", "websites_in_answer_keys", "official_websites_in_answer_keys", "official_only_pct"])
        for k in ("US cities", "Cities outside the US"):
            for r in sorted(sets[k], key=lambda r: (int(r["number_of_official_domains"]), float(r["percentage_gov_only"]))):
                w_.writerow([k, r["number_of_domains"], r["number_of_official_domains"], r["percentage_gov_only"]])

# ---------- uncertainty ----------
reps = defaultdict(dict)
for t in trials:
    if t["mode"] == OPEN: reps[(t["model"], t["jurisdiction"], t["question_id"])][int(t["rep"])] = t
diffs = [abs(100 * v[1]["elements_covered"] / v[1]["elements_total"] - 100 * v[2]["elements_covered"] / v[2]["elements_total"])
         for v in reps.values() if 1 in v and 2 in v and v[1]["elements_total"] and v[2]["elements_total"]]
F["uncertainty"] = {"repeat_pairs": len(diffs), "median_abs_diff_points": round(sorted(diffs)[len(diffs) // 2], 1) if diffs else None,
                    "max_abs_diff_points": round(max(diffs), 1) if diffs else None}
qa = AUDIT / "runs" / sys.argv[1] / "qa" / "agreement.json"
if qa.exists(): F["uncertainty"]["grader_agreement"] = json.loads(qa.read_text())

(OUT / "findings_tables.json").write_text(json.dumps(F, indent=1, ensure_ascii=False))

# chart-ready series
with open(OUT / "chart_tool_setup_by_blocking.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["group", "tool_setup", "steps_covered_pct", "n_trials"])
    for g in ("all", "question_fully_reachable", "question_has_blocked_source"):
        for m, c in F["tool_setup"][g].items(): w.writerow([g, m, c["pct"], c["n"]])
with open(OUT / "chart_steps_by_access.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["tool_setup", "step_access", "steps_covered_pct", "n_step_grades"])
    for k, v in F["steps_by_access_and_mode"].items(): w.writerow(k.split(" | ") + [v["pct"], v["n_step_grades"]])
with open(OUT / "chart_population.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["population", "tool_setup", "steps_covered_pct", "n_trials"])
    for p, d in F["tool_setup"]["by_population"].items():
        for m, c in d.items(): w.writerow([p, m, c["pct"], c["n"]])
with open(OUT / "chart_models.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["model", "paired_slots", "open_web_pct", "official_only_pct", "tool_calls_open", "tool_calls_official"])
    for m, d in F["models"].items(): w.writerow([m, d["paired_slots"], d[OPEN], d[OFF], d["tool_calls_open"], d["tool_calls_official"]])
with open(OUT / "chart_content_issues.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["issue", "places", "pct_of_places", "question_slots", "pct_of_slots"])
    for k, v in F["content_issues"].items(): w.writerow([k, v["places"], v["pct_places"], v["question_slots"], v["pct_slots"]])

md = ["# Findings tables (aggregate, place-free)", "", "Generated by tools/aggregate_findings.py. Cells with n < %d are suppressed." % MIN_N, ""]
for k, v in F.items(): md += [f"## {k}", "", "```json", json.dumps(v, indent=1, ensure_ascii=False), "```", ""]
(OUT / "findings_tables.md").write_text("\n".join(md))
print(json.dumps({k: F[k] for k in ("sample", "headline", "tool_setup")}, ensure_ascii=False)[:1500])
