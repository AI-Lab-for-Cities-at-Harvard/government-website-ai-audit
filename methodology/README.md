# Website audit: methodology package

This package lets a government, or anyone studying government websites, repeat the audit described in
*A Roadmap for Agentic Interfaces in Government*: ask AI tools the questions residents ask, grade the answers
against a complete official answer, and record where websites help or get in the way.

It contains the methodology, the question sets (US cities and states, Latin America, UK, Spain, and a health
module), the instructions given to the AI models that build answer keys, answer questions and grade answers,
and the code that runs and scores the trials. It contains no results for any government.

## Start here

1. Read `methodology/README.md` (what is measured) and `methodology/content-readiness.md` (the questions).
2. List the jurisdictions you will audit in `scope/jurisdictions.yaml` (see the example file) and fill in
   `config/places.yaml` (see the example).
3. Build an answer key per jurisdiction with `methodology/prompts/reference_builder.md`.
4. Run trials with `tools/run_trials.py` (plan, then go). Prompts follow `methodology/prompts/trial_agent.md`.
5. Grade blind with `methodology/prompts/grader.md`.
6. Check quality: `tools/qa_check.py` (integrity), then re-grade a sample and run `tools/qa_agreement.py`.
7. Summarise: `tools/build_dashboard_data.py`, then `tools/aggregate_findings.py`.
8. Before publishing anything, run `tools/leak_check.py` on it.

Requirements: Python 3.11+, `pyyaml`, `httpx`, `lxml`; the CLIs for whichever AI tools you test
(Claude Code, Codex) or an Ollama Cloud key.

## Principles

- Official sources only in answer keys; blocked sources are recorded as data, never worked around.
- The grader never sees which model or tool produced an answer.
- Respect robots.txt and keep request rates low; never solve a CAPTCHA or change client to get past a block.

## Security

Trial agents read untrusted web pages, and a page can try to instruct them (prompt injection). The runner gives each
agent CLI a minimal environment and an empty working directory, and Codex runs in a read-only sandbox, but a
read-only sandbox can still read files. Run trials as a separate operating-system user, or in a container, with no
API keys, `.env` files or other secrets on disk. Review logged tool actions (`rule_breaks`) after each run.
