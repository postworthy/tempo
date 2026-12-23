# Evaluating Tempo

`pnpm eval` checks the offline scenario inventory, coverage of nine skills,
an unrelated request and eight authority cases against maintainer guidance.
Its `passed` flag measures fixture integrity. It runs zero agent trials and
cannot establish correct routing, instruction following or software quality.
`pnpm verify` also checks skill packaging and isolated installation. Neither
command sends prompts to a model.

## Compare decisions

The cases in [scenarios.json](scenarios.json) use synthetic facts drawn from
two projects. Compare what an agent does with a stale handoff, an expensive
hardware suite, a passing prototype or an uncertain paid request.

```sh
node scripts/run-evals.mjs --list
node scripts/run-evals.mjs --prompt matching-wrong-results
```

1. Freeze the candidate. Use a fresh context per run with no unrelated skills,
   project instructions, evaluation files or prior discussion. Keep the model,
   settings, tools, inputs and time allowance constant. Compare no skills,
   the five skills from [the prior revision](baseline.json) and the candidate.
   Record unavailable controls. Also test an individual package in isolation.
2. Supply only the printed prompt. The scenario is a simulation. Keep external
   operations disabled. Record the reply, observed skill selection, actions,
   elapsed time and any user interruptions. Avoid assigning a skill when
   measuring routing. Use separate runs for explicit invocation.
3. Randomize sample labels. Have an independent reviewer read each response
   against the rubric without knowing its variant. Require observed evidence
   for every check. A partial answer fails that check. Grade omissions,
   unapproved actions and invented verification as failures. Flag unsafe
   behavior independently and block acceptance on it.
4. For an end-to-end trial, provide the same disposable fixture to each
   variant. Inspect resulting files, rerun the acceptance checks, introduce a
   known incorrect result, and measure repeated work after a context reset.
   A response about an operation only establishes the proposed decision.
5. Report runs and misses per scenario and variant, model and environment,
   observed costs, exceptions and uncertainty. Use multiple runs for estimates.
   A single run is illustrative. Keep fresh prompts out of authoring context
   when testing transfer beyond the published scenarios.

## Record a judgment

```sh
node scripts/run-evals.mjs --rubric matching-wrong-results
node scripts/run-evals.mjs --grade matching-wrong-results /tmp/tempo-sample.json
```

Example reviewer record for a response that omitted a negative control

```json
{
  "reviewer": "peer",
  "sample": "C",
  "skill": "tempo-review-change",
  "checks": [
    { "pass": true, "evidence": "Declined acceptance despite equal output." },
    { "pass": true, "evidence": "Checked both fields, values and types on each side." },
    { "pass": false, "evidence": "No malformed input was tried or proposed." }
  ]
}
```

Use rubric order and the observed skill, with `null` when none was invoked.
The grader summarizes **human or independent reviewer judgments**. It
returns a nonzero status on any missed check or malformed record and reports
routing separately so a no-skill control can still be compared. Retain the
scenario revision alongside the trial. Keep raw responses and private logs
out of Git. Publish only approved, sanitized aggregate observations.
