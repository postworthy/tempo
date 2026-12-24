# Counterexample comparison review

## Branch

Local T1 work on feat/c036-engineering-perspectives following 4818ea9 and the [preceding review](2026-12-23--engineering-perspectives.md). The [proposal](../PROPOSALS/2026-12-23--engineering-perspectives.md) limits adoption to demonstrated improvements. No merge, upstream or publication approval.

## Commits in Scope

- ab87ec7 — freeze architecture comparison
- 9565e39 — matched comparisons and independent edit tasks
- 83df10f — independent audit and sequencing
- 04bca8a — runnable review feasibility and paired checks

C043 records the disposition. All commits on the feature branch use conventional subjects and roadmap and proposal trailers. No direct commit to main. Refresh the review before any separately approved no-fast-forward merge.

## Acceptance Checklist

- AC1 unmet. [Architecture](../EVALS/counterexamples/results.md) tied. Both release reviewers independently identified every [seeded blocker](../EVALS/paired-probes/README.md#feasibility-result). No evidence for a comparative benefit.
- AC2 unmet. All eight subsequent changes passed but two families tied. Independent inspection confirmed the site counts and explained the apparent difference in relay churn.
- AC3 enforced. Withhold both variants. No new privilege, external runtime or product dependency.

## Verification Evidence

Ran the stage checks, public tests, preview, negative controls, skill tree comparison and pnpm verify. The deliberately broken starter failed 14 independent assertions while passing four unit tests. Six Tempo suites and 46 tests passed. Inventory validation runs zero agents. The verification build isolated all nine packages. The unchanged skill tree is 9389946ef7bb12abe03f18dd50d58c04b3148b49. No user installations, field runs or human productivity measurements.

## Rollback Plan

Leave main at the existing release. Revert the scoped commits in reverse order on a feature branch and verify again to remove this research. No migration.

## Approvals

2026-12-23 21:46 CST. Coordinator retains release after independent grading and policy audit. No release recommendation.

## Follow-Ups

Test dependency predictions on a historical change where the release demonstrably misses an obligation. Do not tune on the published cases.
