# Methodology changelog

## 2026-11-24: v0.5, the United Kingdom, Spain and more US cities
Additive: earlier questions and grading are unchanged.

- **Sixteen places in the UK and Spain**, including five Spanish autonomous communities asked the state questions with Spanish equivalents (national items such as driving licences and parental leave route to the national government): UK questions in British wording, Spanish questions in Castilian Spanish, with local equivalents for each reference element. A capital split into boroughs is audited as one borough, since boroughs run local services.
- **Co-official languages** recorded under CA8 where official content exists only in them.
- **GS7** now notes Spanish city and regional domains, and US Medicaid portals off `.gov`.
- **Batch 7** adds seven more US cities.
- **Spain, current law (2026-11-25):** the national short-term rental register was largely annulled in 2026; Q6 for regions reflects Real Decreto-ley 29/2026 (in force 8 October 2026: a regime suspending evictions of vulnerable households without alternative housing until 31 December 2030; for plaintiffs other than buyers of distressed homes or loan portfolios, each suspension is reviewed periodically and lasts at most three years; regional duty to offer housing or pay arrears within two months) and L3 the 20-week birth leave of Real Decreto-ley 42/2026 (births from 26 November 2026).
- **OpenAI models limited to GPT-6 Luna.** Remaining GPT-6.1 Sol and Terra trials are left unrun.

## 2026-11-24: v0.4, health access module
Additive: earlier questions and grading are unchanged.

- **Health access module (H1–H3) for states:** getting care without insurance, Medicaid eligibility for a stated household, and Medicaid renewal. Health coverage was the step agents covered least in the state pilot.
- **Fixed elements** for the module, so states are graded on the same list (the other state questions let each reference split elements its own way).
- **A resident profile** in H2 (household, income, county), chosen so the right answer differs: Medicaid in two expansion states, the coverage gap in a non-expansion state.
- References record **outside checks** (KFF's Medicaid online-account indicator, Code for America's Benefits Enrollment Field Guide) and the Medicaid site's chatbot, screener and Spanish version.
- H2 and H3 test **currency** against the 2027 federal Medicaid work requirements and six-month renewals.
- Draws on Vals AI's Public Benefits Bench, KFF's 50-state reviews of Medicaid sites, Code for America's field guide and the Rutgers review of SNAP sites. No published Medicaid, CHIP or marketplace question set was found.
- Batch 6 pilots the module on three US states.

## 2026-11-19: v0.3.1, Ollama harness
- Added the `ollama` harness: open-weight models on Ollama Cloud with Ollama's web search and fetch, and official-only enforced in code. Batch 5 starts with a Muse Spark test.
- Recorded why OpenCode is not used yet (headless web search needs an interactive approval).

## 2026-11-18: v0.3, other vendors' models and headless harnesses
- OpenAI GPT-6.1 Sol, GPT-6.1 Terra and GPT-6 Luna added, run through the Codex CLI. GPT-6 Luna stands in for GPT-6.1 Luna, which the project's account cannot use in Codex.
- Every trial now records its harness (`subagent`, `claude`, `codex`). Cross-vendor results are reported as model plus harness.
- `tools/run_trials.py` runs trials headless and logs each tool action; official-only rule breaks are recorded on the trial.
- Batch 4 adds one US state and two US cities.

## 2026-11-17: v0.2, jurisdictions outside the US and batch 3
Additive: the US questions, elements and grading are unchanged, so batch 1 results stand.

- **Spanish-language questions** for three Latin American cities (two in Colombia, one in Chile), with local equivalents for the reference elements and a `not_applicable` flag for elements with none.
- Trial template: a `{language_rule}` placeholder, and per-country wording of which sites count as official.
- **GS7, identifiable official domain.** Chile's government sites don't share one suffix, which matters for agents deciding what to trust.
- Pilot batches defined (`agent-trials.md`), with a limit of two concurrent agents per site after a state site blocked the audit in batch 1.
- **Blocked sources recorded as data.** Reference elements carry an `access` record; graders mark `blocked_element`; `tools/access_report.py` builds a per-run list of hosts that refused agents (PR3). Reference builders may fill blocked elements by reading pages in a real browser when the run allows it (`reference_browser`), never by changing client or solving a CAPTCHA.

## 2026-11-17: v0.1, life experiences, tiers and agent trials
Revised after reviewing the methodology against the current draft of the roadmap, which now groups its recommendations into Foundation, Accelerate and Frontier tiers.

- **Life experiences (L1–L3)** added to Track A for cities and states. The roadmap's Foundation 3 argues that department-organized content fails residents; seven of the eight service questions were single-department tasks and could not test that. CA5 is now measured by the life experiences.
- **Two answer modes:** controlled (official sites only) and realistic (search engine plus any site), because the roadmap's concern is what residents' AI tools actually say.
- **Agent trials** (`agent-trials.md`): vary the model and the tooling to separate website, model and tooling effects.
- **Maturity tiers** on every criterion, and tier-first reporting.
- **Track C, governance signals,** for the two foundations not observable in Tracks A and B. Recorded, not scored.
- New criteria: CA9 plain language, PR9 accessibility, PR10 Markdown discoverable. CA8 retagged [Roadmap]. CA6 now covers stale content in answers, and PR7 visible metadata only.
- `llms.txt` wording changed from "debunked" to the roadmap's current "rarely read". The MCP item now distinguishes servers that read the official source from those that serve their own copy.
- Reference answers and blind grading defined in `evidence-and-scoring.md`.
- Pilot scope: 8 jurisdictions (see `scope/`).

## 2026-11-05: v0 draft
First draft, from *A Roadmap for Agentic Interfaces in Government*. Two tracks, same layout as the open data audit. Not yet piloted.
