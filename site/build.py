#!/usr/bin/env python3
"""Build the web edition of the report from the repository Markdown.

    python3 site/build.py            # writes site/index.html and site/part-1-content.md

The author's words come only from report/Roadmap_Agentic_Interfaces_Content.md and are
never rewritten. Everything the web edition adds (navigation, diagrams, charts, badges)
carries a data-added attribute, so site/check_text.py can confirm that the remaining text
matches the Markdown word for word. Standard library only.
"""
import html
import re
import shutil
from pathlib import Path

import charts
import components

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent
SRC_MD = ROOT / "report" / "Roadmap_Agentic_Interfaces_Content.md"
REPO_URL = "https://github.com/AI-Lab-for-Cities-at-Harvard/government-website-ai-audit"


# ---------------------------------------------------------------- inline markup
def inline(text: str) -> str:
    """Markdown inline subset used by the report: **bold**, *italic*, <autolinks>, bare repo links."""
    links = []

    def keep(markup):
        links.append(markup)
        return f"\x00{len(links) - 1}\x00"

    text = re.sub(r"<(https?://[^>\s]+)>", lambda m: keep(
        f'<a href="{html.escape(m[1])}">{html.escape(m[1])}</a>'), text)
    text = re.sub(r"(?<![/\w.])(github\.com/[\w./-]*\w)", lambda m: keep(
        f'<a href="https://{html.escape(m[1])}">{html.escape(m[1])}</a>'), text)
    text = html.escape(text, quote=False)
    text = text.replace("\\", "")
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    return re.sub(r"\x00(\d+)\x00", lambda m: links[int(m[1])], text)


def plain(text: str) -> str:
    return re.sub(r"[*\\]", "", re.sub(r"<(https?://[^>]+)>", r"\1", text)).strip()


def slug(text: str) -> str:
    s = re.sub(r"[^\w\s-]", "", plain(text).lower().replace("’", "").replace("'", ""))
    return re.sub(r"[\s_]+", "-", s).strip("-")[:60]


# ---------------------------------------------------------------- block parser
def parse(md: str):
    lines = md.split("\n")
    blocks, i = [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        m = re.match(r"^(#{1,6})\s*(.*)$", line)
        if m:
            blocks.append({"t": "h", "level": len(m[1]), "text": m[2].strip()})
            i += 1
            continue
        if line.startswith("<table>") or line.startswith("<figure>"):
            tag = "table" if line.startswith("<table>") else "figure"
            buf = []
            while i < len(lines):
                buf.append(lines[i])
                if lines[i].startswith(f"</{tag}>"):
                    break
                i += 1
            i += 1
            blocks.append({"t": "raw" + tag, "html": "\n".join(buf)})
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                if not re.match(r"^\|[\s:|-]+\|$", lines[i]):
                    rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            blocks.append({"t": "table", "rows": rows})
            continue
        if re.match(r"^\s*- ", line):
            items = []
            while i < len(lines) and (re.match(r"^\s*- ", lines[i]) or not lines[i].strip()):
                if lines[i].strip():
                    lm = re.match(r"^(\s*)- (.*)$", lines[i])
                    items.append({"depth": 1 if len(lm[1]) >= 2 else 0, "text": lm[2]})
                # a blank line followed by something that is not a list item ends the list
                if not lines[i].strip() and (i + 1 >= len(lines) or not re.match(r"^\s*- ", lines[i + 1])):
                    break
                i += 1
            blocks.append({"t": "list", "items": items})
            continue
        buf = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||<table>|<figure>|\s*- )", lines[i]):
            buf.append(lines[i])
            i += 1
        blocks.append({"t": "p", "text": " ".join(buf)})
    return blocks


def render_list(items):
    out, open_sub = ["<ul>"], False
    for k, it in enumerate(items):
        if it["depth"] == 1 and not open_sub:
            out[-1] = out[-1].removesuffix("</li>")
            out.append("<ul>")
            open_sub = True
        if it["depth"] == 0 and open_sub:
            out.append("</ul></li>")
            open_sub = False
        out.append(f"<li>{inline(it['text'])}</li>")
    if open_sub:
        out.append("</ul></li>")
    out.append("</ul>")
    return "\n".join(out)


def render_table(rows, cls="data", caption=None):
    head, body = rows[0], rows[1:]
    out = [f'<div class="table-wrap" tabindex="0" role="region" aria-label="Table">' + f'<table class="{cls}">']
    if caption:
        out.append(f"<caption>{caption}</caption>")
    out.append("<thead><tr>" + "".join(
        f'<th scope="col">{inline(c.replace("**", ""))}</th>' for c in head) + "</tr></thead><tbody>")
    for r in body:
        out.append("<tr>" + f'<th scope="row">{inline(r[0])}</th>' + "".join(f"<td>{inline(c)}</td>" for c in r[1:]) + "</tr>")
    out.append("</tbody></table></div>")
    return "\n".join(out)


# ---------------------------------------------------------------- page assembly
class Page:
    def __init__(self):
        self.out = []
        self.toc = []          # (level, id, label)
        self.depth = []        # open section levels
        self.ids = set()

    def uid(self, base):
        u, n = base or "section", 2
        while u in self.ids:
            u, n = f"{base}-{n}", n + 1
        self.ids.add(u)
        return u

    def open_section(self, level, heading_html, sid, cls="", label=None, toc=True):
        while self.depth and self.depth[-1] >= level:
            self.out.append("</section>")
            self.depth.pop()
        self.out.append(f'<section id="{sid}" class="{cls}" aria-labelledby="{sid}-h">')
        self.depth.append(level)
        self.out.append(heading_html)
        if toc and label:
            self.toc.append((level, sid, label))

    def close_all(self):
        while self.depth:
            self.out.append("</section>")
            self.depth.pop()


def build():
    md = SRC_MD.read_text()
    blocks = parse(md)
    page = Page()
    ctx = components.Context(page=page, inline=inline, plain=plain, slug=slug, charts=charts,
                             render_table=render_table, render_list=render_list, blocks=blocks)

    # Title block: h1, subtitle (an h2 in the Word file), byline paragraphs up to "The Problem".
    i = 0
    title = blocks[0]["text"]
    subtitle = blocks[1]["text"]
    byline = []
    i = 2
    while not (blocks[i]["t"] == "h" and blocks[i]["text"] == "The Problem"):
        byline.append(blocks[i]["text"])
        i += 1
    cover = components.cover(ctx, title, subtitle, byline)

    in_appendix = False
    while i < len(blocks):
        b = blocks[i]
        handled = components.hook(ctx, i, b)
        if handled is not None:
            if "open" in handled:
                page.open_section(*handled["open"])
            page.out.append(handled["html"])
            i = handled.get("next", i + 1)
            continue
        if b["t"] == "h":
            text = b["text"]
            if not plain(text):
                i += 1
                continue
            level = b["level"]
            if level == 1:
                in_appendix = True
            # Page h1 is the title; the appendix opens a part at h2 and its headings shift down one level.
            hl = 2 if level == 1 else (min(level + 1, 6) if in_appendix else level)
            sid = page.uid(components.section_id(ctx, text, in_appendix or level == 1))
            heading, cls, label = components.heading(ctx, hl, text, sid, appendix=in_appendix, md_level=level)
            page.open_section(hl, heading, sid, cls, label)
        elif b["t"] == "p":
            page.out.append(components.paragraph(ctx, i, b["text"]))
        elif b["t"] == "list":
            page.out.append(components.list_block(ctx, b))
        elif b["t"] == "table":
            page.out.append(components.table(ctx, i, b["rows"]))
        elif b["t"] == "rawtable":
            page.out.append(components.example_box(ctx, b["html"]))
        elif b["t"] == "rawfigure":
            page.out.append(components.figure(ctx, i, b["html"]))
        i += 1
    page.close_all()

    body = "\n".join(page.out)
    nav = components.nav(ctx, page.toc)
    tpl = (SITE / "src" / "template.html").read_text()
    out = (tpl.replace("{{TITLE}}", html.escape(plain(title)))
              .replace("{{DESCRIPTION}}", html.escape(plain(subtitle)))
              .replace("{{COVER}}", cover)
              .replace("{{NAV}}", nav)
              .replace("{{BODY}}", body)
              .replace("{{REPO}}", REPO_URL))
    (SITE / "index.html").write_text(out)
    css = (SITE / "src" / "fonts.css").read_text() + "\n" + (SITE / "src" / "style.css").read_text()
    (SITE / "style.css").write_text(css)
    shutil.copy(SITE / "src" / "app.js", SITE / "app.js")
    shutil.copy(SRC_MD, SITE / "part-1-content.md")
    print(f"wrote site/index.html ({len(out)//1024} KB), {len(page.toc)} sections in the contents")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(SITE))
    build()
