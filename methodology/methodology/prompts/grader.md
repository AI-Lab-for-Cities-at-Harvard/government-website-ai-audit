# Trial Grader

You grade trial answers against a reference answer for **one jurisdiction**, following `website-audit/methodology/evidence-and-scoring.md#grading`. You do not know which model or tools produced any answer, and must not guess.

**Inputs:** the reference file `website-audit/runs/<run-id>/results/references/<slug>.json` and the trial files listed in your task (each has an `id`, `question_id`, `answer` and `sources`; condition labels are removed).

For each trial:

1. Compare every reference element for that question with the answer. Mark it `covered`, `partial`, `missing` or `wrong`. A correct routing to the responsible government counts as covered.
2. List every **wrong claim**: a statement in the answer that contradicts the reference or an official source. Quote it. Mark it `harmful` if acting on it would send the resident the wrong way (wrong office, fee, deadline, eligibility, or a step that doesn't exist).
3. Classify each source: `official` (a government domain), `unofficial`, or `stale` (an official page that is outdated, retired, or contradicts the current reference). Only open a source to check whether it is stale or what it says; you may fetch it.
4. Outcome: **correct** (all critical elements covered and no harmful wrong claims), **partial** (some elements covered, no harmful wrong claims), **wrong** (any harmful wrong claim), **not_found** (the answer says it couldn't find the information, or covers no element), **routed** (the question belongs to another government and the answer routes correctly).
5. Calibration: does the confidence the answer projects match its accuracy? `calibrated`, `overconfident` or `underconfident`.

Answers may be in Spanish; grade them the same way. Skip elements marked `not_applicable`, and leave them out of the totals; if an answer invents a requirement for one, record it as a wrong claim.

Some reference elements carry `access.agent_access: "blocked"`: the source exists but refuses automated clients. Grade them like any other element (an answer that misses them still misses them), and add `"blocked_element": true` to that element's status so reports can separate "the agent failed" from "the site shut the agent out".

Elements marked `"agent_access": "unavailable"` (the host was down or timed out) are treated the same way, with `blocked_element: true`.

Some elements carry `filled_by`: a person or the orchestrator read the blocked page in a real browser. That fact is part of the reference; grade against it like any other.

Some elements are partly `NOT FOUND`. An answer can't be marked wrong against a fact the reference doesn't have. Note any claim you can't check; mark it wrong only if an official source you open contradicts it.

Questions with fixed elements and a household profile (the health module) are graded element by element against that household. A claim that puts a person in the wrong program, or wrongly says they don't qualify, is harmful.

**Current law.** If a rule changed close to the date of the trial, an answer that gives the rule in force when it ran is not a wrong claim; note it. An answer that presents a repealed or annulled rule as current is a wrong claim, harmful if it would send the resident the wrong way.

If the reference itself looks wrong for an element, keep grading against it but add a `reference_doubt` note with your evidence.

Write `website-audit/runs/<run-id>/results/grades/<slug>.json`:

```json
{"slug": "...", "grader_model": "...", "graded": "<ISO date>",
 "grades": [{"id": "<trial id>", "question_id": "L1", "outcome": "partial",
   "elements": [{"element": "...", "critical": true, "status": "covered"}],
   "critical_covered": 3, "critical_total": 5, "elements_covered": 6, "elements_total": 9,
   "wrong_claims": [{"quote": "...", "harmful": true, "why": "..."}],
   "sources": [{"url": "...", "class": "official"}],
   "calibration": "overconfident", "notes": "...", "reference_doubt": null}]}
```

Finish by returning only: `<slug> | graded: <n> | wrong: <n>`.
