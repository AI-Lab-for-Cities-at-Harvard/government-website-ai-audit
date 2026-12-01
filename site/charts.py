"""Charts for Appendix A, drawn as accessible inline SVG from the repository's aggregate data (data/).

Every chart: an SVG with a text description, the figure caption from the report, and its data as a
table (the report's own table where it has one, otherwise a table generated from data/, marked
data-added)."""
import csv
import html
from pathlib import Path

DATA = next(p for p in (Path(__file__).resolve().parent.parent / d for d in ("findings_data", "data")) if p.exists())   # "data" in the published repository
OPEN, OFFICIAL = "#8C8276", "#A51C30"


def rows(name):
    with open(DATA / name, newline="") as fh:
        return list(csv.DictReader(fh))


def esc(s):
    return html.escape(str(s), quote=True)


def pct(v):
    return f"{float(v):.0f}%"


# ---------------------------------------------------------------- dumbbell: open web vs official sites only
def dumbbell(cid, items, title, desc, xmax=70, gap_label="Gap", note=None):
    """items: [(label, open_pct, official_pct, gap_text)]; note: (row_a, row_b, text) brackets the official-sites drop."""
    W, left, right, top, rowh = 720, 250, 70, 46, 54
    H = top + rowh * len(items) + 34 + (34 if note else 0)
    x = lambda v: left + (W - left - right) * float(v) / xmax
    g = [f'<svg class="chart-svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="{cid}-t {cid}-d" focusable="false">',
         f'<title id="{cid}-t">{esc(title)}</title><desc id="{cid}-d">{esc(desc)}</desc>']
    # legend
    g.append(f'<g class="legend" font-size="13"><circle cx="{left}" cy="16" r="6" fill="{OPEN}"/>'
             f'<text x="{left + 12}" y="20.5">Open web</text>'
             f'<circle cx="{left + 110}" cy="16" r="6" fill="{OFFICIAL}"/><text x="{left + 122}" y="20.5">Official sites only</text>'
             f'<text x="{W - 4}" y="20.5" text-anchor="end" class="gap-head">{esc(gap_label)}</text></g>')
    for t in range(0, xmax + 1, 10):
        g.append(f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{top - 8}" y2="{H - 30}" class="grid"/>'
                 f'<text x="{x(t):.1f}" y="{H - 10}" text-anchor="middle" class="tick">{t}%</text>')
    for k, (label, o, f, gap) in enumerate(items):
        cy = top + rowh * k + rowh / 2 - 6
        lines = label if isinstance(label, list) else [label]
        ty = cy + 5 - (len(lines) - 1) * 8
        g.append('<text class="row-label" x="0" y="{:.1f}">'.format(ty) + "".join(
            f'<tspan x="0" dy="{0 if n == 0 else 16}">{esc(s)}</tspan>' for n, s in enumerate(lines)) + "</text>")
        g.append(f'<line x1="{x(o):.1f}" x2="{x(f):.1f}" y1="{cy}" y2="{cy}" class="span"/>')
        lo, hi = (o, f) if float(o) <= float(f) else (f, o)
        for v, col in ((o, OPEN), (f, OFFICIAL)):
            g.append(f'<circle cx="{x(v):.1f}" cy="{cy}" r="7" fill="{col}"/>')
        # value labels outside the pair
        g.append(f'<text x="{x(lo) - 12:.1f}" y="{cy + 4.5}" text-anchor="end" class="val" fill="{OPEN if lo == o else OFFICIAL}">{pct(lo)}</text>')
        g.append(f'<text x="{x(hi) + 12:.1f}" y="{cy + 4.5}" class="val" fill="{OPEN if hi == o else OFFICIAL}">{pct(hi)}</text>')
        g.append(f'<text x="{W - 4}" y="{cy + 4.5}" text-anchor="end" class="gap">{esc(gap)}</text>')
    if note:
        a, b, text = note
        ya, yb = top + rowh * a + rowh / 2 - 6, top + rowh * b + rowh / 2 - 6
        xa, xb = x(items[a][2]), x(items[b][2])
        g.append(f'<path d="M{xa:.1f} {ya + 9:.1f} V{yb + 22:.1f} H{xb:.1f} V{yb + 9:.1f}" fill="none" class="note-line"/>'
                 f'<text x="{(xa + xb) / 2:.1f}" y="{yb + 40:.1f}" text-anchor="middle" class="note-t">{esc(text)}</text>')
    g.append("</svg>")
    return "".join(g)


def dumbbell_rows(items, xmax=70, note=None):
    """Phone version of a dot chart: one row per item, real-size text."""
    out = ['<ul class="chart-rows" aria-hidden="true" data-added>']
    for label, o, f, gap in items:
        lab = " ".join(label) if isinstance(label, list) else label
        lo, hi = sorted((float(o), float(f)))
        out.append(f'<li><p class="cr-label">{esc(lab)} <span class="cr-gap">{esc(gap)}</span></p>'
                   f'<p class="cr-track"><span class="cr-span" style="left:{lo / xmax * 100:.1f}%;width:{(hi - lo) / xmax * 100:.1f}%"></span>'
                   f'<span class="cr-dot cr-dot--open" style="left:{float(o) / xmax * 100:.1f}%"></span>'
                   f'<span class="cr-dot cr-dot--off" style="left:{float(f) / xmax * 100:.1f}%"></span></p>'
                   + ('<p class="cr-vals">' + "".join(
                       f'<span class="{c}">{t}</span>' for _, c, t in sorted(
                           [(float(o), "cr-v--open", f"Open web {pct(o)}"), (float(f), "cr-v--off", f"Official sites only {pct(f)}")])) + "</p></li>"))
    if note:
        out.append(f'<li class="cr-note">{esc(note[2])}</li>')
    out.append("</ul>")
    return "".join(out)


def bar_rows(items, unit="%", of=None, xmax=70, strong=4):
    out = ['<ul class="chart-rows chart-rows--bars" aria-hidden="true" data-added>']
    for k, (label, v) in enumerate(items):
        val = f"{v} of {of}" if of else pct(v)
        out.append(f'<li><p class="cr-label">{esc(label)} <span class="cr-gap">{esc(val)}</span></p>'
                   f'<p class="cr-bar"><span style="width:{float(v) / xmax * 100:.1f}%" class="{"cr-strong" if k < strong else ""}"></span></p></li>')
    out.append("</ul>")
    return "".join(out)


# ---------------------------------------------------------------- horizontal bars (content problems)
def bars(cid, items, title, desc, xmax=70, strong=4):
    W, left, right, top, rowh = 720, 390, 56, 8, 40
    H = top + rowh * len(items) + 30
    x = lambda v: left + (W - left - right) * float(v) / xmax
    g = [f'<svg class="chart-svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="{cid}-t {cid}-d" focusable="false">',
         f'<title id="{cid}-t">{esc(title)}</title><desc id="{cid}-d">{esc(desc)}</desc>']
    for t in range(0, xmax + 1, 10):
        g.append(f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{top}" y2="{H - 24}" class="grid"/>'
                 f'<text x="{x(t):.1f}" y="{H - 6}" text-anchor="middle" class="tick">{t}%</text>')
    for k, (label, v) in enumerate(items):
        y0 = top + rowh * k + 6
        col = OFFICIAL if k < strong else "#C96E7E"
        g.append(f'<text class="row-label" x="{left - 12}" y="{y0 + 19}" text-anchor="end">{esc(label)}</text>')
        g.append(f'<rect x="{left}" y="{y0}" width="{x(v) - left:.1f}" height="28" fill="{col}"/>')
        g.append(f'<text x="{x(v) + 8:.1f}" y="{y0 + 19}" class="val" fill="{col if k < strong else "#7E1323"}">{pct(v)}</text>')
    g.append("</svg>")
    return "".join(g)


# ---------------------------------------------------------------- scatter (websites vs official-only score)
SHAPES = {"US cities": ("circle", OFFICIAL), "Cities outside the US": ("square", "#4A4642")}


def mark(shape, cx, cy, col, r=6.5):
    if shape == "circle":
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{col}" fill-opacity="0.85" stroke="#fff" stroke-width="1"/>'
    if shape == "square":
        return f'<rect x="{cx - r + 1:.1f}" y="{cy - r + 1:.1f}" width="{2 * r - 2}" height="{2 * r - 2}" fill="{col}" fill-opacity="0.85" stroke="#fff" stroke-width="1"/>'
    return f'<path d="M{cx:.1f} {cy - r - 1:.1f} L{cx + r:.1f} {cy + r - 1:.1f} L{cx - r:.1f} {cy + r - 1:.1f} Z" fill="{col}" fill-opacity="0.9" stroke="#fff" stroke-width="1"/>'


T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179,
        13: 2.160, 14: 2.145, 15: 2.131, 16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093, 20: 2.086, 25: 2.060, 30: 2.042}


def ols(xs, ys):
    """Least-squares line with the 95% confidence band of the fitted mean (classical standard errors)."""
    n = len(xs); mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((a - mx) ** 2 for a in xs)
    b = sum((a - mx) * (c - my) for a, c in zip(xs, ys)) / sxx
    a0 = my - b * mx
    s2 = sum((c - a0 - b * a) ** 2 for a, c in zip(xs, ys)) / (n - 2)
    t = T975.get(n - 2) or T975[min(T975, key=lambda k: abs(k - (n - 2)))]
    half = lambda x0: t * (s2 * (1 / n + (x0 - mx) ** 2 / sxx)) ** 0.5
    return {"slope": b, "intercept": a0, "n": n, "lo": min(xs), "hi": max(xs), "half": half,
            "r2": 1 - s2 * (n - 2) / sum((c - my) ** 2 for c in ys)}


def scatter(cid, pts, title, desc, W=720, H=400, cls="chart-svg", fit=None, xlabel="Separate websites across the six answer keys"):
    left, right, top, bottom = 64 if W > 500 else 40, 24 if W > 500 else 14, (40 if W > 500 else 84) + (0 if not fit or W > 500 else 24), 52
    xs = [p[1] for p in pts]
    xmax = (int(max(xs)) // 5 + 1) * 5
    x = lambda v: left + (W - left - right) * float(v) / xmax
    y = lambda v: H - bottom - (H - top - bottom) * float(v) / 80
    g = [f'<svg class="{cls}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="{cid}-t {cid}-d" focusable="false">',
         f'<title id="{cid}-t">{esc(title)}</title><desc id="{cid}-d">{esc(desc)}</desc>']
    if W <= 500:
        g[0] = f'<svg class="{cls}" viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false" data-added>'
        g.pop()
    lx = left
    for k, (name, (shape, col)) in enumerate(SHAPES.items()):
        ly = 16 if (W > 500 or k == 0) else 40
        g.append(mark(shape, lx + 6, ly, col) + f'<text x="{lx + 18}" y="{ly + 4.5}" class="legend-t">{esc(name)}</text>')
        if W > 500:
            lx += 22 + len(name) * 7.4 + 26
    if fit:
        ly = 16 if W > 500 else 64
        g.append(f'<rect x="{lx}" y="{ly - 7}" width="20" height="14" class="fit-band"/><line x1="{lx}" x2="{lx + 20}" y1="{ly}" y2="{ly}" class="fit-line"/>'
                 f'<text x="{lx + 26}" y="{ly + 4.5}" class="legend-t">US cities trend, shaded 95% band</text>')
    for t in range(0, 81, 20):
        g.append(f'<line x1="{left}" x2="{W - right}" y1="{y(t):.1f}" y2="{y(t):.1f}" class="grid"/>'
                 f'<text x="{left - 10}" y="{y(t) + 4:.1f}" text-anchor="end" class="tick">{t}%</text>')
    for t in range(0, xmax + 1, 5):
        g.append(f'<text x="{x(t):.1f}" y="{H - bottom + 20}" text-anchor="middle" class="tick">{t}</text>')
    g.append(f'<line x1="{left}" x2="{W - right}" y1="{y(50):.1f}" y2="{y(50):.1f}" class="ref"/>'
             f'<text x="{W - right}" y="{y(50) - 7:.1f}" text-anchor="end" class="ref-t">Half of a complete answer</text>')
    if fit:
        steps = [fit["lo"] + (fit["hi"] - fit["lo"]) * k / 40 for k in range(41)]
        yv = lambda x0: fit["intercept"] + fit["slope"] * x0
        upper = " ".join(f"{x(a):.1f},{y(yv(a) + fit['half'](a)):.1f}" for a in steps)
        lower = " ".join(f"{x(a):.1f},{y(yv(a) - fit['half'](a)):.1f}" for a in reversed(steps))
        g.append(f'<polygon points="{upper} {lower}" class="fit-band"/>'
                 f'<line x1="{x(fit["lo"]):.1f}" y1="{y(yv(fit["lo"])):.1f}" x2="{x(fit["hi"]):.1f}" y2="{y(yv(fit["hi"])):.1f}" class="fit-line"/>')
        ex, ey = x(fit["hi"]), y(yv(fit["hi"]))
        lx_, ly_ = ex + (14 if W > 500 else 6), y(6)
        slope = f"{fit['slope']:.1f}".replace("-", "−")
        g.append(f'<path d="M{ex:.1f} {ey:.1f} L{lx_ - 3:.1f} {ly_ - 14:.1f}" class="fit-lead"/>'
                 f'<text x="{lx_:.1f}" y="{ly_ - 4:.1f}" class="fit-t">US cities: {slope} points</text>'
                 f'<text x="{lx_:.1f}" y="{ly_ + 11:.1f}" class="fit-t">per official website</text>')
    g.append(f'<text x="{(left + W - right) / 2:.1f}" y="{H - 8}" text-anchor="middle" class="axis-t">{esc(xlabel)}</text>'
             + (f'<text transform="translate(16 {(top + H - bottom) / 2:.1f}) rotate(-90)" text-anchor="middle" class="axis-t">Steps covered, official sites only</text>'
                if W > 500 else f'<text x="0" y="{top - 14}" class="axis-t">Steps covered, official sites only</text>'))
    for grp, wx, v in pts:
        shape, col = SHAPES[grp]
        g.append(mark(shape, x(wx), y(v), col))
    g.append("</svg>")
    return "".join(g)


# ---------------------------------------------------------------- tables generated from data/
def gen_table(head, body):
    out = ['<div class="table-wrap"><table class="data" data-added><thead><tr>'
           + "".join(f'<th scope="col">{esc(h)}</th>' for h in head) + "</tr></thead><tbody>"]
    for r in body:
        out.append("<tr>" + f'<th scope="row">{esc(r[0])}</th>' + "".join(f"<td>{esc(c)}</td>" for c in r[1:]) + "</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


# ---------------------------------------------------------------- the six figures
def wrap(label, width=30):
    words, lines, cur = label.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    lines.append(cur)
    return lines if len(lines) > 1 else label


def from_rows(source_rows):
    """Dumbbell items from the report's own table: label, open web, official only, and its gap column if it has one."""
    head = [c.replace("*", "").strip().lower() for c in source_rows[0]]
    gi = next((k for k, h in enumerate(head) if h == "gap"), None)
    items = []
    for r in source_rows[1:]:
        o, f = (float(c.strip("% *")) for c in r[1:3])
        gap = r[gi].replace("*", "").strip() if gi is not None else f"{o - f:.0f} points"
        items.append((wrap(r[0].replace("*", "").strip()), o, f, gap))
    return items


def build_chart(n, source_rows=None):
    if source_rows and n in ("1", "2", "3", "6"):
        titles = {"1": "Blocking AI tools widens the gap between the open web and official sites",
                  "2": "With search, blocked steps are found elsewhere; on official sites, they are lost",
                  "3": "Answers fail where residents' needs cross departments",
                  "6": "Three models, same questions: the size of the gap depends on the model"}
        items = from_rows(source_rows)
        desc = "Dot chart. " + "; ".join(f"{(' '.join(l) if isinstance(l, list) else l)}: open web {pct(o)}, official sites only {pct(f)}, gap {g}" for l, o, f, g in items) + "."
        note = (0, 1, f"−{items[0][2] - items[1][2]:.0f} points on official sites alone") if n == "2" else None
        return titles[n], dumbbell(f"ch{n}", items, titles[n], desc, note=note) + dumbbell_rows(items, note=note), None
    if n == "1":
        r = {(d["group"], d["tool_setup"]): d["steps_covered_pct"] for d in rows("chart_tool_setup_by_blocking.csv")}
        groups = [("all", "All questions"), ("question_fully_reachable", "Every official source reachable"),
                  ("question_has_blocked_source", ["At least one official source", "refused AI tools"])]
        items = [(l, r[(k, "Open web")], r[(k, "Official sites only")],
                  f'{float(r[(k, "Open web")]) - float(r[(k, "Official sites only")]):.0f} points') for k, l in groups]
        return ("Blocking AI tools widens the gap between the open web and official sites",
                dumbbell("ch1", items, "Steps covered by setup and blocking",
                         "Dot chart. " + "; ".join(f"{(' '.join(l) if isinstance(l, list) else l)}: open web {pct(o)}, official sites only {pct(f)}" for l, o, f, _ in items) + "."), None)
    if n == "2":
        r = {(d["tool_setup"], d["step_access"]): d["steps_covered_pct"] for d in rows("chart_steps_by_access.csv")}
        items = [("Step on a reachable page", r[("Open web", "Reachable")], r[("Official sites only", "Reachable")],
                  f'{float(r[("Open web", "Reachable")]) - float(r[("Official sites only", "Reachable")]):.0f} points'),
                 (["Step on a page that", "refused AI tools"], r[("Open web", "Blocked")], r[("Official sites only", "Blocked")],
                  f'{float(r[("Open web", "Blocked")]) - float(r[("Official sites only", "Blocked")]):.0f} points')]
        return ("A refusal costs little on the open web and a lot on official sites alone",
                dumbbell("ch2", items, "Steps covered, reachable vs refused pages",
                         "Dot chart. " + "; ".join(f"{(' '.join(l) if isinstance(l, list) else l)}: open web {pct(o)}, official sites only {pct(f)}" for l, o, f, _ in items) + "."), None)
    if n == "3":
        items = []
        for r in (source_rows or [])[1:]:
            o, f = (float(c.strip("% *")) for c in r[1:3])
            items.append((r[0].replace("**", ""), o, f, f"{o - f:.0f} points"))
        return ("Life experiences score about 12 points lower in both setups",
                dumbbell("ch3", items, "Steps covered by question type",
                         "Dot chart. " + "; ".join(f"{l}: open web {pct(o)}, official sites only {pct(f)}" for l, o, f, _ in items) + "."), None)
    if n == "4":
        data = rows("chart_websites_vs_official.csv")
        pts = [(d["group"], float(d["official_websites_in_answer_keys"]), float(d["official_only_pct"])) for d in data]
        us = [(w, v) for g_, w, v in pts if g_ == "US cities"]
        fit = ols([w for w, _ in us], [v for _, v in us])
        xl = "Official websites across a city's six answer keys"
        desc = (f"Scatter plot of {len(pts)} cities: the number of separate official websites across the six answer keys (horizontal) "
                f"against the share of steps covered on official sites only (vertical), for US cities and cities outside the US. "
                f"More official websites go with lower scores. A fitted line for the {fit['n']} US cities falls {abs(fit['slope']):.1f} points "
                f"per additional official website (R squared {fit['r2']:.2f}), shown with its 95% confidence band.")
        table = gen_table(["City group", "Official websites in the answer keys", "All websites in the answer keys", "Steps covered, official sites only"],
                          sorted([(d["group"], d["official_websites_in_answer_keys"], d["websites_in_answer_keys"], pct(d["official_only_pct"])) for d in data],
                                 key=lambda r: (r[0], int(r[1]))))
        return ("The more official websites a city's answers are spread across, the less its own sites can answer",
                scatter("ch4", pts, "Official websites vs official-only score", desc, fit=fit, xlabel=xl)
                + scatter("ch4m", pts, "", "", W=380, H=440, cls="chart-svg-phone", fit=fit, xlabel=xl), table)
    if n == "5":
        data = [(d["issue"], d["pct_of_slots"]) for d in rows("chart_content_issues.csv")]
        desc = "Bar chart. " + "; ".join(f"{l}: {pct(v)}" for l, v in data) + "."
        table = gen_table(["Problem", "Share of the 243 question topics"], [(l, pct(v)) for l, v in data])
        return ("Content problems the roadmap describes are widespread", bars("ch5", data, "Content problems by share of question topics", desc) + bar_rows(data), table)
    if n == "6":
        items = [(d["model"], d["open_web_pct"], d["official_only_pct"],
                  f'{float(d["open_web_pct"]) - float(d["official_only_pct"]):+.0f} points'.replace("+", "").replace("-", "−"))
                 for d in rows("chart_three_models.csv")]
        return ("On official sites alone the three models land close together; on the open web they diverge",
                dumbbell("ch6", items, "Steps covered by model and setup",
                         "Dot chart, same 234 questions. " + "; ".join(f"{l}: open web {pct(o)}, official sites only {pct(f)}" for l, o, f, _ in items) + "."), None)
    raise KeyError(n)


def figure(n, caption_html, data_table=None, lead_caption=None, source_rows=None):
    title, svg, generated = build_chart(n, source_rows)
    table = data_table or generated
    details = (f'<details class="chart-data"><summary data-added>Data table</summary>{table}</details>') if table else ""
    lead = f'<p class="chart-sub">{lead_caption}</p>' if lead_caption else ""
    return (f'<figure class="chart wide" id="figure-a{n}">'
            f'<p class="chart-title" data-added>{esc(title)}</p>'
            f'{svg}{details}{lead}<figcaption>{caption_html}</figcaption></figure>')


def platforms():
    """Finding 9: counts of the 39 governments' main websites (values as stated in the report's list)."""
    data = [("Run a CMS we could identify", 35), ("Use robots.txt to block named AI crawlers", 6),
            ("Refused our research tool on the home page", 3), ("Publish an llms.txt file", 2), ("Offer Markdown versions of pages", 0)]
    W, left, right, top, rowh, xmax = 720, 330, 80, 8, 38, 40
    H = top + rowh * len(data) + 30
    x = lambda v: left + (W - left - right) * v / xmax
    g = [f'<svg class="chart-svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="ch9-t ch9-d" focusable="false">',
         '<title id="ch9-t">Platform readiness of the 39 main websites</title>',
         '<desc id="ch9-d">Bar chart. ' + "; ".join(f"{l}: {v} of 39" for l, v in data) + ".</desc>"]
    for t in range(0, xmax + 1, 10):
        g.append(f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{top}" y2="{H - 24}" class="grid"/>'
                 f'<text x="{x(t):.1f}" y="{H - 6}" text-anchor="middle" class="tick">{t}</text>')
    for k, (label, v) in enumerate(data):
        y0 = top + rowh * k + 7
        col = OFFICIAL if k == 0 else "#C96E7E"
        g.append(f'<text class="row-label" x="{left - 12}" y="{y0 + 17}" text-anchor="end">{esc(label)}</text>')
        if v:
            g.append(f'<rect x="{left}" y="{y0}" width="{x(v) - left:.1f}" height="24" fill="{col}"/>')
        g.append(f'<rect x="{x(v) + 4:.1f}" y="{y0 + 3}" width="58" height="18" fill="#fff"/>'
                 f'<text x="{x(v) + 8:.1f}" y="{y0 + 17}" class="val" fill="{OFFICIAL if k == 0 else "#7E1323"}">{v} of 39</text>')
    g.append("</svg>")
    table = gen_table(["Main website", "Governments (of 39)"], [(l, v) for l, v in data])
    return (f'<figure class="chart wide" id="figure-a9" data-added>'
            f'<p class="chart-title">Platforms are not ready for AI tools yet</p>'
            f'{"".join(g)}{bar_rows(data, of=39, xmax=40, strong=1)}<details class="chart-data"><summary>Data table</summary>{table}</details>'
            f'<figcaption>Source: website audit, November 2026. Count of the 39 governments’ main websites.</figcaption></figure>')
