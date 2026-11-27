#!/usr/bin/env python3
"""Integrity checks for a run's trials, grades and references (read-only).

Usage: qa_check.py <run-id>
Writes runs/<run>/qa/integrity.md and prints a one-line summary.
"""
import csv, json, re, sys
from collections import Counter, defaultdict
from pathlib import Path

AUDIT = Path(__file__).resolve().parent.parent
RUN = AUDIT / "runs" / sys.argv[1]
R = RUN / "results"
LIMIT = re.compile(r"hit your .{0,20}limit|usage limit|spend cap|quota|rate_limit", re.I)
HEALTH_FIXED = {"H1": 6, "H2": 7, "H3": 7}

manifest = list(csv.DictReader(open(R / "trials" / "manifest.csv")))
by_id = {r["id"]: r for r in manifest}

# grades: later files (sorted) override earlier, as build_dashboard_data does
grades, sources = {}, defaultdict(list)
for p in sorted((R / "grades").glob("*.json")):
    for g in json.loads(p.read_text())["grades"]:
        grades[g["id"]] = g
        sources[g["id"]].append(p.name)

refs = {}
for p in sorted((R / "references").glob("*.json")):
    slug = p.name.split(".")[0]; d = json.loads(p.read_text())
    if slug in refs: refs[slug]["questions"] += d["questions"]; refs[slug]["_files"].append(p.name)
    else: d["_files"] = [p.name]; refs[slug] = d

errors, warns, info = [], [], []

info.append("Trials by status: " + ", ".join(f"{k} {v}" for k, v in sorted(Counter(r["status"] for r in manifest).items())))
done = [r for r in manifest if r["status"] == "done"]

# 1. every done trial graded once; no graded trial without an answer
ungraded = [r["id"] for r in done if r["id"] not in grades]
if ungraded: errors.append(f"{len(ungraded)} done trials not graded: {', '.join(ungraded[:30])}{' …' if len(ungraded) > 30 else ''}")
orphan = [i for i in grades if i not in by_id or by_id[i]["status"] != "done"]
if orphan: errors.append(f"{len(orphan)} grades for trials that are not done: {', '.join(orphan[:20])}")
multi = {i: s for i, s in sources.items() if len(s) > 1}
if multi: info.append(f"{len(multi)} trials graded in more than one file (latest wins), e.g. " + "; ".join(f"{i}: {' > '.join(s)}" for i, s in list(multi.items())[:5]))
noanswer, limited = [], []
for r in done:
    p = R / "trials" / f"{r['id']}.json"
    if not p.exists(): errors.append(f"{r['id']}: trial file missing"); continue
    t = json.loads(p.read_text())
    if not t.get("answer"): noanswer.append(r["id"])
    if LIMIT.search(str(t.get("raw", ""))[:300]) and not t.get("answer"): limited.append(r["id"])
if limited: errors.append(f"{len(limited)} done trials whose output is a usage-limit message: {', '.join(limited)}")
if noanswer: warns.append(f"{len(noanswer)} done trials with no parsed `answer` (graded from raw text): {', '.join(noanswer[:30])}")

# 2. grade consistency with references
name_mismatch, count_bad, outcome_bad = [], [], []
OUTCOMES = {"correct", "partial", "wrong", "not_found", "routed"}
for i, g in grades.items():
    m = by_id.get(i)
    if not m: continue
    if g.get("outcome") not in OUTCOMES: outcome_bad.append(f"{i}:{g.get('outcome')}")
    if g.get("elements_covered", 0) > g.get("elements_total", 0) or g.get("critical_covered", 0) > g.get("critical_total", 0):
        count_bad.append(i)
    ref = refs.get(m["slug"])
    if not ref: errors.append(f"{i}: no reference for {m['slug']}"); continue
    q = next((q for q in ref["questions"] if q["id"] == m["question_id"]), None)
    if not q: errors.append(f"{i}: reference {m['slug']} has no {m['question_id']}"); continue
    refnames = {e["element"].strip().lower() for e in q["elements"]}
    gnames = {e["element"].strip().lower() for e in g.get("elements", [])}
    if gnames - refnames: name_mismatch.append(f"{i} ({m['slug']} {m['question_id']}): {len(gnames - refnames)} grade elements not in reference")
if outcome_bad: errors.append(f"Unknown outcomes: {', '.join(outcome_bad)}")
if count_bad: errors.append(f"{len(count_bad)} grades with covered > total: {', '.join(count_bad[:20])}")
if name_mismatch: warns.append(f"{len(name_mismatch)} grades name elements that are not in the current reference (reference rebuilt after grading, or renamed):\n  - " + "\n  - ".join(name_mismatch[:25]))

# 3. references
for slug, ref in refs.items():
    qids = [q["id"] for q in ref["questions"]]
    core = [x for x in qids if not x.startswith("H")]
    if len(core) < 6: errors.append(f"reference {slug}: only {len(core)} core questions ({', '.join(core)})")
    if ref.get("build_status") and ref["build_status"] != "complete": errors.append(f"reference {slug}: build_status = {ref['build_status']}")
    for q in ref["questions"]:
        if q.get("status") == "not_researched" or q.get("build_status") == "not_built": errors.append(f"reference {slug} {q['id']}: not built")
        if q["id"] in HEALTH_FIXED and len(q["elements"]) != HEALTH_FIXED[q["id"]]:
            warns.append(f"reference {slug} {q['id']}: {len(q['elements'])} elements, fixed list has {HEALTH_FIXED[q['id']]}")
nf = Counter()
for slug, ref in refs.items():
    for q in ref["questions"]:
        for e in q["elements"]:
            if "NOT FOUND" in str(e.get("fact", "")) and not e.get("filled_by"): nf[slug] += 1
info.append("Reference elements with a NOT FOUND part (not browser-filled): " + ", ".join(f"{k} {v}" for k, v in nf.most_common()))

# 4. flags
capped = sum(1 for r in done if r.get("search_capped") == "yes")
info.append(f"Search-capped trials kept and flagged: {capped}")
doubts = [(i, g["reference_doubt"]) for i, g in grades.items() if g.get("reference_doubt")]
info.append(f"Grades with a reference_doubt note: {len(doubts)}")

out = RUN / "qa"; out.mkdir(exist_ok=True)
md = ["# Integrity check", "", f"Run `{sys.argv[1]}`. Trials {len(manifest)}, done {len(done)}, graded {len(grades)}, references {len(refs)}.", ""]
md += ["## Errors", ""] + ([f"- {e}" for e in errors] or ["None."]) + [""]
md += ["## Warnings", ""] + ([f"- {w}" for w in warns] or ["None."]) + [""]
md += ["## Information", ""] + [f"- {x}" for x in info] + [""]
md += ["## Reference doubts raised by graders", ""] + [f"- {i}: {str(d)[:300]}" for i, d in doubts]
(out / "integrity.md").write_text("\n".join(md) + "\n")
print(f"errors {len(errors)} | warnings {len(warns)} | graded {len(grades)} | doubts {len(doubts)}")
