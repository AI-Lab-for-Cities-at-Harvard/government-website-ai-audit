# Government website AI audit

Materials for *A Roadmap for Agentic Interfaces in Government* (AI Lab for Cities at Harvard): the article, an audit of how AI tools answer residents' questions on government websites, and the methodology and code to repeat it.

**Private for now.** Results are aggregate. No audited government is named in the audit materials.

## Contents

| Folder | What it is |
|---|---|
| `report/` | Markdown copy of the article, *A Roadmap for Agentic Interfaces in Government* (content section, draft v3), converted word for word from the Word file, comments left out. Appendix A contains the audit findings. Images are in `report/media/`. |
| `findings/` | Markdown copy of the findings section on its own (v3, with the three example boxes), converted word for word from the Word file, with its figures in `findings/media/`. |
| `figures/` | The figures at full resolution, drawn from `data/`. |
| `data/` | Aggregate results: `findings_tables.json` (every number in the findings, with sample sizes), chart-ready `chart_*.csv` series, and `governments_anonymized.csv`, one row per audited government with names removed (see `governments_anonymized.columns.md`). |
| `methodology/` | The methodology, question sets, instructions for the AI models that build answer keys, answer questions and grade answers, and the code. Place configuration is replaced by templates; see `methodology/README.md` to run an audit. |
| `docs/interactive_outline.md` | Outline for an interactive web version of the findings. |

## The audit in brief

- **Sample:** 39 governments in four countries (US states and cities, Latin American cities, UK local authorities, Spanish cities and regions), November 2026.
- **Questions:** six questions written the way residents ask them, three spanning several departments and three single services. Spanish-speaking governments were asked in Spanish.
- **Answers:** three AI models answered every question for every government, once with the open web and once restricted to official sites: 1,404 answers in the main analysis, 1,677 graded in all.
- **Grading:** every answer was graded blind against a complete official answer key, step by step. A second, independent grader checked 165 answers (agreement 88%, kappa 0.80).

## Notes on privacy

- `data/governments_anonymized.csv` keeps country and level of government. With few governments in some groups (for example, one Chilean city), a row can still be matched to a place by someone who knows the sample. Treat it as shareable with collaborators, not as fully de-identified.
- The article in `report/` is the author's text and mentions some governments as case studies (for example Boston, New Jersey and Maryland). These mentions are not audit results. Its Appendix A, the audit findings, names no audited government.
- Everything outside `report/` passed an automated check for audited place names (`methodology/tools/leak_check.py`).
