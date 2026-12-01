"""Components of the web edition. The author's words pass through untouched; anything this file
adds (numerals, badge words, diagrams, charts, navigation) is marked data-added."""
import html
import re
from dataclasses import dataclass, field
from pathlib import Path

DIAGRAMS = Path(__file__).resolve().parent / "src" / "diagrams"
PUBLISHED = ("2026-12-01", "December 1, 2026")   # date shown on the cover; update when a new draft is published

MATURITY = {"+": ("Foundation", "foundation"), "++": ("Accelerate", "accelerate"), "+++": ("Frontier", "frontier")}
REC_RE = re.compile(r"^(\+{1,3})\s+(Foundation|Accelerate|Frontier)\s+(\d):\s*(.*)$")


@dataclass
class Context:
    page: object
    inline: object
    plain: object
    slug: object
    charts: object
    render_table: object
    render_list: object
    blocks: list
    pending_table: dict = field(default_factory=dict)   # figure number -> data table html
    figure_caption: dict = field(default_factory=dict)  # block index of a caption absorbed into a figure
    consumed: set = field(default_factory=set)
    donts_placed: bool = False


def diagram(name, **subs):
    f = DIAGRAMS / f"{name}.html"
    if not f.exists():
        return ""
    s = f.read_text()
    for k, v in subs.items():
        s = s.replace("{{" + k + "}}", v)
    return s


def verdicts(ctx):
    """Verdict word per roadmap row, read from the 'What this means for the roadmap' table."""
    for b in ctx.blocks:
        if b["t"] == "table" and ctx.plain(b["rows"][0][0]).startswith("Roadmap recommendation"):
            out = {}
            for r in b["rows"][1:]:
                m = re.match(r"\*\*(.+?)\.?\*\*", r[1])
                out[ctx.plain(r[0])] = (m[1].rstrip(".") if m else "", r)
            return out
    return {}


def verdict_key(label):
    m = re.match(r"\+{1,3}\s+(Foundation|Accelerate|Frontier)\s+(\d)", label)
    return f"verdict-{m[1].lower()}-{m[2]}" if m else "verdict-" + re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")[:40]


def verdict_short(word):
    w = word.lower()
    for k in ("strongly supported", "supported for cities", "not yet testable", "not tested", "qualified", "supported", "consistent"):
        if w.startswith(k):
            return k[0].upper() + k[1:]
    return word


def verdict_class(word):
    w = word.lower()
    for k in ("strongly supported", "not yet testable", "not tested", "qualified", "supported", "consistent"):
        if w.startswith(k):
            return "verdict--" + k.replace(" ", "-")
    return "verdict--consistent"


def verdict_for_rec(ctx, n):
    for label, (word, _) in verdicts(ctx).items():
        if re.search(rf"\b(Foundation|Accelerate|Frontier) {n}\b", label):
            return word, verdict_key(label)
    return None, None


# ---------------------------------------------------------------- cover
def cover(ctx, title, subtitle, byline):
    by = [ctx.plain(x) for x in byline]
    author = by[0].removeprefix("Written by ").strip() if by else ""
    rest = "".join(f'<p class="cover-meta">{ctx.inline(x)}</p>' for x in byline[1:])
    return f"""
<header class="cover full" id="cover">
  <div class="cover-inner">
    <h1 class="cover-title">{ctx.inline(title)}</h1>
    <p class="cover-sub">{ctx.inline(subtitle)}</p>
    <div class="cover-by">
      <p class="cover-author">{html.escape(by[0][:len("Written by")]) if by and by[0].startswith("Written by") else ""} <span class="cover-name">{html.escape(author)}</span></p>
      {rest}
      <p class="cover-lab" data-added>AI Lab for Cities at Harvard University · Published <time datetime="{PUBLISHED[0]}">{PUBLISHED[1]}</time></p>
    </div>
    {diagram("cover")}
    <nav class="cover-parts" aria-label="Series" data-added>
      <ol>
        <li class="is-current"><a href="#the-problem" aria-label="Part 1, Content: start reading"><span class="label">Part 1</span> <span>Content</span></a></li>
        <li><span class="label">Part 2</span> <span>Data portals</span></li>
        <li><span class="label">Part 3</span> <span>Transactional systems</span></li>
      </ol>
    </nav>
  </div>
</header>"""


# ---------------------------------------------------------------- headings
def section_id(ctx, text, appendix=False):
    t = ctx.plain(text)
    m = REC_RE.match(t)
    if m:
        return f"{m[2].lower()}-{m[3]}"
    m = re.match(r"^(\d)\.\s", t)
    if m:
        return f"finding-{m[1]}" if appendix else f"part-{m[1]}"
    if t.startswith("Appendix A"):
        return "appendix-a"
    if t.startswith("What this means for the roadmap"):
        return "verdicts"
    return ctx.slug(t)


def heading(ctx, hl, text, sid, appendix=False, md_level=None):
    t = ctx.plain(text)
    hid = f'{sid}-h'
    m = REC_RE.match(t)
    if m:
        name, cls = MATURITY[m[1]]
        word, vid = verdict_for_rec(ctx, m[3])
        v = (f'<p class="rec-verdict" data-added><span class="label">Audit</span> '
             f'<a class="verdict {verdict_class(word)}" href="#{vid}">{html.escape(verdict_short(word))}</a></p>') if word else ""
        h = (f'<h{hl} id="{hid}" class="rec-head rec-head--{cls}">'
             f'<span class="rec-mark"><span class="badge badge--{cls}">{m[1]} {m[2]}</span> '
             f'<span class="rec-num">{m[3]}</span></span><span class="sr-colon">:</span> '
             f'<span class="rec-title">{ctx.inline(m[4])}</span></h{hl}>{v}')
        return h, "rec", f'<span class="toc-num" data-added>{m[3]}</span>{html.escape(m[4])}'
    if t.startswith("Appendix A"):
        lab, _, rest = t.partition(":")
        h = (f'<div class="appendix-band full"><h{hl} id="{hid}" class="appendix-head">'
             f'<span class="appendix-label">{html.escape(lab)}:</span> <span class="appendix-title">{html.escape(rest.strip())}</span></h{hl}></div>')
        return h, "appendix", html.escape(lab)
    fm = re.match(r"^(\d)\.\s+(.*)$", t)
    if fm and appendix:
        h = f'<h{hl} id="{hid}" class="finding-head"><span class="finding-num">{fm[1]}.</span> {ctx.inline(fm[2])}</h{hl}>'
        return h, "finding", f'<span class="toc-num">{fm[1]}</span>{html.escape(fm[2])}'
    if fm:
        h = f'<h{hl} id="{hid}" class="part-head"><span class="part-num">{fm[1]}.</span> {ctx.inline(fm[2])}</h{hl}>'
        return h, "part", f'<span class="toc-num">{fm[1]}</span>{html.escape(fm[2])}'
    return f'<h{hl} id="{hid}">{ctx.inline(text)}</h{hl}>', "", html.escape(t)


# ---------------------------------------------------------------- paragraphs and structural hooks
def paragraph(ctx, i, text):
    if i in ctx.consumed:
        return ""
    t = text.strip()
    if re.fullmatch(r"\*[^*].*[^*]\*", t):
        return f'<p class="note">{ctx.inline(t)}</p>'
    if t.startswith("The first three are the foundation"):
        return f'<p class="keyline">{ctx.inline(t)}</p>'
    before = "".join(diagram(n) for pre, n in BEFORE if t.startswith(pre))
    if t.startswith("AI search is not a chatbot"):
        return f'<div class="with-aside">{before}<p>{ctx.inline(t)}</p></div>'
    if ctx.plain(t).startswith("When content is organized, in structure and in substance") or t.startswith("Blocking AI tools does not stop residents"):
        return before + f'<p class="pullquote">{ctx.inline(t)}</p>'
    if t == "Every other recommendation in this section depends on it.":
        return f'<p class="emphasis-line">{ctx.inline(t)}</p>'
    if t.endswith(":") and len(t) < 40 and "**" not in t:
        return f'<p class="runin">{ctx.inline(t)}</p>'
    if t.startswith("In a three-government pilot on health coverage"):
        return (f'<div class="statline"><p class="statline-n" data-added aria-hidden="true">17%</p>'
                f'<p class="statline-t">{ctx.inline(t)}</p></div>')
    if t.startswith("This section was written by Claude"):
        return f'<p class="authorship">{ctx.inline(t)}</p>'
    if re.fullmatch(r"\*\*[^*]+\*\*", t) and len(t) < 80:
        return f'<h4 class="lead-head">{ctx.inline(t[2:-2])}</h4>'
    return before + f"<p>{ctx.inline(t)}</p>" + after_paragraph(ctx, t)


def after_paragraph(ctx, t):
    """Diagrams from the PDF edition, placed after the paragraph they illustrate."""
    for prefix, name in PLACEMENTS:
        if t.startswith(prefix):
            if name == "donts":
                ctx.donts_placed = True
            return diagram(name)
    return ""


# (paragraph prefix -> diagram file), matching where the PDF edition placed each visual
PLACEMENTS = [
    ("A CMS lets many content authors publish at scale", "lifecycle"),
    ("Most cities and states tend to have multiple content management systems", "squares"),
    ("Most cities and states have multiple content management systems", "squares"),   # v4 wording
    ("Residents do not experience government the way", "restaurant"),
    ("Websites had usually been owned in a partnership", "orgchart"),
    ("Websites have usually been owned jointly", "orgchart"),   # v4 wording
    ("Protecting public infrastructure from abusive traffic", "donts"),   # v4: the blocking section moved to Part 1
    ("**AI search.** AI represents", "search"),
    ("**Markdown versions of pages.**", "markdown"),
    ("AI tools such as ChatGPT and Claude browse through search engines", "markdown-link"),
]
BEFORE = [
    ("AI search is not a chatbot", "stat-4x"),
    ("**The questions.** Each government", "audit-flow"),
]
AFTER_LIST = [
    ("6 US states", "sample"),
]


def list_block(ctx, b):
    first = b["items"][0]["text"] if b["items"] else ""
    cls = ""
    if first.startswith("**Sample.**"):
        cls = ' class="rules"'
    out = ctx.render_list(b["items"])
    if cls:
        out = out.replace("<ul>", f"<ul{cls}>", 1)
    for prefix, name in AFTER_LIST:
        if first.startswith(prefix):
            out += diagram(name)
    if first.startswith("**35** run on a content management system"):
        out += ctx.charts.platforms()
    return out


def run_of(ctx, i, pred):
    """Indices of consecutive paragraph blocks from i matching pred."""
    out = []
    while i < len(ctx.blocks) and ctx.blocks[i]["t"] == "p" and pred(ctx.blocks[i]["text"]):
        out.append(i)
        i += 1
    return out


def hook(ctx, i, b):
    blocks = ctx.blocks
    t = b.get("text", "")
    pl = ctx.plain(t) if t else ""

    # Summary: the three kinds of interface
    if b["t"] == "p" and t.startswith("**Content:**"):
        idx = run_of(ctx, i, lambda x: re.match(r"\*\*(Content|Data portals|Transactional systems):\*\*", x))
        items = []
        for n, k in enumerate(idx, 1):
            m = re.match(r"\*\*(.+?):\*\*\s*(.*)", blocks[k]["text"])
            here = '<span class="this-paper" data-added>This paper</span>' if n == 1 else ""
            items.append(f'<li class="{"is-current" if n == 1 else ""}"><span class="if-num" data-added aria-hidden="true">{n}</span>'
                         f'<p><strong>{html.escape(m[1])}:</strong> {ctx.inline(m[2])}</p>{here}</li>')
        return {"html": f'<ol class="interfaces wide">{"".join(items)}</ol>', "next": idx[-1] + 1}

    # Summary: maturity levels
    if b["t"] == "p" and re.match(r"\*\*\+ Foundation\.\*\*", t):
        idx = run_of(ctx, i, lambda x: re.match(r"\*\*\+{1,3} (Foundation|Accelerate|Frontier)\.\*\*", x))
        steps = []
        for k in idx:
            m = re.match(r"\*\*(\+{1,3}) (\w+)\.\*\*\s*(.*)", blocks[k]["text"])
            name, cls = MATURITY[m[1]]
            steps.append(f'<li class="step step--{cls}"><span class="step-label">{m[1]} {m[2]}.</span> <span class="step-box">{ctx.inline(m[3])}</span></li>')
        return {"html": f'<ol class="maturity wide">{"".join(steps)}</ol>', "next": idx[-1] + 1}

    # Terms used in this paper (one definition arrived from Word as a heading; it is rendered as a definition)
    if b["t"] == "p" and pl == "Terms used in this paper":
        j, rows = i + 1, []
        while j < len(blocks):
            x = blocks[j]
            if x["t"] == "h" and x["text"].startswith("**"):
                txt = x["text"]
            elif x["t"] == "p" and x["text"].startswith("**"):
                txt = x["text"]
            else:
                break
            m = re.match(r"\*\*(.+?):\*\*\s*(.*)", txt)
            rows.append(f"<div><dt>{ctx.inline(m[1])}:</dt> <dd>{ctx.inline(m[2])}</dd></div>")
            j += 1
        return {"html": f'<div class="terms wide"><h3 class="terms-head" id="terms">{ctx.inline(t[2:-2])}</h3><dl>{"".join(rows)}</dl></div>', "next": j}

    # What governments should do: the six recommendations
    # v4 splits it: Part 1 (recommendations 1-3 and "Don't block") and Part 2 (4-6)
    if b["t"] == "p" and pl in ("What governments should do", "What Mayors and Governors should do", "What technical teams should do"):
        first = 4 if pl.startswith("What technical") else 1
        idx = run_of(ctx, i + 1, lambda x: re.match(r"\*\*(\+{1,3} |Don’t |Don't )", x))
        items = []
        for n, k in enumerate(idx, first):
            dm = re.match(r"\*\*(Don.t .+?)\*\*(.*)", blocks[k]["text"])
            if dm:
                sid = re.sub(r"[^a-z0-9]+", "-", ctx.plain(dm[1]).lower().replace("’", "").replace("'", "")).strip("-")
                items.append(
                    f'<li class="rec-row rec-row--dont"><span class="rec-row-num" data-added aria-hidden="true">✕</span>'
                    f'<span class="rec-row-badge" aria-hidden="true"></span> '
                    f'<a class="rec-row-text" href="#{sid}-h"><strong>{html.escape(dm[1])}</strong>{ctx.inline(dm[2])}</a></li>')
                continue
            m = re.match(r"\*\*(\+{1,3}) (.+?)\*\*(.*)", blocks[k]["text"])
            name, cls = MATURITY[m[1]]
            word, vid = verdict_for_rec(ctx, n)
            target = f"{cls}-{n}"
            v = f'<a class="verdict {verdict_class(word)}" href="#{vid}" data-added aria-label="Audit verdict: {html.escape(verdict_short(word))}">{html.escape(verdict_short(word))}</a>' if word else ""
            items.append(
                f'<li class="rec-row"><span class="rec-row-num" data-added aria-hidden="true">{n}</span>'
                f'<span class="badge badge--{cls} rec-row-badge">{m[1]}<span data-added> {name}</span></span> '
                f'<a class="rec-row-text" href="#{target}"><strong>{html.escape(m[2])}</strong>{ctx.inline(m[3])}</a>'
                f'{v}</li>')
        head = (f'<h3 class="recs-head" id="{re.sub(r"[^a-z]+", "-", pl.lower()).strip("-")}">{html.escape(pl)}</h3>'
                f'<p class="recs-legend" data-added>Each recommendation links to its section; the second label is what the audit in Appendix A found.</p>')
        return {"html": f'<div class="recs wide">{head}<ol class="rec-list">{"".join(items)}</ol></div>', "next": idx[-1] + 1}

    # Case studies
    if b["t"] == "p" and t.startswith("**Case study:"):
        m = re.match(r"\*\*Case study:\s*(.+?)\.\s*(.*?)\*\*$", t)
        place, head = m[1], m[2]
        j, rows = i + 1, []
        while j < len(blocks) and blocks[j]["t"] == "p" and re.match(r"\*(Challenge|What they did|Result):\*", blocks[j]["text"]):
            lm = re.match(r"\*(.+?):\*\s*(.*)", blocks[j]["text"])
            if lm[2].strip():   # an empty row (e.g. "Result:" with nothing after it) is left out; see check_text.OMITTED
                rows.append(f'<div><dt>{html.escape(lm[1])}:</dt> <dd>{ctx.inline(lm[2])}</dd></div>')
            j += 1
        return {"html": f'<aside class="case wide" aria-labelledby="case-{ctx.slug(place)}">'
                        f'<h4 class="case-head" id="case-{ctx.slug(place)}"><span class="case-label">Case study: {html.escape(place)}.</span> {ctx.inline(head)}</h4>'
                        f'<dl>{"".join(rows)}</dl></aside>' + diagram(f"case-{ctx.slug(place)}"), "next": j}

    # How to Use This: two audiences
    if b["t"] == "p" and t.startswith("If you are a Mayor or Governor"):
        labels = ["For mayors and governors", "For technical teams"]
        cols = "".join(f'<div class="use-box"><p class="use-label" data-added>{labels[n]}</p><p>{ctx.inline(blocks[i + n]["text"])}</p></div>' for n in range(2))
        return {"html": f'<div class="use wide">{cols}</div>', "next": i + 2}

    # What a CMS provides
    if b["t"] == "p" and t.startswith("**Lifecycle management:**"):
        idx = run_of(ctx, i, lambda x: re.match(r"\*\*[^*]+:\*\*", x))
        items = "".join(f"<li>{ctx.inline(blocks[k]['text'])}</li>" for k in idx)
        return {"html": f'<ul class="rules benefits">{items}</ul>', "next": idx[-1] + 1}

    # Content policy minimum, beside the archival schedule
    if b["t"] == "p" and t.startswith("At a minimum, a content policy should set"):
        idx = run_of(ctx, i + 1, lambda x: len(x) < 60 and not x.startswith("**"))
        items = "".join(f"<li>{ctx.inline(blocks[k]['text'])}</li>" for k in idx)
        return {"html": f'<div class="policy wide"><div class="checklist"><p class="checklist-head">{ctx.inline(t)}</p>'
                        f'<ul>{items}</ul></div>{diagram("archival")}</div>', "next": idx[-1] + 1}

    # Frontier 6: the three approaches
    if b["t"] == "p" and t.startswith("**llms.txt**"):
        idx = [i, i + 1, i + 2]
        status = ["Evidence limited", "Emerging", "Watch"]
        rows = []
        for k, s in zip(idx, status):
            rows.append(f'<div class="approach"><p>{ctx.inline(blocks[k]["text"])}</p><span class="status" data-added>{s}</span></div>')
        return {"html": f'<div class="approaches wide">{"".join(rows)}</div>' + diagram("llms-txt"), "next": idx[-1] + 1}

    # Don'ts
    if b["t"] == "p" and (pl in ("Don’ts", "Don'ts") or pl.startswith(("Don’ts for", "Don'ts for"))):
        idx = run_of(ctx, i + 1, lambda x: x.startswith("**Don"))
        items = "".join(f"<li>{ctx.inline(blocks[k]['text'])}</li>" for k in idx)
        return {"open": (3, f'<h3 id="donts-h">{html.escape(pl)}</h3>', "donts", "donts", html.escape(pl)),
                "html": f'<ul class="dont-list">{items}</ul>' + ("" if ctx.donts_placed else diagram("donts")), "next": idx[-1] + 1}

    # Figure 1 (main text): caption paragraph for the PDF's diagram
    if b["t"] == "p" and t.startswith("*Figure 1."):
        return {"html": diagram("figure-1", CAPTION=ctx.inline(t[1:-1]))
                or f'<p class="note">{ctx.inline(t)}</p>'}

    # Paragraph rendered as the crimson band in the PDF
    if b["t"] == "p" and t.startswith("**They are very good at finding things"):
        m = re.match(r"\*\*(.+?)\*\*\s*(.*)", t)
        band = (f'<div class="band wide"><p class="band-head"><strong>{ctx.inline(m[1])}</strong></p>'
                f'<p class="band-text">{ctx.inline(m[2])}</p></div>')
        return {"html": band + diagram("reach")}

    return None


# ---------------------------------------------------------------- tables, boxes, figures
def table(ctx, i, rows):
    head = ctx.plain(rows[0][0])
    if head.startswith("Roadmap recommendation"):
        return verdict_table(ctx, rows)
    if head == "Term" and len(rows[0]) == 2:   # v4 glossaries
        items = "".join(f"<div><dt>{ctx.inline(r[0].replace('**', ''))}</dt> <dd>{ctx.inline(r[1])}</dd></div>" for r in rows[1:])
        cols = "".join(f"<span>{ctx.inline(c.replace('**', ''))}</span>" for c in rows[0])
        return f'<div class="terms terms--glossary wide"><p class="terms-cols">{cols}</p><dl>{items}</dl></div>'
    nxt = [k for k in range(i + 1, min(i + 4, len(ctx.blocks)))]
    fig = next((k for k in nxt if ctx.blocks[k]["t"] == "rawfigure"), None)
    cap_i = i + 1 if i + 1 < len(ctx.blocks) and ctx.blocks[i + 1]["t"] == "p" and re.fullmatch(r"\*[^*].*\*", ctx.blocks[i + 1]["text"].strip()) else None
    if fig is not None:
        n = re.search(r'title="Figure (\d)"', ctx.blocks[fig]["html"])[1]
        caption = None
        if cap_i is not None and cap_i < fig:
            caption = ctx.inline(ctx.blocks[cap_i]["text"].strip())
            ctx.consumed.add(cap_i)
        between = [k for k in range(i + 1, fig) if k != cap_i]
        if between:   # text sits between table and figure: draw the figure where the table was
            ctx.consumed.add(fig)
            cap = re.search(r"<figcaption><p>(.*?)</p></figcaption>", ctx.blocks[fig]["html"], re.S)[1]
            return ctx.charts.figure(n, cap, data_table=ctx.render_table(rows, "data"), lead_caption=caption, source_rows=rows)
        ctx.pending_table[n] = (ctx.render_table(rows, "data"), caption, rows)
        return ""
    if cap_i is not None:
        ctx.consumed.add(cap_i)
        return (f'<p class="table-title" data-added>{TABLE_TITLES.get(head, "")}</p>' if head in TABLE_TITLES else "") + \
            ctx.render_table(rows, "data") + f'<p class="table-note">{ctx.inline(ctx.blocks[cap_i]["text"].strip())}</p>'

    return ctx.render_table(rows, "data")


TABLE_TITLES = {"Signal": "Share of the steps in a complete answer covered on official sites only, by what we could confirm (number of governments in brackets)"}


def verdict_table(ctx, rows):
    out = ['<div class="table-wrap wide" tabindex="0" role="region" aria-label="What this means for the roadmap"><table class="verdict-table"><thead><tr>'
           + "".join(f'<th scope="col">{ctx.inline(c.replace("**", ""))}</th>' for c in rows[0]) + "</tr></thead><tbody>"]
    for r in rows[1:]:
        label = ctx.plain(r[0])
        m = re.match(r"\*\*(\+{1,3}) (\w+ \d):\*\*\s*(.*)", r[0])
        if m:
            name, cls = MATURITY[m[1]]
            first = f'<span class="badge badge--{cls}">{m[1]} {m[2]}:</span> <span class="vt-sub">{ctx.inline(m[3])}</span>'
        else:
            first = f'<span class="vt-plain">{ctx.inline(r[0])}</span>'
        vm = re.match(r"\*\*(.+?)\*\*\s*(.*)", r[1])
        word = vm[1] if vm else ""
        second = (f'<span class="verdict {verdict_class(word)}">{html.escape(word)}</span> {ctx.inline(vm[2])}') if vm else ctx.inline(r[1])
        rid = verdict_key(label)
        back = ""
        mm = re.match(r"\+{1,3}\s+(Foundation|Accelerate|Frontier)\s+(\d)", label)
        if mm:
            back = f' <a class="vt-back" href="#{mm[1].lower()}-{mm[2]}" data-added>Read recommendation {mm[2]}</a>'
        out.append(f'<tr id="{rid}"><th scope="row">{first}{back}</th><td>{second}</td></tr>')
    out.append("</tbody></table></div>")
    return "\n".join(out)


def example_box(ctx, raw):
    inner = re.search(r"<td>(.*)</td>", raw, re.S)[1]
    inner = inner.replace("<li><p>", "<li>").replace("</p></li>", "</li>")
    m = re.match(r"\s*<p><strong>(\d)\. (.+?)</strong></p>(.*)", inner, re.S)
    n, title, rest = m[1], m[2], m[3]
    rest = re.sub(r"<p><strong>(How often|Why it matters):</strong>", r'<p class="ex-\1"><strong>\1:</strong>', rest)
    rest = rest.replace('class="ex-How often"', 'class="ex-often"').replace('class="ex-Why it matters"', 'class="ex-why"')
    rest = re.sub(r'(<p class="ex-often">.*</p>\s*<p class="ex-why">.*</p>)', r'<div class="ex-foot">\1</div>', rest, flags=re.S)
    return (f'<aside class="example wide" aria-labelledby="example-{n}">'
            f'<h5 class="example-head" id="example-{n}"><span class="example-num">{n}.</span> {title}</h5>{rest}</aside>')


def figure(ctx, i, raw):
    if i in ctx.consumed:
        return ""
    n = re.search(r'title="Figure (\d)"', raw)[1]
    cap = re.search(r"<figcaption><p>(.*?)</p></figcaption>", raw, re.S)[1]
    data, lead, rows = ctx.pending_table.pop(n, (None, None, None))
    return ctx.charts.figure(n, cap, data_table=data, lead_caption=lead, source_rows=rows)


# ---------------------------------------------------------------- navigation
def nav(ctx, toc):
    items, in_app = [], False
    for level, sid, label in toc:
        if sid == "appendix-a":
            in_app = True
            items.append(f'<li class="toc-part"><a href="#{sid}">{label}</a></li>')
            continue
        deep = level >= 3 and not in_app or level >= 5
        if in_app and level in (3, 4):
            deep = False
        if not in_app and level == 3 and not sid.startswith(("foundation", "accelerate", "frontier")):
            deep = True
        cls = "toc-l3" if deep else "toc-l2"
        m = re.match(r'<span class="toc-num"[^>]*>(\d+)</span>(.*)', label)
        short = f"{m[1]} · {html.unescape(m[2])}" if m else html.unescape(re.sub(r"<[^>]+>", "", label))
        items.append(f'<li class="{cls}"><a href="#{sid}" data-short="{html.escape(short)}">{label}</a></li>')
    return (f'<nav class="toc" id="toc" aria-label="Contents" data-added data-open="false"><div class="toc-scroll">'
            f'<p class="toc-head">Contents</p><ol>{"".join(items)}</ol>'
            f'<div class="toc-alt"><a href="part-1-content.md">Markdown version</a><a href="part-1-content.pdf">PDF version</a></div>'
            f"</div></nav>")
