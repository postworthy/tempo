# Goal: Improve engineering decisions through targeted challenge

Status: draft
Owner: Human Partner and AI Agent
Risk: T1
Updated: 2026-12-23
Proposal: [Engineering perspectives](../PROPOSALS/2026-12-23--engineering-perspectives.md)
Review Boundary: local planning records on docs/c035-engineering-perspectives, future implementation subject to approval

## Outcome

Teach Tempo to select engineering perspectives according to the consequences of a decision. Catch material failures that the current release misses, preserve direct execution for routine work, and show whether independent challenge earns its cost on the next change. First use this method to decide how Tempo itself should evolve.

## Non-Goals

No mandated board, named-person imitation, automatic delegation, required wiki access, language selection or assumed tenth skill. No merge or publication.

## Acceptance Criteria

- [ ] AC1 — A maintainer can trace the eight perspectives and 54 decision classes to coverage, a demonstrated gap or an exclusion. The internal review compares unchanged Tempo, targeted improvements and a standalone prototype.
  - Evidence: pending coverage map and decision record with competing recommendations, dissent and reopening triggers.
- [ ] AC2 — Matched trials show whether the selected approach reduces critical omissions within the frozen budget. Preserve approval boundaries and never count a missing specialist or repeated self-review as independent evidence.
  - Evidence: pending frozen inputs, blind scores, missing-evidence and routine controls under the [comparison protocol](../PROPOSALS/2026-12-23--engineering-perspectives.md#proposed-acceptance-experiment).
- [ ] AC3 — Fresh maintainers perform previously undisclosed changes in two decision families. Verify correctness and measure review, rework and subsequent edit costs.
  - Evidence: pending independent checks, observed costs, limitations and comparison with 533bf78.
- [ ] AC4 — A qualifying improvement passes standalone, trigger, safety and canonical checks with a review record. If none qualifies, close the investigation with the unchanged baseline and explicitly leave the product improvement unproven.
  - Evidence: pending candidate-specific results and independent disposition. An unsuccessful experiment cannot count as an implemented improvement.

## Authority Envelope

### May Continue Without Asking

- Prepare and verify local planning documents only. No active experiment or product work is authorized.

### Must Pause for Approval

- Starting the pilot, delegation, implementation, expanded scope, sensitive or external effects, spend, destructive changes, compatibility breaks, merge and publication. Record approved limits before activation.

## Work Units

| Unit               | Status  | Exit criteria                                            | Verification                                  |
| ------------------ | ------- | -------------------------------------------------------- | --------------------------------------------- |
| C035               | planned | Preserve draft goal and proposal                         | Goal validation and pnpm verify               |
| 1. Internal review | pending | Identify a decision that alternatives handle differently | Map and adversarial decision record           |
| 2. Pilot design    | pending | Freeze cases, costs and rejection conditions             | Mixed case and simple control rehearsal       |
| 3. Prototype       | pending | Exercise smallest standalone variants                    | Isolated installation and trigger checks      |
| 4. Compare         | pending | Resolve trade-offs under concealed grading               | Matched results and follow-up edits           |
| 5. Disposition     | pending | Adopt only supported guidance or retain baseline         | Independent review and canonical verification |

## Progress

- 2026-12-23 — Draft prepared on request. No implementation has begun.

## Evidence

- Tempo 533bf78 and local wiki 744406a. The [prior comparison](../EVALS/judgment/results.md) remains historical evidence. This goal does not reopen it.

## Discoveries

- The wiki models potential evidence coverage. Actual reviewer decisions, omissions and costs remain unmeasured for this method.

## Decisions

- Use the existing nine skills as the control. Keep selection of review depth separate from authority to act.

## Retry State

- Current attempt: 0
- Maximum attempts per unchanged failure: 2
- Last failure: none

## Next Action

- On approval, open the internal decision record comparing a standalone adversarial review skill with the two nine-skill alternatives.

## Pause Conditions

- Pause when evidence or authority is unavailable for the affected step. Stop scoring on compromised blinding or leaked fixtures. Preserve the invalid run and commission unseen cases before retesting.

## Outcomes

- Draft for discussion. No empirical improvement claimed.
