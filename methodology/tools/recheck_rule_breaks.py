#!/usr/bin/env python3
"""Recompute official-only rule breaks from each trial's logged tool actions.

Usage:
  recheck_rule_breaks.py <run-id> hosts          # list non-official hosts opened in official-only trials, with counts
  recheck_rule_breaks.py <run-id> apply          # rewrite rule_breaks in the manifest and trial files

Uses official() from run_trials.py, so extending its allowlists and re-running `apply` re-scores every trial.
Searches and shell commands are counted as before; only the page-host test is re-evaluated.
"""
import csv, json, sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_trials as rt  # noqa: E402

run, cmd = sys.argv[1], sys.argv[2]
T, M, _, _ = rt.paths(run)
rows = list(csv.DictReader(open(M)))
hosts, changed = Counter(), 0
for r in rows:
    if r["status"] != "done" or r["mode"] != "official-only": continue
    p = T / f"{r['id']}.json"
    t = json.loads(p.read_text())
    acts = t.get("tool_actions") or []
    c = rt.SCOPE[r["slug"]].get("country", "US")
    off = [a["url"] for a in acts if a.get("type") == "open_page" and a.get("url") and not rt.official(a["url"], c)]
    for u in off: hosts[(c, urlparse(u).netloc.lower())] += 1
    if cmd == "apply":
        old = [v for v in (t.get("rule_breaks") or []) if "non-official" not in v]
        if off: old.append(f"{len(off)} non-official {'fetches refused' if r['harness'] == 'ollama' else 'pages opened'}")
        if old != (t.get("rule_breaks") or []):
            changed += 1; t["rule_breaks"] = old; p.write_text(json.dumps(t, indent=2, ensure_ascii=False))
        r["rule_breaks"] = "; ".join(old)
if cmd == "hosts":
    for (c, h), n in hosts.most_common(): print(f"{c}\t{n}\t{h}")
else:
    rt.save_manifest(run, rows)
    print(f"rewrote {changed} trials; trials with rule breaks now: {sum(1 for r in rows if r.get('rule_breaks'))}")
