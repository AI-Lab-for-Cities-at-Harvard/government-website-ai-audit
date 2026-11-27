#!/usr/bin/env python3
"""Build the agent-access report (PR3) for a run from trial answers and reference answers.

Usage: access_report.py <run-id>
Writes runs/<run>/results/access/blocked.csv (one row per host x jurisdiction x source)
and runs/<run>/results/access/summary.md.
A host counts as blocked when a trial agent or a reference builder reported a refusal
(401/402/403/429, a CAPTCHA or challenge page) rather than a missing page (404) or an outage.
"""
import csv, json, re, sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse

RUN = Path(__file__).resolve().parent.parent / "runs" / sys.argv[1] / "results"
REFUSAL = re.compile(r"\b(401|402|403|429)\b|forbidden|captcha|challenge|verificaci|denied|refused|rejected", re.I)
NOT_BLOCK = re.compile(r"\b404\b|not found|DNS|ENOTFOUND|certificate|budget|search limit|límite", re.I)

OUTAGE = re.compile(r"ECONNREFUSED|connection[ _-]?refused|refused (the )?connection|ECONNRESET|timed? ?out|timeout|\b5\d\d\b|unreachable|did not (load|resolve|respond)", re.I)


def kind(problem: str) -> str | None:
    if OUTAGE.search(problem) and not re.search(r"\b(401|402|403|429)\b|captcha|challenge", problem, re.I):
        return "unavailable"  # an outage, not a refusal; kept for the record but not counted as blocking
    if NOT_BLOCK.search(problem) and not REFUSAL.search(problem):
        return None
    m = re.search(r"\b(401|402|403|429)\b", problem)
    if m: return m.group(1)
    if re.search(r"captcha|challenge|verificaci", problem, re.I): return "challenge"
    if REFUSAL.search(problem): return "refused"
    return None

manifest = {r["id"]: r for r in csv.DictReader(open(RUN / "trials" / "manifest.csv"))}
rows = defaultdict(lambda: {"trials": set(), "kinds": set(), "builder": False})
for tid, m in manifest.items():
    f = RUN / "trials" / f"{tid}.json"
    if not f.exists(): continue
    for b in json.loads(f.read_text()).get("blocked") or []:
        k = kind(str(b.get("problem", "")))
        host = urlparse(str(b.get("url", ""))).netloc.lower()
        if k and host and not re.search(r"permission", str(b.get("problem","")), re.I):
            r = rows[(m["slug"], host)]; r["trials"].add(tid); r["kinds"].add(k)

for ref in (RUN / "references").glob("*.json"):
    d = json.loads(ref.read_text()); slug = d.get("slug", ref.stem)
    for q in d.get("questions", []):
        texts = list(q.get("issues", []))
        for e in q.get("elements", []):
            for bh in (e.get("access") or {}).get("blocked_hosts", []):
                r = rows[(slug, bh["host"])]; r["builder"] = True; r["kinds"].add(str(bh.get("status")))
            if "403" in str(e.get("fetch_status", "")):
                h = urlparse(e.get("source_url") or "").netloc
                if h: r = rows[(slug, h)]; r["builder"] = True; r["kinds"].add("403")
        for t in texts:
            # Only hosts named before the refusal word, within the same clause, count as blocked.
            for clause in re.split(r"[;.](?:\s|$)|, (?:so|and|while|but)\b", str(t)):
                m = REFUSAL.search(clause)
                if not m or re.search(r"permission (was )?denied|tool permission", clause, re.I): continue
                k = kind(clause)
                if not k: continue
                head = clause[:m.start()]
                for h in re.findall(r"\b((?:[a-z0-9-]+\.)+(?:gov|us|org|com|edu|cl|co)(?:\.co|\.cl)?)\b", head, re.I):
                    h = h.lower()
                    r = rows[(slug, h)]; r["builder"] = True; r["kinds"].add(k)

out = RUN / "access"; out.mkdir(exist_ok=True)
with open(out / "blocked.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["slug", "host", "kinds", "trials_blocked", "trial_ids", "reference_builder_blocked"])
    for (slug, host), r in sorted(rows.items()):
        w.writerow([slug, host, " ".join(sorted(r["kinds"])), len(r["trials"]), " ".join(sorted(r["trials"])), "yes" if r["builder"] else ""])

by_slug = defaultdict(list)
for (slug, host), r in rows.items(): by_slug[slug].append((host, r))
lines = ["# Agent access (PR3): hosts that refused agents", "",
         "Built by `tools/access_report.py` from trial `blocked` lists and reference-builder notes. "
         "A refusal is 401/402/403/429 or a CAPTCHA/challenge page; 404s and outages are excluded. "
         "Hosts are as reported by agents and may include sites of other governments a question routes to.", "",
         "| Jurisdiction | Hosts refusing agents | Trials that hit a refusal |", "|---|---|---|"]
for slug in sorted(by_slug):
    hs = sorted(by_slug[slug], key=lambda x: -len(x[1]["trials"]))
    tids = set().union(*(r["trials"] for _, r in hs))
    lines.append(f"| {slug} | " + ", ".join(f"{h} ({'/'.join(sorted(r['kinds']))})" for h, r in hs) + f" | {len(tids)} |")
(out / "summary.md").write_text("\n".join(lines) + "\n")
print(f"{len(rows)} host x jurisdiction rows -> {out}")
