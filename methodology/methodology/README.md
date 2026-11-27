# Website Audit: Methodology

**Status: v0.5 draft, piloting.** Criteria tagged **[Roadmap]** come from *A Roadmap for Agentic Interfaces in Government*. Those tagged **[Proposed]** are additions to review.

Start here. This page says what the audit measures and which documents control each part of it.

## What is measured

| | Track A: Content readiness | Track B: Platform readiness | Track C: Governance signals |
|---|---|---|---|
| **Question** | Can an AI agent use this website to answer a constituent's question correctly? | What is the site built on, and can agents reach and parse it reliably? | Is there visible evidence of the people and policies behind the content? |
| **Looks at** | Service questions and cross-department **life experiences**, answered in controlled and realistic modes | CMS, bot access, rendering, search, Markdown, machine-readable formats | Content policies, style guides, page ownership, digital services teams |
| **Scored?** | Yes | Yes, except the CMS profile | No: recorded until a questionnaire can confirm it |
| **Criteria** | [content-readiness.md](content-readiness.md) | [platform-readiness.md](platform-readiness.md) | [governance-signals.md](governance-signals.md) |

**Where the line falls:** if the fix is to write, restructure or retire content, it belongs to Track A. If the fix is to change the platform, its configuration or its access rules, it belongs to Track B. If the fix is a policy, a role or a team, it belongs to Track C.

**Blocked sites are data, not missing data.** When an official site refuses an agent (a 403, a CAPTCHA, a page that only renders with JavaScript), the audit records it as a result: which host, what kind of refusal, which answer steps sat behind it, and how many trials hit it. A blocked source is never dropped from the reference or quietly filled from elsewhere. It is what a resident's AI tool actually meets, and it explains failures that would otherwise be blamed on the model. Blocks are reported under PR3 and split out in Track A results (see [evidence-and-scoring.md](evidence-and-scoring.md#blocked-sources)).

**CMS identity is a finding, not a score.** Having a CMS does not make content good. Keeping them separate lets the audit test the roadmap's claim that the CMS is the foundation: do sites on a modern CMS actually have more agent-ready content?

[**Agent trials**](agent-trials.md) run the Track A questions under different models and tools, to tell apart failures caused by the website, the model and the tooling.

Rules for all tracks are in [evidence-and-scoring.md](evidence-and-scoring.md).

## Maturity tiers

Every criterion carries the roadmap's tier, and results are reported foundation first.

| Tier | Roadmap meaning | Criteria |
|---|---|---|
| **+ Foundation** | Needed by every government, with or without AI | CA1–CA9, PR1–PR4, PR7–PR9, GS1–GS6 |
| **++ Accelerate** | Builds on the foundation and puts AI to work | PR5 (Markdown available), PR6 (search) |
| **+++ Frontier** | Emerging practices to track | PR10 (Markdown discoverable); `llms.txt` and MCP servers, recorded only |

Accelerate 4 (AI tools that support content authors) is internal and can't be seen from outside. It is not audited; the Track C questionnaire asks about it.

## Scope limits

The roadmap identifies three kinds of government interface. This audit covers only the first:

| Interface | Covered by |
|---|---|
| Content systems: websites, documents, FAQs | **This audit** |
| Data portals | [Open data audit](https://example.org/open-data-audit/README.md) |
| Transactional systems: permitting, benefits enrollment | Not covered. The audit checks whether the information about a service is usable, not whether an agent can complete the transaction. |

## The audit as evidence for the roadmap

Several claims in the roadmap still need sources. The pilot is designed to produce them:

| Roadmap claim | Measured by |
|---|---|
| AI tools give residents unreliable answers when content is scattered or outdated | CA1, CA6, CA7 in realistic mode |
| AI tools find outdated pages people wouldn't | CA6: stale sources cited in realistic mode |
| AI tools misread PDFs and layouts | CA3 and CA4: accuracy by source format |
| Content organized by department fails residents | Life experiences (CA5) vs. service questions |
| Markdown substantially reduces tokens | PR5 token counts; `raw-http` trials |
| A CMS is the foundation for the rest | PR1 compared with Track A results |
| Agents can reach government content at all | PR3: hosts that refused agents, and the share of reference elements behind a block |

## Files

| To change... | Edit... |
|---|---|
| Content criteria, life experiences or test questions | `content-readiness.md` |
| CMS and platform checks | `platform-readiness.md` |
| Governance signals | `governance-signals.md` |
| Models, tooling and the trial matrix | `agent-trials.md` |
| Evidence rules, reference answers, grading | `evidence-and-scoring.md` |
| Agent instructions | `prompts/` |
| Which jurisdictions are covered | [`scope/`](scope/README.md) |

Follow the same change process as the [open data audit](https://example.org/open-data-audit/methodology/README.md#changing-the-methodology), and log changes in [CHANGELOG.md](CHANGELOG.md).

## Open decisions

1. **Are the questions right?** They drive Track A, so they are the most important thing to review. The life experiences especially need review by people who run these services.
2. **How should Track A be scored?** *Recommendation:* report outcome counts (correct, partial, wrong, not found, routed) and element coverage per tier, rather than a single score. Choose after the pilot.
3. **Which jurisdictions?** The pilot covers 44 in seven batches, including three Latin American cities, five UK places, six Spanish cities and five Spanish autonomous communities (see [`scope/`](scope/README.md)). The full audit could reuse the open data list so results can be compared.
4. **Governance can't be seen from outside.** Track C records public signals. A follow-up questionnaire would confirm them.
5. **Other vendors' models.** Adding them tests the resident experience more faithfully, but mixes model and tooling effects. See [agent-trials.md](agent-trials.md).

## Still to build

Result schema, after the pilot shows what can be measured. Pilot results use the format defined in the prompts.
