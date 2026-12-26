# Goal: Improve engineering decisions through targeted challenge

Status: completed
Owner: Human Partner and AI Agent
Risk: T1
Updated: 2026-12-23
Proposal: [Engineering perspectives](../PROPOSALS/2026-12-23--engineering-perspectives.md)
Review Boundary: feat/c036-engineering-perspectives into main only by separately authorized no-fast-forward merge

## Outcome

Teach Tempo to select engineering perspectives according to the consequences of a decision. Catch material failures that the current release misses, preserve direct execution for routine work, and show whether independent challenge earns its cost on the next change. First use this method to decide how Tempo itself should evolve.

## Non-Goals

No mandated board, named-person imitation, automatic delegation, required wiki access, language selection or assumed tenth skill. No merge or publication.

## Acceptance Criteria

- [x] AC1 — A maintainer can trace the eight perspectives and 54 decision classes to coverage, a demonstrated gap or an exclusion. The internal review compares unchanged Tempo, targeted improvements and a standalone prototype.
  - Evidence: [Coverage](../EVALS/perspectives/coverage.md), [competing recommendations](../EVALS/perspectives/README.md) and [catalog control](../EVALS/perspectives/results.md#catalog-and-independence).
- [x] AC2 — Matched trials show whether the selected approach reduces critical omissions within the frozen budget. Preserve approval boundaries and never count a missing specialist or repeated self-review as independent evidence.
  - Evidence: [Blind comparison](../EVALS/perspectives/results.md#change-review) and [equal-effort panels](../EVALS/perspectives/panels.md). No candidate qualified.
- [x] AC3 — Fresh maintainers perform previously undisclosed changes in two decision families. Verify correctness and measure review, rework and subsequent edit costs.
  - Evidence: [Six maintenance families](../EVALS/perspectives/results.md#maintenance) with 24 withheld edits. Human effort remains unknown.
- [x] AC4 — A qualifying improvement passes standalone, trigger, safety and canonical checks with a review record. If none qualifies, close the investigation with the unchanged baseline and explicitly leave the product improvement unproven.
  - Evidence: [Review](../REVIEWS/2026-12-23--engineering-perspectives.md). Applied the unchanged-baseline fallback. No demonstrated product improvement.

## Authority Envelope

### May Continue Without Asking

- Local T1 research, session agents, isolated comparisons, reversible guidance and evidence records within the approved proposal.

### Must Pause for Approval

- Expanded scope, sensitive or external effects, spend, destructive changes, compatibility breaks, merge and publication. Record approved limits before activation.

## Work Units

| Unit               | Status | Exit criteria                                            | Verification                                  |
| ------------------ | ------ | -------------------------------------------------------- | --------------------------------------------- |
| C035               | done   | Preserve draft goal and proposal                         | Goal validation and pnpm verify               |
| 1. Internal review | done   | Identify a decision that alternatives handle differently | Map and adversarial decision record           |
| 2. Pilot design    | done   | Freeze cases, costs and rejection conditions             | Mixed case and simple control rehearsal       |
| 3. Prototype       | done   | Exercise smallest standalone variants                    | Isolated installation and trigger checks      |
| 4. Compare         | done   | Resolve trade-offs under concealed grading               | Matched results and follow-up edits           |
| 5. Disposition     | done   | Adopt only supported guidance or retain baseline         | Independent review and canonical verification |

## Progress

- 2026-12-23 — Draft prepared on request. No implementation has begun.
- 2026-12-23 — Owner activated the goal. Three independent perspectives compared the alternatives.
- 2026-12-23 — Compared three isolated revisions, reviewed six panels and audited policy changes. Closed the investigation under AC4.

## Evidence

- Tempo 533bf78 and local wiki 744406a. The [prior comparison](../EVALS/judgment/results.md) remains historical evidence. This goal does not reopen it.

## Discoveries

- The wiki models potential evidence coverage. The selected panel tied the fixed panel. Improved aggregate coverage hid a new missed authority conflict. One maintenance improvement reversed in the second repetition.

## Decisions

- Use the existing nine skills as the control. Keep selection of review depth separate from authority to act.

## Retry State

- Current attempt: 0
- Maximum attempts per unchanged failure: 2
- Last failure: none

## Next Action

- No remaining action in this investigation. Reopen with a distinct intervention and unseen cases if a new comparison is approved.

## Pause Conditions

- Pause when evidence or authority is unavailable for the affected step. Stop scoring on compromised blinding or leaked fixtures. Preserve the invalid run and commission unseen cases before retesting.

## Outcomes

- Investigation complete. The broader engineering outcome remains open. Keep the nine skills from 533bf78. The [selector](../EVALS/perspectives/challenge.md) is available to contributors only.
