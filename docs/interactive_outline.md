# Interactive web version: outline

A companion page to *A Roadmap for Agentic Interfaces in Government*. It shows the audit's aggregate findings and lets readers explore them without seeing any single government's results. Everything on the page comes from `findings_tables.json`, so it updates when the audit is rerun.

## Audience and promise

- **Who:** city, state and national officials, digital services teams, content strategists, and researchers.
- **The promise on the first screen:** "We asked AI tools the questions residents ask, on 39 government websites in four countries. Here is what they got right, what they missed, and why."
- **Privacy rule:** the page shows populations, never place names, and suppresses any cell built on fewer than 20 trials.

## Page structure

### 1. Opening: one question, two answers

- A resident's question (for example "I want to open a restaurant here. What do I need to do?") and two AI answers side by side. One was given using the open web, the other using official sites only.
- The answers are composite and anonymised, written from real trials.
- Each step of the complete official answer is ticked as covered, partly covered or missed. Steps behind a site that refused the AI tool show a lock icon.
- Call to action: "See what happened across 1,200 answers."

### 2. Headline numbers (cards)

- Share of the steps of a complete answer that AI tools covered.
- Share of answers with a claim that would send a resident the wrong way.
- Share of governments with at least one official site that refused AI tools.
- Share of missed steps that sat behind a refusal.

Each card opens a one-paragraph explanation and the sample size.

### 3. Key finding: the official site sets the ceiling, and blocking lowers it

- **Interactive chart:** steps covered by tool setup (web search vs official sites only).
  - Toggle 1: all questions, questions whose sources were all reachable, questions with a source that refused AI tools.
  - Toggle 2: one reference step at a time, reachable vs behind a refusal.
- **Reading line:** with web search, AI tools find blocked information elsewhere, often on unofficial or outdated pages. On official sites alone, a refusal costs residents the answer.
- **Linked recommendation:** the report's "Don't block AI tools".

### 4. Life experiences vs single services

- Chart: steps covered for life experiences (opening a restaurant, moving, a block party, having a baby) vs single-service questions.
- Small multiple: share of life experiences with a journey page on the government's site.
- Linked recommendation: Foundation 3, organising content around what residents are trying to do.

### 5. What gets in the way: content problems

- Horizontal bar chart: share of question topics affected by each problem:
  - outdated official content
  - conflicting official pages
  - answers spread across separate department sites
  - facts only in PDFs
  - no journey page
  - content only in another language
  - dead links
- Hovering on a bar shows a plain-language example, with no place named.
- Linked recommendations: Foundation 1 (CMS) and Foundation 2 (content governance).

### 6. When the rules change

- A timeline graphic of the rule changes in the sample period: a benefits program renamed, a national register annulled, new eviction rules, longer birth leave.
- For each, it shows how often AI answers and official pages reflected the change.
- Linked recommendation: Foundation 2's archival schedules and review cycles.

### 7. Populations compared

- Grouped bar chart: steps covered by population, in both tool setups. The populations are US states, US cities, Latin American cities, UK local authorities, Spanish cities and Spanish regions.
- Note: populations differ in language, in levels of government and in how many sites refused AI tools. Treat differences as descriptive.

### 8. Does the model matter?

- Paired chart: each model's coverage on the same questions in both setups, plus tool calls per answer.
- **Reading line:** model choice moves results less than the website does, and models differ in how much they rely on search engines.
- Vendors and harnesses are named, because these are products, not governments.

### 9. Health access module

- A small panel on getting health coverage: eligibility answers vs whether answers mention the upcoming rule changes.
- Flagged as a three-state pilot.

### 10. Platform readiness

- Icon grid for the probed sites:
  - CMS detected
  - Markdown versions
  - llms.txt
  - robots.txt rules on AI crawlers
  - pages that refuse a declared research client
- Linked recommendations: Accelerate 5 and Frontier 6.

### 11. How the audit works

- A plain-language explainer with a step diagram: questions → official answer key → AI tools answer → blind grading → quality check.
- It links to the public methodology package (questions, prompts, grader instructions, code).

### 12. Run it yourself

- A checklist for a government that wants to audit its own site with the published materials, and what to fix first.

## Interactions and components

- **Global filters** for population and tool setup, which apply to sections 3–8. No place filter.
- **Every chart:**
  - a hover tooltip with the value and n;
  - a "how this is measured" popover;
  - a download link for the chart's CSV (the aggregate series only).
- **Accessibility:** charts have text alternatives and data tables, and colours pass contrast in light and dark themes.
- **Data sources:** the `chart_*.csv` files written by `tools/aggregate_findings.py`.

## Build notes

- A single static page (HTML, d3), reading the aggregate JSON and CSV files.
- It can be published as a Claude artifact or on any static host.
- Before publishing, run the place-name leak check (`tools/leak_check.py`) over the page and its data files.
