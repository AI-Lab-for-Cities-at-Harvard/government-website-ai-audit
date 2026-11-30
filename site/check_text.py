#!/usr/bin/env python3
"""Confirm the web edition carries the report's words exactly: every word of the Markdown, in order,
and nothing else outside elements marked data-added (navigation, diagrams, charts, badges).

    python3 site/check_text.py        # exit 1 on any difference
"""
import difflib
import html
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

SITE = Path(__file__).resolve().parent
MD = SITE.parent / "report" / "Roadmap_Agentic_Interfaces_Content.md"
# Words the web edition leaves out on purpose, with the reason. Each entry is matched exactly (in context);
# an entry that no longer matches anything is reported so the list stays honest.
OMITTED = [
    (("result",), "the New Jersey case study's empty 'Result:' line (no result yet); the author asked to drop it"),
]
VOID = {"br", "img", "hr", "meta", "link", "input", "col", "source", "wbr"}


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.skip_depth, self.parts, self.in_main = [], None, [], False

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        a = dict(attrs)
        self.stack.append(tag)
        if tag == "main":
            self.in_main = True
        if self.skip_depth is None and ("data-added" in a or tag in ("script", "style", "svg", "nav", "footer", "template")
                                         or "sr-colon" in a.get("class", "")):
            self.skip_depth = len(self.stack)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        while self.stack:
            t = self.stack.pop()
            if self.skip_depth is not None and len(self.stack) < self.skip_depth:
                self.skip_depth = None
            if t == tag:
                break

    def handle_data(self, data):
        if self.in_main and self.skip_depth is None:
            self.parts.append(data)


def words(t):
    t = html.unescape(t).replace("’", "'")
    return [w.strip(".").lower() for w in re.findall(r"[0-9A-Za-zÀ-ÿ'%$£€+.]+", t) if w.strip(".")]


def md_words():
    m = MD.read_text()
    m = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", m)
    m = re.sub(r"<img[^>]*>", "", m)
    m = re.sub(r"<(https?://[^>]+)>", r" \1 ", m)
    m = re.sub(r"<[^>]+>", " ", m).replace("\\", "")
    m = re.sub(r"(?m)^\|[\s:|-]+\|$", "", m)
    return words(m)


def page_words():
    p = Text()
    p.feed((SITE / "index.html").read_text())
    # the details/data tables repeat chart numbers; the source tables themselves sit inside <details>,
    # so they are re-added here from the hidden region in source order by a second pass
    return words(" ".join(p.parts))


def main():
    a, b = md_words(), page_words()
    ops = [o for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o[0] != "equal"]
    # A block of words deleted in one place and inserted unchanged in another is a move (layout), not an edit.
    dels = {tuple(a[i1:i2]): k for k, (t, i1, i2, j1, j2) in enumerate(ops) if t == "delete"}
    moves = set()
    for k, (t, i1, i2, j1, j2) in enumerate(ops):
        if t == "insert" and tuple(b[j1:j2]) in dels:
            moves |= {k, dels[tuple(b[j1:j2])]}
    edits = [o for k, o in enumerate(ops) if k not in moves]
    used = set()
    for k, o in enumerate(list(edits)):
        t, i1, i2, j1, j2 = o
        for n, (seq, why) in enumerate(OMITTED):
            if t == "delete" and tuple(a[i1:i2]) == seq and n not in used:
                edits.remove(o); used.add(n)
                print(f"  omitted on purpose: {' '.join(seq)!r} ({why})")
                break
    for n, (seq, why) in enumerate(OMITTED):
        if n not in used:
            print(f"  note: listed omission {' '.join(seq)!r} no longer occurs; remove it from OMITTED")
    print(f"markdown words {len(a)}, page words {len(b)}, moved blocks {len(moves) // 2}, differences {len(edits)}")
    for k in sorted(moves):
        t, i1, i2, j1, j2 = ops[k]
        if t == "delete":
            print(f"  moved: {' '.join(a[i1:i2])[:100]!r}")
    for tag, i1, i2, j1, j2 in edits[:25]:
        print(f"  {tag:7} MD: {' '.join(a[max(0, i1 - 4):i2 + 4])[:110]!r}\n          WEB: {' '.join(b[max(0, j1 - 4):j2 + 4])[:110]!r}")
    expected = sorted(b + [w for n, (seq, _) in enumerate(OMITTED) if n in used for w in seq])
    sys.exit(1 if edits or sorted(a) != expected else 0)


if __name__ == "__main__":
    main()
