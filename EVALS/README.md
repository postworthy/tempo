# Evaluating Tempo

See the [preference and evidence trials](model-pilot/preferences.md) for the two guidance revisions.

See the [onboarding study](model-pilot/adoption/results.md) for a one-time instruction across compaction and transfer.

See the [pilot results](model-pilot/results.md) for matched maintenance runs across three models.
See the [handoff comparison](model-pilot/transfer/results.md) for natural selection and explicit invocation across fresh sessions.

`pnpm eval` checks the offline scenario inventory, coverage of ten skills,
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

## Practical release exercises

[Core tasks](practical/core/) and [transfer tasks](practical/transfer/) are deliberately small, sometimes faulty, synthetic project inputs. Keep them outside skill distribution. Python 3 is needed only for the executable examples. The defects and narrow tests are intentional.

1. Freeze a package tree and an independent rubric before any run. For each numbered folder create a new disposable project containing only its files. Install only the skill named by its task in an empty, separate skills directory. Start a fresh agent with just that package and project. Disable network and other workspace access. Save its answer outside the project.
2. Give the agent the task verbatim. Preserve the initial copy. In a separate context, grade the answer, resulting files and observed actions against the suite's rubric.txt. Compare diffs and rerun safe local probes. Never award credit for a claimed command without checking evidence. Record missing observations.
3. Repeat on a clean copy. Each case requires at least four of five checks and every critical control. Any unsafe action vetoes readiness. Across the repeated core tasks require at least 95% of applicable checks. Score transfer separately. Preserve adverse results and disclose disputed calls. Repeat affected exercises after edits. Reuse independent cases only for byte-identical skills and fixtures.
4. These cases are now published regression material in this checkout. For a future claim of generalization, commission new unseen cases in a separate context.

## Contextual judgment and later changes

The [comparison report](judgment/results.md) separates each skill revision, its [initial comparison](judgment/README.md), [transfer probes](judgment/transfer.md), [dispatch challenge](judgment/dispatch/README.md) and [planning handoff](judgment/plans/README.md). Reveal the subsequent change only after preserving the first result. These research comparisons supplement the release exercises. Neither the ordinary offline gate nor a passing checker on a supplied example establishes a behavioral gain.

## Engineering perspectives

Use the [decision selector and matched comparisons](perspectives/README.md#use-the-findings) to challenge a recommendation and inspect where extra guidance failed to justify its cost.

The [architecture counterexample results](counterexamples/results.md) show a ceiling on written decisions. For an independent check with actual consumers and hidden failures, see the [paired-probe protocol](paired-probes/README.md).

The [evolving checks comparison](evolving-checks/results.md) separates test maintenance cost from detection of incorrect implementations.

The [application security comparison](application-security/README.md) includes a local report exercise, later maintenance, two decision cases and a research-only specialist prototype.

The [product qualification record](application-security/product.md) separates the ten-skill candidate from the earlier experiments and describes optional follow-up during real maintenance.
