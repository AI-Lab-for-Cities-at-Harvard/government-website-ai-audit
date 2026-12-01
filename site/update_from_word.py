#!/usr/bin/env python3
"""Update the whole publication from the author's Word file, in one step.

    python3 site/update_from_word.py ~/Downloads/Roadmap_Agentic_Interfaces_Content_v_3.docx
    python3 site/update_from_word.py <file.docx> --commit "Report: new draft" [--push]

1. Converts the Word file to report/Roadmap_Agentic_Interfaces_Content.md (pandoc; tracked changes
   accepted, comments left out; images to report/media/).
2. Confirms the Markdown has exactly the Word file's words, in order.
3. Builds the web edition (site/build.py) and confirms it carries the report's words (site/check_text.py).
4. Prints the PDF edition (site/export_pdf.sh; needs Google Chrome).
5. Optionally commits the changed files and pushes; GitHub Actions then republishes the site.
Stops at the first failed step and changes nothing in git.
"""
import argparse
import difflib
import html
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT / "report" / "Roadmap_Agentic_Interfaces_Content.md"


def step(msg):
    print(f"\n== {msg}")


def run(cmd, **kw):
    r = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, **kw)
    out = (r.stdout + r.stderr).strip()
    if out:
        print("\n".join("   " + l for l in out.splitlines()[-12:]))
    if r.returncode:
        sys.exit(f"failed: {' '.join(map(str, cmd))}")
    return r


def words(t):
    t = html.unescape(t).replace("’", "'")
    return [w.strip(".").lower() for w in re.findall(r"[0-9A-Za-zÀ-ÿ'%$£€+.]+", t) if w.strip(".")]


def docx_words(path):
    x = zipfile.ZipFile(path).read("word/document.xml").decode("utf8")
    x = re.sub(r"<w:del\b[^>]*/>", "", x)
    x = re.sub(r"<w:del\b[^>]*>.*?</w:del>", "", x, flags=re.S)      # tracked deletions are not in the accepted text
    x = re.sub(r"<w:moveFrom\b.*?</w:moveFrom>", "", x, flags=re.S)
    x = re.sub(r"</w:p>", " \n ", x)
    return words("".join(a or b for a, b in re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>|( \n )", x)))


def md_words(text):
    m = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    m = re.sub(r"<img[^>]*>", "", m)
    m = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", m)
    m = re.sub(r"<(https?://[^>]+)>", r" \1 ", m)
    m = re.sub(r"<[^>]+>", " ", m).replace("\\", "")
    return words(m)


def normalize_figures(text, media):
    """Word drafts from v4 on carry screenshots of the web edition's own visuals.
    Appendix figures are retitled "Figure N" from their "Figure AN." caption, so the web edition
    draws its chart in their place. Standalone images (diagrams the web edition already draws)
    are dropped, and media files nothing refers to are deleted."""
    def retitle(m):
        n = re.search(r"<strong>Figure A(\d+)\.</strong>", m[0])
        if not n:
            return m[0]
        return re.sub(r'<img [^>]*/>', f'<img src="{re.search(r"src=\"([^\"]+)\"", m[0])[1]}" title="Figure {n[1]}" alt="Figure {n[1]}" />', m[0], count=1)
    text = re.sub(r"<figure>.*?</figure>", retitle, text, flags=re.S)
    parts = re.split(r"(<figure>.*?</figure>)", text, flags=re.S)
    parts = [p if p.startswith("<figure>") else re.sub(r"(?m)^<img [^>]*/>\n\n?", "", p) for p in parts]
    text = "".join(parts)
    used = set(re.findall(r'src="media/([^"]+)"', text)) | set(re.findall(r"\]\(media/([^)]+)\)", text))
    if media.exists():
        for f in media.iterdir():
            if f.name not in used:
                f.unlink()
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("docx", type=Path)
    ap.add_argument("--commit", metavar="MESSAGE")
    ap.add_argument("--push", action="store_true")
    ap.add_argument("--no-pdf", action="store_true")
    a = ap.parse_args()
    if not a.docx.exists():
        sys.exit(f"not found: {a.docx}")
    if not shutil.which("pandoc"):
        sys.exit("pandoc is required (brew install pandoc)")

    step(f"1. Word -> Markdown ({a.docx.name})")
    media = ROOT / "report" / "media"
    if media.exists():
        shutil.rmtree(media)
    run(["pandoc", "-f", "docx", "-t", "gfm", "--wrap=none", "--track-changes=accept",
         "--extract-media=report", str(a.docx.resolve()), "-o", str(MD)])
    text = MD.read_text().replace("](report/media/", "](media/").replace('src="report/media/', 'src="media/')
    text = normalize_figures(text, media)
    MD.write_text(text)
    print(f"   wrote {MD.relative_to(ROOT)}")

    step("2. The Markdown has the Word file's words, in order")
    d, m = docx_words(a.docx), md_words(text)
    ops = [o for o in difflib.SequenceMatcher(None, d, m, autojunk=False).get_opcodes() if o[0] != "equal"]
    # list numbering is automatic in Word but written as "1." in Markdown; heading/box numbers are real text
    ops = [o for o in ops if not (o[0] == "insert" and all(re.fullmatch(r"\d+", w) for w in m[o[3]:o[4]]))]
    print(f"   Word {len(d)} words, Markdown {len(m)} words, differences {len(ops)}")
    for t, i1, i2, j1, j2 in ops[:10]:
        print(f"   {t}: WORD {' '.join(d[i1:i2])[:80]!r} | MD {' '.join(m[j1:j2])[:80]!r}")
    if ops:
        sys.exit("failed: the Markdown does not match the Word file")

    step("3. Build the web edition and check its words")
    run([sys.executable, "site/build.py"])
    run([sys.executable, "site/check_text.py"])

    if not a.no_pdf:
        step("4. Print the PDF edition")
        run(["sh", "site/export_pdf.sh"])

    changed = run(["git", "status", "--short", "--", "report", "site"]).stdout.strip()
    step("5. Changes")
    print("\n".join("   " + l for l in changed.splitlines()) or "   none")
    if a.commit and changed:
        run(["git", "add", "report", "site"])
        run(["git", "commit", "-q", "-m", a.commit])
        print("   committed")
        if a.push:
            run(["git", "push", "-q"])
            print("   pushed; GitHub Actions will republish the site")


if __name__ == "__main__":
    main()
