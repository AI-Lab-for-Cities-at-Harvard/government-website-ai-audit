#!/usr/bin/env python3
"""Compare independent QA re-grades with the official grades.

Usage: qa_agreement.py <run-id>
Reads runs/<run>/qa/regrade/*.grades.json and the official grades, writes qa/agreement.json and
qa/disagreements.md (every trial where the outcome or the wrong/not-wrong call differs).
"""
import json, sys
from collections import Counter
from pathlib import Path

RUN = Path(__file__).resolve().parent.parent / "runs" / sys.argv[1]
off = {}
for p in sorted((RUN / "results" / "grades").glob("*.json")):
    for g in json.loads(p.read_text())["grades"]: off[g["id"]] = g
qa = {}
for p in sorted((RUN / "qa" / "regrade").glob("*.grades.json")):
    for g in json.loads(p.read_text())["grades"]: qa[g["id"]] = g
sample = json.loads((RUN / "qa" / "regrade_sample.json").read_text())
ids = [i for i in qa if i in off]
norm = lambda o: (o or "").replace(" ", "_")
pairs = [(norm(off[i]["outcome"]), norm(qa[i]["outcome"])) for i in ids]

def kappa(pairs):
    n = len(pairs); cats = sorted({a for a, _ in pairs} | {b for _, b in pairs})
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[c] * cb[c] for c in cats) / n ** 2
    return round((po - pe) / (1 - pe), 3) if pe < 1 else 1.0

el_agree = el_n = 0
for i in ids:
    a = {e["element"].strip().lower(): e.get("status") for e in off[i].get("elements", [])}
    b = {e["element"].strip().lower(): e.get("status") for e in qa[i].get("elements", [])}
    for k in a.keys() & b.keys():
        el_n += 1; el_agree += a[k] == b[k]
cov = [abs(off[i]["elements_covered"] / max(1, off[i]["elements_total"]) - qa[i]["elements_covered"] / max(1, qa[i]["elements_total"])) for i in ids]
wrong_ids = [i for i in ids if i in sample["wrong"]]
samp_ids = [i for i in ids if i in sample["sample"]]
res = {
    "regraded": len(ids), "of_planned": len(sample["wrong"]) + len(sample["sample"]),
    "outcome_agreement_pct": round(100 * sum(a == b for a, b in pairs) / len(pairs), 1), "outcome_kappa": kappa(pairs),
    "random_sample": {"n": len(samp_ids), "outcome_agreement_pct": round(100 * sum(norm(off[i]["outcome"]) == norm(qa[i]["outcome"]) for i in samp_ids) / max(1, len(samp_ids)), 1),
                      "kappa": kappa([(norm(off[i]["outcome"]), norm(qa[i]["outcome"])) for i in samp_ids]) if samp_ids else None},
    "wrong_grades": {"n": len(wrong_ids), "confirmed_wrong": sum(norm(qa[i]["outcome"]) == "wrong" for i in wrong_ids)},
    "sample_newly_wrong": sum(norm(qa[i]["outcome"]) == "wrong" for i in samp_ids),
    "element_status_agreement_pct": round(100 * el_agree / max(1, el_n), 1), "element_pairs": el_n,
    "mean_abs_diff_steps_covered_points": round(100 * sum(cov) / len(cov), 1),
    "confusion": {f"{a}->{b}": n for (a, b), n in Counter(pairs).most_common()},
}
(RUN / "qa" / "agreement.json").write_text(json.dumps(res, indent=1))
md = ["# QA re-grade disagreements", "", "Official grade → independent re-grade. Adjudicate each.", ""]
for i in sorted(ids, key=lambda x: int(x[1:])):
    a, b = norm(off[i]["outcome"]), norm(qa[i]["outcome"])
    if a != b and ("wrong" in (a, b) or {a, b} & {"not_found", "correct"}):
        md += [f"## {i}: {a} → {b}", "", "Official wrong claims: " + " | ".join(w.get("quote", "")[:200] for w in off[i].get("wrong_claims", [])),
               "", "Re-grade wrong claims: " + " | ".join(w.get("quote", "")[:200] for w in qa[i].get("wrong_claims", [])),
               "", "Official notes: " + str(off[i].get("notes", ""))[:400], "", "Re-grade notes: " + str(qa[i].get("notes", ""))[:400], ""]
(RUN / "qa" / "disagreements.md").write_text("\n".join(md))
print(json.dumps(res))
