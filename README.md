# Government website AI audit

Materials for *A Roadmap for Agentic Interfaces in Government* (AI Lab for Cities at Harvard): the full report, an audit of how AI tools answer residents' questions on government websites, and the methodology and code to repeat it. Results are aggregate; no audited government is named in the audit materials.

## Contents

| Folder | What it is |
|---|---|
| `report/` | **The full report**, *A Roadmap for Agentic Interfaces in Government*, converted word for word from the Word document. Appendix A contains the audit findings. Images are in `report/media/`. |
| `findings/` | The audit findings section on its own, with its figures in `findings/media/`. |
| `figures/` | The figures at full resolution, drawn from `data/`. |
| `data/` | Aggregate results: `findings_tables.json` (every number in the findings, with sample sizes), chart-ready `chart_*.csv` series, and `governments_anonymized.csv`, one row per audited government with names removed (see `governments_anonymized.columns.md`). |
| `methodology/` | The methodology, question sets, instructions for the AI models that build answer keys, answer questions and grade answers, and the code. Place configuration is replaced by templates; see `methodology/README.md` to run an audit. |

## The audit in brief

- **Sample:** 39 governments in four countries (US states and cities, Latin American cities, UK local authorities, Spanish cities and regions), November 2026.
- **Questions:** six questions written the way residents ask them, three spanning several departments and three single services. Spanish-speaking governments were asked in Spanish.
- **Answers:** three AI models answered every question for every government, once with the open web and once restricted to official sites: 1,404 answers in the main analysis, 1,677 graded in all.
- **Grading:** every answer was graded blind against a complete official answer key, step by step. A second, independent grader checked 165 answers (agreement 88%, kappa 0.80).
