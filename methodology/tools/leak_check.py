#!/usr/bin/env python3
"""Fail if a public file names an audited place, its site, or a place-identifying program.

Usage: leak_check.py <file-or-dir> [...]
Checks .md .txt .json .csv .html .py .yaml files, and .docx text. Exit code 1 on any hit.
Terms come from scope/jurisdictions.yaml (every pilot jurisdiction's names, slug, website host), the
hosts in every run's access/blocked.csv, and EXTRA below. Words in ALLOW are common words that also
happen to be place names and are only flagged when capitalised as a name in context you review.
"""
import csv, re, sys, zipfile
from pathlib import Path
import yaml

AUDIT = Path(__file__).resolve().parent.parent
scope = yaml.safe_load((AUDIT / "scope" / "jurisdictions.yaml").read_text())["jurisdictions"]
pilot = [j for j in scope if j.get("pilot")]
terms = set()
for j in pilot:
    name = j["name"]
    terms.add(j["slug"])
    base = re.split(r",| \(", name)[0].strip()
    terms.add(base)
    if j.get("website_url"):
        terms.add(re.sub(r"^https?://(www\.)?", "", j["website_url"]).split("/")[0])
for f in AUDIT.glob("runs/*/results/access/blocked.csv"):
    for r in csv.DictReader(open(f)): terms.add(r["host"].split(":")[0].removeprefix("www."))
EXTRA = yaml.safe_load((AUDIT / "config" / "places.yaml").read_text()).get("leak_terms", []) if (AUDIT / "config" / "places.yaml").exists() else []
terms |= set(EXTRA)
terms = {t for t in terms if t and len(t) >= 4}
ALLOW_FILE = AUDIT / "tools" / "leak_check_allow.txt"   # one exact phrase per line that is allowed (for example a generic national domain)
allow = [l.strip() for l in ALLOW_FILE.read_text().splitlines() if l.strip() and not l.startswith("#")] if ALLOW_FILE.exists() else []
# hosts and slugs match case-insensitively; names match case-sensitively as whole words (so a short place name does not match inside a longer word)
hostlike = sorted({t for t in terms if "." in t or "-" in t and t.islower()}, key=len, reverse=True)
names = sorted(terms - set(hostlike), key=len, reverse=True)
pat = re.compile("|".join([re.escape(t) for t in hostlike] + [r"(?<![A-Za-zÀ-ÿ])" + re.escape(t) + r"(?![a-zà-ÿ])" for t in names]))


def text_of(p: Path) -> str:
    if p.suffix == ".docx":
        with zipfile.ZipFile(p) as z:
            return re.sub(r"<[^>]+>", " ", z.read("word/document.xml").decode("utf8"))
    return p.read_text(errors="ignore")


hits = []
files = []
for a in sys.argv[1:]:
    p = Path(a)
    files += [x for x in p.rglob("*") if x.is_file()] if p.is_dir() else [p]
for f in files:
    if f.suffix not in (".md", ".txt", ".json", ".csv", ".html", ".py", ".yaml", ".yml", ".docx", ".js"): continue
    t = text_of(f)
    for ph in allow:  # allowed only as a standalone token, so e.g. "<council>.gov.uk" is still caught
        t = re.sub(r"(?<![\w-])(?<!\w\.)" + re.escape(ph) + r"(?![\w-])", " ", t)
    for m in pat.finditer(t):
        s = max(0, m.start() - 50); hits.append(f"{f}: …{t[s:m.end() + 50].strip()}…")
for h in hits[:200]: print(h)
print(f"leak check: {len(hits)} hit(s) in {len(files)} file(s)")
sys.exit(1 if hits else 0)
