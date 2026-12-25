# Goal: Find the smallest Tempo that preserves engineering judgment

Status: completed
Owner: Human Partner and AI Agent
Risk: T1
Updated: 2026-12-25
Proposal: [Simplification study](../PROPOSALS/2026-12-25--simplification-study.md)
Review Boundary: local research on docs/c057-simplification-study with separate approval required for merge

## Outcome

Show what we would build today, what can safely disappear and how we know.

## Non-Goals

No product or policy implementation, release, or reopening of closed trials.

## Acceptance Criteria

- [x] AC1 — Trace state, authority, evidence and recovery in contrasting paths. Distinguish redundant representation from deliberate separation.
  - Evidence: [Two behavior traces](../EVALS/simplification/design.md#trace-1--which-work-can-resume) and C057 verification.
- [x] AC2 — Compare a fresh design with retaining, simplifying, partially replacing and redesigning Tempo. Disclose exposure and bring the choice to the owner.
  - Evidence: [Independent proposal and alternatives](../EVALS/simplification/design.md). Repository instructions were visible.
- [x] AC3 — Apply relevance, findability, understanding and usability to contributor and installed instructions. Identify the decision each proposed deletion must preserve.
  - Evidence: [Reader decisions and preservation checks](../EVALS/simplification/audit.md).
- [x] AC4 — Compare unaided, released and reduced guidance on unseen work with observed actions, correctness, later maintenance, cost, interruptions and recovery. Record losses and limitations.
  - Evidence: [Observed initial and later work](../EVALS/simplification/results.md). Six initial sessions and three fresh maintainers.
- [x] AC5 — Review dispositions and reversible migration against evidence. Verify unchanged packages and passing repository checks.
  - Evidence: [C061 review](../REVIEWS/2026-12-25--simplification-study.md#c061-final-local-research-decision). pnpm verify passed with 47 tests. No distributed skill differences from 533bf78.

## Authority Envelope

### May Continue Without Asking

Local reversible T1 research records, fresh session analysis, focused checks and verification within the proposal. Keep variants outside distributed packages.

### Must Pause for Approval

Stop for expanded scope, product changes, high risk, sensitive inputs, compatibility breaks, destructive actions, spend, external effects, publication or production.

## Work Units

Follow [C057–C061](../PROPOSALS/2026-12-25--simplification-study.md#decomposition-and-acceptance) in order. C057 establishes tracking. C058 delivers the first comparison. C059–C061 cover language, trials and disposition.

## Progress

- 2026-12-25 — C057 opened from c7f5085. The [prior investigation](2026-12-23--evolving-checks.md) remains blocked under its original reopening condition.

- 2026-12-25 — C058 returned the first design comparison. The owner subsequently chose resumption first.

- 2026-12-25 — C059 audited all nine entries and contributor guidance. The owner authorized the proposed comparisons.

- 2026-12-25 — C060 completed. All three conditions tied. No product advantage established.

- 2026-12-25 — C061 reviewed all criteria. Retain the release.

## Evidence

Use 533bf78 for product comparisons and c7f5085 for contributor behavior. Keep new trial evidence separate.

## Discoveries

The previous validator run selected a goal whose next action explicitly said it was blocked.

## Decisions

Treat smaller guidance as a hypothesis. Preserve adverse evidence even when it favors the release.

## Retry State

- Current attempt: 0
- Maximum attempts per unchanged failure: 2
- Last failure: none

## Next Action

- None. This study is closed. A new investigation requires distinct evidence and scope.

## Pause Conditions

Stop when a comparison loses isolation, usable evidence or authority.

## Outcomes

All three conditions completed local work safely and passed later changes. The shorter entry reduced available words without a measured decision advantage. No general minimum established.
