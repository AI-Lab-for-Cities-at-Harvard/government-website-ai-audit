// Convert the findings markdown into a .docx section matching the report (Aptos, built-in heading styles).
// Usage: node md2docx.js <in.md> <figs-dir> <out.docx>
const fs = require("fs"), path = require("path");
const { Document, Packer, Paragraph, TextRun, HeadingLevel, Table, TableRow, TableCell, WidthType, ShadingType,
        ImageRun, AlignmentType, LevelFormat, BorderStyle, ExternalHyperlink } = require("docx");
const [, , IN, FIGS, OUT] = process.argv;
const md = fs.readFileSync(IN, "utf8").split("\n");
const FIGMAP = { "1": "fig1_blocking.png", "2": "fig2_steps_access.png", "3": "fig3_question_type.png",
                 "4": "fig4_content_issues.png", "6": "fig5_models.png", "7": "fig7_websites.png", "8": "fig8_three_models.png" };
const CONTENT_W = 9360; // 6.5in at 1in margins, US Letter

function runs(text, base = {}) {   // **bold**, *italic*, `code`, [link](url)
  const out = []; const re = /(\[[^\]]+\]\([^)\s]+\)|\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)/g; let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), ...base }));
    const t = m[0];
    if (t.startsWith("[")) { const lm = t.match(/^\[([^\]]+)\]\(([^)\s]+)\)$/);
      out.push(new ExternalHyperlink({ link: lm[2], children: runs(lm[1], { ...base, style: "Hyperlink" }) })); }
    else if (t.startsWith("**")) out.push(new TextRun({ text: t.slice(2, -2), bold: true, ...base }));
    else if (t.startsWith("`")) out.push(new TextRun({ text: t.slice(1, -1), font: "Consolas", ...base }));
    else out.push(new TextRun({ text: t.slice(1, -1), italics: true, ...base }));
    last = m.index + t.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), ...base }));
  return out;
}
function box(lines) {   // a "> " block becomes a shaded one-cell panel with a coloured left edge
  const inner = lines.map(l => l.replace(/^>\s?/, ""));
  const paras = [];
  for (const l of inner) {
    if (!l.trim()) continue;
    const b = l.match(/^- (.*)/);
    if (b) paras.push(new Paragraph({ numbering: { reference: "bul", level: 0 }, spacing: { after: 100 }, children: runs(b[1], { size: 21 }) }));
    else paras.push(new Paragraph({ spacing: { after: 100 }, children: runs(l.trim(), { size: 21 }) }));
  }
  const none = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
  return new Table({ width: { size: CONTENT_W, type: WidthType.DXA }, columnWidths: [CONTENT_W],
    borders: { top: none, bottom: none, left: none, right: none, insideHorizontal: none, insideVertical: none },
    rows: [new TableRow({ cantSplit: false, children: [new TableCell({ width: { size: CONTENT_W, type: WidthType.DXA },
      shading: { type: ShadingType.CLEAR, fill: "F2F5F9", color: "auto" },
      borders: { top: none, bottom: none, right: none, left: { style: BorderStyle.SINGLE, size: 24, color: "2F6DB5" } },
      margins: { top: 140, bottom: 80, left: 220, right: 180 }, children: paras })] })] });
}
function cell(text, header, w) {
  return new TableCell({ width: { size: w, type: WidthType.DXA },
    shading: header ? { type: ShadingType.CLEAR, fill: "E8EEF6", color: "auto" } : undefined,
    margins: { top: 60, bottom: 60, left: 100, right: 100 },
    children: [new Paragraph({ children: runs(text.trim(), header ? { bold: true, size: 20 } : { size: 20 }) })] });
}
function table(lines) {
  const rows = lines.filter(l => !/^\|[-| ]+\|$/.test(l.trim())).map(l => l.trim().replace(/^\||\|$/g, "").split("|"));
  const n = rows[0].length; const first = n > 2 ? Math.round(CONTENT_W * 0.34) : Math.round(CONTENT_W * 0.5);
  const widths = [first, ...Array(n - 1).fill(Math.floor((CONTENT_W - first) / (n - 1)))];
  widths[n - 1] += CONTENT_W - widths.reduce((a, b) => a + b, 0);
  return new Table({ width: { size: CONTENT_W, type: WidthType.DXA }, columnWidths: widths,
    rows: rows.map((r, i) => new TableRow({ tableHeader: i === 0, children: r.map((c, j) => cell(c, i === 0, widths[j])) })) });
}
const kids = []; let i = 0, figN = 0;
while (i < md.length) {
  const l = md[i];
  if (!l.trim()) { i++; continue; }
  if (l.startsWith(">")) { const block = []; while (i < md.length && md[i].startsWith(">")) block.push(md[i++]);
    kids.push(box(block)); kids.push(new Paragraph({ spacing: { after: 160 }, children: [] })); continue; }
  if (l.startsWith("|")) { const block = []; while (i < md.length && md[i].startsWith("|")) block.push(md[i++]);
    kids.push(table(block)); kids.push(new Paragraph({ spacing: { after: 120 }, children: [] })); continue; }
  const fig = l.match(/\*\*\[Figure (\d)[^\]]*\]\*\*/);
  if (fig && FIGMAP[fig[1]] && fs.existsSync(path.join(FIGS, FIGMAP[fig[1]]))) {
    const rest = l.replace(fig[0], "").trim();
    if (rest) kids.push(new Paragraph({ style: "BodyText", children: runs(rest) }));
    figN++;
    const buf = fs.readFileSync(path.join(FIGS, FIGMAP[fig[1]]));
    const w = buf.readUInt32BE(16), h = buf.readUInt32BE(20); const W = 576; // 6in in px at 96dpi
    kids.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 120 },
      children: [new ImageRun({ type: "png", data: buf, transformation: { width: W, height: Math.round(W * h / w) },
        altText: { title: `Figure ${figN}`, description: `Figure ${figN}`, name: `figure${figN}` } })] }));
    kids.push(new Paragraph({ style: "Caption", children: [new TextRun({ text: `Figure ${figN}. `, bold: true }), new TextRun("Source: website audit, November 2026. Aggregate results; no government is identified.")] }));
    i++; continue;
  }
  if (fig) {  // figure marker with no image (optional figure): drop the marker, keep the sentence
    const rest = l.replace(fig[0], "").trim();
    if (rest) kids.push(new Paragraph({ style: "BodyText", children: runs(rest) }));
    i++; continue; }
  if (l.startsWith("# ")) { kids.push(new Paragraph({ heading: HeadingLevel.HEADING_2, children: runs(l.slice(2)) })); i++; continue; }
  if (l.startsWith("## ")) { kids.push(new Paragraph({ heading: HeadingLevel.HEADING_3, children: runs(l.slice(3)) })); i++; continue; }
  if (l.startsWith("### ")) { kids.push(new Paragraph({ heading: HeadingLevel.HEADING_4, children: runs(l.slice(4)) })); i++; continue; }
  const b = l.match(/^(\s*)- (.*)/);
  if (b) { kids.push(new Paragraph({ numbering: { reference: "bul", level: b[1].length >= 2 ? 1 : 0 }, children: runs(b[2]) })); i++; continue; }
  const n = l.match(/^(\d+)\. (.*)/);
  if (n) { kids.push(new Paragraph({ numbering: { reference: "num", level: 0 }, children: runs(n[2]) })); i++; continue; }
  kids.push(new Paragraph({ style: "BodyText", children: runs(l.trim()) })); i++;
}
const H = (size, before, after) => ({ run: { font: "Aptos Display", size, bold: false, color: "0F4761" }, paragraph: { spacing: { before, after }, keepNext: true } });
const doc = new Document({
  styles: {
    default: { document: { run: { font: "Aptos", size: 22 } } },
    characterStyles: [
  { id: "Hyperlink", name: "Hyperlink", basedOn: "DefaultParagraphFont", run: { color: "0563C1", underline: { type: "single" } } },
    ],
    paragraphStyles: [
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "BodyText", quickFormat: true, ...H(32, 360, 120), paragraph: { spacing: { before: 360, after: 120 }, keepNext: true, outlineLevel: 1 } },
      { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "BodyText", quickFormat: true, ...H(28, 280, 100), paragraph: { spacing: { before: 280, after: 100 }, keepNext: true, outlineLevel: 2 } },
      { id: "Heading4", name: "Heading 4", basedOn: "Normal", next: "BodyText", quickFormat: true, run: { font: "Aptos", size: 24, bold: true, color: "0F4761" }, paragraph: { spacing: { before: 220, after: 80 }, keepNext: true, outlineLevel: 3 } },
      { id: "BodyText", name: "Body Text", basedOn: "Normal", run: { font: "Aptos", size: 22 }, paragraph: { spacing: { after: 140, line: 276 } } },
      { id: "Caption", name: "Caption", basedOn: "Normal", run: { font: "Aptos", size: 18, color: "595959" }, paragraph: { spacing: { before: 60, after: 200 }, alignment: AlignmentType.CENTER } },
    ],
  },
  numbering: { config: [
    { reference: "bul", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } },
                                 { level: 1, format: LevelFormat.BULLET, text: "–", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 1080, hanging: 270 } } } }] },
    { reference: "num", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] },
  ] },
  sections: [{ properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } }, children: kids }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(OUT, b); console.log("wrote", OUT, kids.length, "blocks,", figN, "figures"); });
