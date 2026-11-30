# Web edition

The report as an accessible web page, built from `report/Roadmap_Agentic_Interfaces_Content.md` and the aggregate data in `data/`.

To publish a new draft of the report in one step (Word → Markdown → web page → PDF, each checked):

```
python3 site/update_from_word.py ~/Downloads/Roadmap_Agentic_Interfaces_Content_v_3.docx --commit "Report: new draft" --push
```

The steps on their own:

```
python3 site/build.py        # writes site/index.html, style.css, app.js and part-1-content.md
python3 site/check_text.py   # confirms every word of the report appears, in order, unchanged
sh site/export_pdf.sh        # prints the tagged, bookmarked PDF (needs Google Chrome)
```

- **Words:** the report's text comes only from the Markdown. Navigation, diagrams, charts and badges added by the web edition are marked `data-added`, and `check_text.py` fails if any of the report's words are added, dropped or changed.
- **Design:** follows the PDF edition (Source Serif 4 and Inter, crimson and warm greys). Diagrams are in `src/diagrams/`, charts are drawn from `data/` by `charts.py`, and every chart has a text description and a data table.
- **Publishing:** `.github/workflows/pages.yml` rebuilds and checks the page and publishes `site/` with GitHub Pages. The PDF is exported locally and committed.
- Standard library only; no build tools or packages.
