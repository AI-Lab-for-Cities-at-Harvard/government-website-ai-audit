---
name: A Roadmap for Agentic Interfaces in Government
description: Web and print edition of Part 1 (Content), AI Lab for Cities at Harvard University; the PDF edition's institutional page, made navigable.
colors:
  crimson: "#A51C30"
  crimson-deep: "#7E1323"
  crimson-mid: "#C96E7E"
  blush: "#F6E3E6"
  blush-mid: "#E9B8C0"
  blush-ink: "#F3C9D0"
  ink: "#1E1E1E"
  ink-soft: "#4A4642"
  muted: "#655E58"
  stone-dark: "#8C8276"
  stone: "#BDB4A8"
  hairline: "#D9D2C6"
  hairline-light: "#E7E1D7"
  cream: "#F4F1EB"
  paper: "#FFFFFF"
typography:
  display:
    fontFamily: "Source Serif 4, Source Serif Pro, Georgia, Times New Roman, serif"
    fontSize: "clamp(2.4rem, 1.4rem + 4.2vw, 4.6rem)"
    fontWeight: 400
    lineHeight: 1.02
    letterSpacing: "-0.025em"
  headline:
    fontFamily: "Source Serif 4, Source Serif Pro, Georgia, Times New Roman, serif"
    fontSize: "clamp(1.75rem, 1.2rem + 1.6vw, 2.35rem)"
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: "-0.01em"
  title:
    fontFamily: "Source Serif 4, Source Serif Pro, Georgia, Times New Roman, serif"
    fontSize: "clamp(1.4rem, 1.1rem + 0.9vw, 1.8rem)"
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: "-0.01em"
  body:
    fontFamily: "Source Serif 4, Source Serif Pro, Georgia, Times New Roman, serif"
    fontSize: "1.125rem"
    fontWeight: 400
    lineHeight: 1.6
    fontFeature: "lnum"
  label:
    fontFamily: "Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "0.6875rem"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "0.12em"
  data:
    fontFamily: "Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 400
    lineHeight: 1.45
    fontFeature: "tnum"
  numeral:
    fontFamily: "Source Serif 4, Source Serif Pro, Georgia, Times New Roman, serif"
    fontSize: "clamp(3rem, 2rem + 3vw, 4.25rem)"
    fontWeight: 400
    lineHeight: 0.8
    letterSpacing: "-0.02em"
  code:
    fontFamily: "ui-monospace, SF Mono, Menlo, Consolas, monospace"
    fontSize: "0.78rem"
    fontWeight: 400
    lineHeight: 1.6
rounded:
  none: "0px"
  dot: "50%"
spacing:
  gap: "clamp(1rem, 3vw, 2.5rem)"
  panel: "clamp(1.25rem, 3vw, 2.25rem)"
  measure: "68ch"
  toc: "15.5rem"
  runhead: "2.75rem"
components:
  badge-foundation:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.crimson}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0.42em 0.7em 0.38em"
  badge-accelerate:
    backgroundColor: "{colors.blush}"
    textColor: "{colors.crimson}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0.42em 0.7em 0.38em"
  badge-frontier:
    backgroundColor: "{colors.crimson}"
    textColor: "{colors.paper}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0.42em 0.7em 0.38em"
  verdict-supported:
    backgroundColor: "{colors.crimson}"
    textColor: "{colors.paper}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0.45em 0.65em 0.4em"
  verdict-qualified:
    backgroundColor: "{colors.blush}"
    textColor: "{colors.crimson}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0.45em 0.65em 0.4em"
  verdict-consistent:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.crimson}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0.45em 0.65em 0.4em"
  verdict-not-tested:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.muted}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0.45em 0.65em 0.4em"
  case-panel:
    backgroundColor: "{colors.cream}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "{spacing.panel}"
  example-box:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "{spacing.panel}"
  band:
    backgroundColor: "{colors.crimson}"
    textColor: "{colors.paper}"
    rounded: "{rounded.none}"
    padding: "{spacing.panel}"
  approaches-panel:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.cream}"
    rounded: "{rounded.none}"
    padding: "0.5rem clamp(1.25rem, 3vw, 2.25rem)"
  runhead:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.muted}"
    typography: "{typography.label}"
    height: "{spacing.runhead}"
  toc-toggle:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "0.4rem 0.75rem"
  toc-toggle-open:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
  section-index:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink-soft}"
    width: "{spacing.toc}"
  chart-dot-open:
    backgroundColor: "{colors.stone-dark}"
    rounded: "{rounded.dot}"
    size: "0.85rem"
  chart-dot-official:
    backgroundColor: "{colors.crimson}"
    rounded: "{rounded.dot}"
    size: "0.85rem"
  code-panel:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.hairline-light}"
    typography: "{typography.code}"
    rounded: "{rounded.none}"
    padding: "1rem 1.1rem"
---

# Design System: A Roadmap for Agentic Interfaces in Government

## Overview

**Creative North Star: "The Institutional Page, Made Navigable"**

This is a research report that people read to decide, cite in memos and print for briefings. The system is the PDF edition of the report (the author confirmed it as binding) carried onto the web: a white page, serif text set to a readable measure, crimson used as the report's one voice for numerals, rules and labels, warm-grey structure, cream panels for case material and a crimson band for the statements the reader must carry away. The web adds what paper cannot: a sticky running head that names the current section, a section index in the left margin, deep links to every recommendation and finding, and a phone layout in which every chart turns into readable rows.

Density is that of a well-set report, not a dashboard. One text column (about 68 characters) carries the argument; figures, tables and panels may step out into a wider column, and only the crimson appendix band and the cover run full width. Nothing floats, glows or lifts: depth is expressed through tonal panels (cream, crimson, ink) and hairline rules. There is one authored motion: the reach diagram's lines draw once when it enters view.

The same stylesheet prints to the PDF edition: letter pages, running heads and folios in `@page` margins, page breaks before each Part and the appendix, and no element split across a page.

**Key Characteristics:**
- White paper, near-black ink, crimson as the single accent; warm greys for structure and secondary data.
- Source Serif 4 for everything read; Inter for everything scanned (labels, tables, charts, navigation).
- Square corners everywhere; the only round shapes are data dots and lifecycle nodes.
- Flat surfaces; panels are distinguished by fill and a crimson top rule, never by shadow.
- Every chart has a text alternative, a data table and a phone layout.
- One web build, two outputs: the scrolling page and the printed PDF.

## Colors

A restrained institutional palette: one crimson accent with a tint ladder, on white, with warm stone neutrals.

### Primary
- **Harvard Crimson** (`crimson`): the report's voice. Recommendation and finding numerals, maturity badges and verdict chips, tracked-caps labels, table header rules, the cover spine, the band, the official-website data series, link focus rings. 7.5:1 on white, so it carries small text.
- **Deep Crimson** (`crimson-deep`): link text, the keyline pull quote, gap values in charts, emphasis inside example boxes, text selection. Used where crimson must read as text at body size (10.5:1).
- **Rose** (`crimson-mid`): the secondary data mark (weaker bars, the open-ring dot in the audience map) and print link underlines. 3.5:1 on white: graphics only, never text on white.

### Secondary
- **Blush** (`blush`): the lightest tint. Accelerate badge, Qualified verdict chip, Foundation maturity step, a targeted table row, text selection.
- **Blush Mid** (`blush-mid`): the middle tint. Accelerate maturity step, mid bars in the archival diagram, pink org-chart and flow-step boxes.
- **Blush on Crimson** (`blush-ink`): secondary text on crimson and ink grounds (appendix label, org-box sublines, code-panel footers). 5:1 on crimson.

### Neutral
- **Ink** (`ink`): body text and headings; also the dark ground of code panels and the frontier-approaches panel.
- **Warm Charcoal** (`ink-soft`): secondary text, lede, captions' emphasis, inactive section-index links.
- **Taupe Grey** (`muted`): small sans metadata, figure notes, tick labels, the Not-tested verdict. Chosen at 6.4:1 on white and 5.7:1 on cream so the smallest text stays AA.
- **Stone Dark** (`stone-dark`): the open-web data series in every dot chart and the "other 32" unit marks. Chosen at 3.8:1 on white to clear the 3:1 non-text contrast floor for chart marks.
- **Stone** (`stone`): structure only: chart range spans, the contents toggle border, scrollbar thumb. 2:1 on white, so it never carries meaning alone.
- **Hairline** (`hairline`) and **Light Hairline** (`hairline-light`): rules between table rows, rec rows, case-study fields, the index divider, mock-page rows.
- **Cream** (`cream`): the panel ground for case studies, terms, audience boxes, checklists, the statband and the colophon.
- **Paper** (`paper`): the page.

### Named Rules
**The One Voice Rule.** Crimson is the only hue. Every other colour is a tint of it or a warm grey. A second accent hue is a departure from the PDF edition.

**The Chart Contrast Rule.** Data marks clear 3:1 against white: official sites in crimson, open web in stone dark. Stone and hairline are structure, not data. Meaning is never carried by colour alone: every series is also labelled directly and listed in a data table.

**The Small Text Floor.** Grey text is never lighter than taupe grey (`muted`). Rose and stone are never used for text on white.

## Typography

**Display Font:** Source Serif 4 (variable, self-hosted; Georgia fallback)
**Body Font:** Source Serif 4
**Label/Data Font:** Inter (variable, self-hosted; system-ui fallback)
**Code Font:** system monospace stack

**Character:** A literary serif for reading paired with a neutral grotesque for scanning, as in the PDF edition. Serif carries the argument and the big crimson numerals; Inter carries tracked-caps labels, tables, chart text and navigation.

### Hierarchy
- **Display** (400, `clamp(2.4rem, 1.4rem + 4.2vw, 4.6rem)`, 1.02, -0.025em): the cover title only, followed by a 5.5rem crimson rule.
- **Part head** (600, `clamp(2.2rem, 1.4rem + 2.4vw, 3.1rem)`): Part openers, set under a 3px crimson top rule, with the part number in crimson.
- **Headline** (600, `clamp(1.75rem, 1.2rem + 1.6vw, 2.35rem)`, 1.15): h2 sections and recommendation heads.
- **Title** (600, `clamp(1.4rem, 1.1rem + 0.9vw, 1.8rem)`, 1.2): h3; h4 at 1.35rem, h5 at 1.2rem; finding heads `clamp(1.3rem, 1.1rem + 0.6vw, 1.55rem)`.
- **Body** (400, 1.125rem, 1.6; 1.0625rem under 46rem): running text at a 68ch measure, lining numerals, `text-wrap: pretty`. Panels drop to 1rem / 1.55.
- **Lede and keyline** (1.25rem and 1.3rem italic): the opening lede in charcoal; the keyline pull quote in deep crimson between crimson rules.
- **Numeral** (serif 400, crimson): recommendation numbers at `clamp(3rem, 2rem + 3vw, 4.25rem)`, rec-row numbers 1.6rem, stat figures 2.1rem to 4.5rem.
- **Label** (Inter 600 to 700, 0.6875rem, 0.12em to 0.16em tracking, uppercase): badges, verdict chips, table column heads, case-study field names, running head, index head, diagram titles.
- **Data** (Inter 400, 0.9375rem, 1.45, tabular numerals): tables; chart text 12px to 14px; captions 0.78rem in taupe grey.

### Named Rules
**The Read/Scan Split.** Serif for what is read, Inter for what is scanned. A paragraph is never set in Inter; a table, a chart or a label is never set in serif (the one exception is the audience map's row headers, which name governments as text).

**The Label Is Not a Heading Rule.** Tracked caps label a thing that already has content beside it (a badge, a field, a column, a chart). They are never stacked above a section heading as an eyebrow.

## Layout

The page is a two-column grid: a 15.5rem section index on the left and the report. The report is a named-line grid (`full`, `wide`, `text`) with a 68ch text column, a 7rem wide margin on each side and a fluid gutter (`clamp(1rem, 3vw, 2.5rem)`); sections use subgrid so any child can step out. Text, lists and headings sit in `text`; charts, tables, the maturity ladder, the recommendations list, panels and diagrams sit in `wide`; the cover and the appendix band run `full`.

Vertical rhythm is set by heading margins (h2 4.5rem above, h3 3.5rem, recommendation heads 5rem, Part heads 6rem) and panel margins of 1.5rem to 2rem. Panel padding is `clamp(1.25rem, 3vw, 2rem)` vertical and `clamp(1.25rem, 3vw, 2.25rem)` horizontal.

Breakpoints:
- **68rem**: the index leaves the margin and becomes a slide-in panel from the right, opened by a "Contents" toggle in the running head; the title leaves the running head.
- **46rem**: body steps down to 1.0625rem; every multi-column device (audience boxes, interfaces, maturity, terms, case fields, policy, diagrams) collapses to one column; the recommendations list reflows badge and verdict under the text; dot charts are replaced by chart rows; the verdict table becomes stacked records; the reach diagram becomes two lists.

Print: letter, 0.8in by 0.85in margins, 10.5pt / 1.5 body at full measure, running head and folio in `@page` margin boxes, Part openers and the appendix start on a new page, and panels, charts, diagrams and table rows never split.

## Elevation & Depth

The system is flat. Depth is tonal: white page, cream panels, a crimson band, an ink panel. Panels are separated from the page by fill and a 3px crimson top rule, not by shadow.

### Shadow Vocabulary
- **Drawer edge** (`box-shadow: -12px 0 32px -16px rgb(30 30 30 / 0.35)`): the slide-in section index on narrow screens only, because it overlaps the text.
- **Scroll hint** (`box-shadow: inset -12px 0 10px -10px rgb(30 30 30 / 0.25)`): the right edge of a sideways-scrolling table on phones.
- **Chip press hint** (`box-shadow: 0 2px 6px -2px rgb(126 19 35 / 0.45)`): hover on a linked verdict chip.

### Named Rules
**The Flat Page Rule.** Nothing on the page casts a shadow at rest. A shadow appears only where something overlaps the text (the drawer) or signals scroll or hover.

**The Running Head Exception.** The running head is the only translucent surface: paper at 94% with a 10px blur, so the section name stays legible over scrolling text.

## Shapes

Square corners throughout: panels, badges, chips, buttons, boxes and bars have no radius. The circle is reserved for data: chart dots, the open-ring dot in the audience map, lifecycle nodes and the search-box glyph. Rules do the structural work: 1px hairlines between rows, 1.5px crimson under table column heads, 3px crimson on top of panels and Part heads, 4px to 5px rules on the cover's Part rail and interface list, and a crimson spine (`clamp(1.25rem, 3vw, 2.25rem)`, 0.42in in print) down the cover's left edge. A crimson diagonal cross marks each "don't".

## Components

### Maturity Badges
Square, tracked-caps chips with a 1px crimson border that encode the three maturity levels by fill, darkening with ambition: **Foundation** outline (white ground, crimson text), **Accelerate** tinted (blush ground), **Frontier** solid (crimson ground, white text). Text carries the level as plus signs and words ("+ Foundation", "+++ Frontier 6"), so the fill is never the only cue. They sit beside recommendation numerals, in the recommendations list and in the verdict table.

### Verdict Chips
Same geometry as badges; they report what the audit found for each recommendation. **Supported / Strongly supported** solid crimson; **Qualified** blush with no visible border; **Consistent** outline; **Not tested / Not yet testable** outline in taupe grey. Linked chips jump to the verdict table row, which highlights on `:target`, and carry a "back" link.

### Recommendations List
A ruled list (hairline top and between rows): a 1.6rem crimson serif numeral, the recommendation text (bold lead in ink, rest in charcoal), the maturity badge, then the verdict chip at a fixed 9.5rem. Under 46rem badge and chip drop beneath the text.

### Recommendation and Finding Heads
Recommendation heads set a large crimson serif numeral with the badge to its right and the title on the next line, followed by a "Verdict" label and chip. Appendix findings use a 2.1rem square crimson-outlined number box beside the heading.

### Case-Study Panel
Cream ground, 3px crimson top rule, square. A serif head with the place name in crimson, then a definition list of fields: tracked-caps crimson field name in a 9rem column, serif text beside it, hairline between fields. Fields stack under 46rem.

### Example Box
White ground with a hairline border and a 3px crimson top rule, square. Numbered head, a bulleted list, a cream "what often happens" strip, and a two-column foot of tracked-caps labelled notes.

### Crimson Band
Full crimson ground, white serif text, inset padding, square: the carried-away statement for a section. The appendix opener uses the same band at full width with a blush-ink label.

### Frontier Approaches Panel
Ink ground, cream text, rows divided by charcoal rules, each with a tracked-caps status tag outlined in rose.

### Dot Charts
Inline SVG in Inter. Each row is one question group: a stone range span between an open-web dot (stone dark) and an official-website dot (crimson), values labelled directly, the gap value in deep crimson at right. Hairline gridlines, taupe ticks, a dashed crimson reference line where needed. The figure carries a sentence title (numbered in crimson tracked caps), a caption in taupe and a "Data table" disclosure holding the data table. Under 46rem the SVG is visually hidden (it stays available to assistive tech) and the same data renders as **chart rows**: label and gap on one line, a 1rem track with the two dots, and the two values beneath in their series colours.

### Data Tables
Inter at 0.9375rem with tabular numerals, no fills and no vertical rules: tracked-caps crimson column heads over a 1.5px crimson rule, hairlines between rows, numbers right-aligned. Wide tables scroll inside a focusable, labelled region with an inset shadow hint; the audience map pins its row headers; the verdict table becomes stacked records on phones.

### Diagrams
Subject-specific figures carried over from the PDF edition and drawn in HTML and CSS where possible (lifecycle, unit squares, archival bars, journey, org chart, audit flow, search comparison, Markdown and llms.txt code panels, waffle, sample bar) or inline SVG (reach). Each takes a crimson tracked-caps title, a taupe note, the palette tints only, and a one-column phone layout. Code panels are ink with light text; the Markdown twin panel is cream.

### Running Head
Sticky, 2.75rem, translucent paper with a hairline bottom. Left: the report title in small tracked caps (hidden over the cover). Right: the Part in crimson and the current section in charcoal, updated on scroll. Under 68rem it gains a square "Contents" toggle that inverts to ink when open.

### Section Index
The left-margin navigation: Inter, 0.8125rem, charcoal links with crimson serif section numbers, nested entries indented in taupe, the current entry in crimson semibold with `aria-current`. Parts are separated by hairlines. Under 68rem it becomes a right-hand drawer that closes on Escape.

### Cover
Crimson spine on the left, the title at display scale with a short crimson rule, the subtitle in charcoal, the byline (name in serif), the institution line in tracked caps, a line drawing of a web page turning into structured content, and the Part 1 / 2 / 3 rail with the current part ruled in crimson.

### Links and Focus
Deep-crimson links with a thin crimson underline at 45% that thickens to 2px on hover. Focus is a 2px crimson outline offset 3px on every interactive element, including scrolling regions.

## Do's and Don'ts

### Do:
- **Do** take every colour from the `:root` tokens; crimson is the only hue.
- **Do** set reading text in Source Serif 4 at a 68ch measure and set labels, tables and charts in Inter.
- **Do** keep corners square and depth tonal: cream, crimson or ink panels with a 3px crimson top rule.
- **Do** encode maturity as outline, tinted and solid fills, with the level also written in the badge text.
- **Do** give every chart a sentence title, direct labels, a caption, a data table, and a phone layout of chart rows.
- **Do** draw open-web marks in stone dark (`stone-dark`) and official-website marks in crimson so both clear 3:1.
- **Do** keep small grey text at taupe grey (`muted`) or darker.
- **Do** let figures, tables and panels step out to the wide column and keep text in the text column.
- **Do** keep panels, charts, diagrams and table rows unbroken in print, and start each Part on a new page.

### Don't:
- **Don't** put a tracked-caps eyebrow or kicker above a heading; labels belong to badges, fields, columns and figures.
- **Don't** build rows of large headline numbers as a section opener; a number earns display size only inside the figure that explains it.
- **Don't** give a finding more than one visual; one chart or diagram per finding.
- **Don't** round corners, add drop shadows to panels or introduce a second accent hue.
- **Don't** use rose (`crimson-mid`), stone (`stone`) or hairline greys for text on white.
- **Don't** let colour alone carry a series or a verdict; label it in words.
- **Don't** change the report's wording in a component; layout may change, words may not.
