# Agent Trials: Does the Model or the Tooling Matter?

**Question:** When an AI tool fails to answer a resident's question, is it the website, the model, or the tools the model uses to reach the site?

Track A asks the same questions of every jurisdiction. Agent trials ask each question several times, changing one factor at a time. This separates four effects:

| Effect | How it shows |
|---|---|
| **Website** | Every condition fails on the same jurisdiction and question. |
| **Model** | Stronger models succeed where weaker ones fail, with the same tools. |
| **Tooling** | The same model succeeds or fails depending on how it reaches the web: search engine or not, raw HTML or converted text, Markdown or not. |
| **Access** | The site refuses the agent's client, whatever the model. Every condition reports the same blocked hosts, and the missed elements are the ones whose source is behind a block. Recorded as data, not discarded as noise (see [evidence-and-scoring.md](evidence-and-scoring.md#blocked-sources)). |

## Conditions

A **condition** is a model paired with a tooling setup. A **trial** is one condition answering one question for one jurisdiction.

### Models

| Code | Model | Role in the comparison |
|---|---|---|
| `haiku` | Claude Haiku 5.5 | Small, fast: the class of model often embedded in search and assistant features |
| `sonnet` | Claude Sonnet 5.5 | Mid-size default |
| `opus` | Claude Opus 5.5 | Large |
| `fable` | Claude Fable 5.2 | Most capable; ceiling check. **Left out of the pilot so far** at the project lead's request (2026-11-17). |

| `gpt-6.1-sol` | OpenAI GPT-6.1 Sol | Run through the Codex CLI (batch 4) |
| `gpt-6.1-terra` | OpenAI GPT-6.1 Terra | Run through the Codex CLI (batch 4) |
| `gpt-6-luna` | OpenAI GPT-6 Luna | Run through the Codex CLI (batch 4). Stands in for GPT-6.1 Luna, which Codex does not offer on the project's ChatGPT account (2026-11-18; still the case 2026-11-19). |
| `muse-spark-open` | Muse Spark (open weights) | Run through Ollama Cloud (batch 5 test). Other open-weight models on Ollama Cloud (DeepSeek, Kimi, GLM, Qwen-class, gpt-oss and others) can run the same way. |

### Harnesses

Models from different vendors come with their own tools, so a cross-vendor comparison is a comparison of **model plus harness**. The audit records the harness on every trial and reports vendor results side by side, not as a pure model effect.

| Harness | Used for | Web tools | Notes |
|---|---|---|---|
| `subagent` | Claude, batches 1 and 3 | WebSearch, WebFetch (Claude Code) | Run inside the orchestrating session. Web searches share one session budget. |
| `claude` | Claude, batch 4 | WebSearch, WebFetch only (`claude -p --tools`) | Same tools as `subagent`, run headless by `tools/run_trials.py`. |
| `codex` | OpenAI models | One web tool that can search or open a page (`codex --search exec`), read-only sandbox | Pages are fetched by OpenAI's service, not from the audit's own address, so blocks can differ from the Claude runs. |
| `ollama` | Open-weight models on Ollama Cloud | Ollama's `web_search` and `web_fetch` APIs, offered as tools by a loop in `tools/run_trials.py` | Pages are fetched by Ollama's service. Page text is cut at 20,000 characters and a trial stops after 40 model turns. OpenCode was tried first; its web search waits for an interactive approval and cannot run headless (2026-11-19). |

**Official-only mode cannot be enforced in the `subagent`, `claude` or `codex` harnesses;** it is an instruction. `tools/run_trials.py` logs every tool action and records rule breaks on the trial: any web search, any page opened outside the country's official domains, any shell command. Trials with rule breaks are kept and flagged. The `ollama` harness enforces it: official-only trials get no search tool, and the loop refuses fetches outside official domains. Refused attempts are logged as rule breaks of their own kind ("non-official fetches refused"), since the agent tried but read nothing.

### Tooling

| Code | Tools | Stands in for |
|---|---|---|
| `open-web` | Web search plus page fetch, any site | A resident's AI assistant with browsing. Realistic mode in Track A. |
| `official-only` | Page fetch restricted to official government domains, starting from the home page; the site's own search is allowed; no search engine | An agent that relies on the site alone. Controlled mode in Track A. |
| `raw-http` *(later)* | Plain HTTP fetch of raw HTML, no conversion to text | Agents that read HTML directly. Tests the roadmap's Markdown claim: compare tokens used and accuracy with the converted fetch. |
| `markdown` *(later)* | As `official-only`, but requesting Markdown wherever PR5 found it | Only meaningful where a site serves Markdown. |

**Known confound:** the page-fetch tool in the pilot converts HTML to text and may summarize long pages with a small model before the agent reads them. That is itself a tooling choice. Record it in each run, and use `raw-http` to measure its effect.

## What each trial records

| Field | Meaning |
|---|---|
| `answer` | The answer as given to the resident |
| `sources` | Every URL cited, with whether it is official |
| `tool_calls`, `tokens`, `duration_s` | Effort, from the agent's usage report |
| `self_confidence` | The agent's stated confidence (high, medium, low) |
| `blocked` | Any URL the agent couldn't retrieve, and the status code |

A separate grader scores each trial against the reference answer (see [evidence-and-scoring.md](evidence-and-scoring.md#grading)): outcome, share of reference elements covered, wrong claims, stale or unofficial sources, routing errors.

## Design rules

- **One question per trial,** run in a fresh agent, so earlier questions don't help later ones and effort can be attributed to the question.
- **The grader does not see the condition.** Trials are shuffled and labelled by ID only.
- **Same prompt for every condition.** Only the model and tool instructions change.
- **Repeat to measure noise.** In the pilot, run one condition twice on a few questions to see how much results vary between identical runs. A model difference smaller than that is not a difference.
- **Count cost.** Report tokens and tool calls per correct answer, not only accuracy.

## Pilot matrix

The pilot runs in batches of question slots (jurisdiction × question, 6 questions each):

| Batch | Jurisdictions | Status |
|---|---|---|
| 1 | Two US cities and one US state | Tests the prompts, grading and cost |
| 2 | Two US cities and three US states | Platform checks (Track B) only |
| 3 | Two more US cities, a small US city, four US states, and three Latin American cities asked in Spanish | Sonnet baseline done 2026-11-17; model sweep partly run |
| 4 | One US state and two US cities; and OpenAI models (Codex) on every place in batches 1, 3 and 4 | Started 2026-11-18; Codex paused at its spend cap, resumed 2026-11-19 |
| 5 | Open-weight models via Ollama: a test on four places | Started 2026-11-19 |
| 6 | Health access module (H1–H3) on three US states: Sonnet baseline in both modes, `claude` harness | Started 2026-11-24 |
| 7 | Seven more US cities of different sizes, five UK local authorities, six Spanish cities and five Spanish autonomous communities. Sonnet (`claude`) and GPT-6 Luna (`codex`) in both modes. OpenAI coverage is limited to GPT-6 Luna from here on | Started 2026-11-24 |

Batch 3 adds a small city, states without paid family leave or with programs still starting, and three Latin American cities asked in Spanish (see [content-readiness.md](content-readiness.md#jurisdictions-outside-the-us)). Running every condition on every slot gets expensive fast, so each batch is staged:

1. **Baseline:** `sonnet` in both tooling modes, every slot. This establishes the Track A results.
2. **Model sweep:** `haiku` and `opus` (and later `fable`) in `open-web` mode on the life-experience questions. This is where model differences should show most.
3. **Noise check:** repeat a sample of baseline trials (one per jurisdiction).

**Load on sites.** Batch 1 ran up to 20 agents at once from one address, and one state's main site began refusing every request. Later batches keep to at most two concurrent agents per site, and spread a batch over several sites at once.

**Spanish-language trials** use the same template with one added rule: reply in the resident's language. In `official-only` mode, the hint about which sites count as official is written for each country (see [prompts/trial_agent.md](prompts/trial_agent.md)).

`raw-http` and `markdown` come after the pilot.
