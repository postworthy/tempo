# Goal: Preserve engineering intent across goals and contexts

Status: completed
Owner: Human Partner and AI Agent
Risk: T1
Updated: 2026-12-31
Proposal: [Cross-goal intent](../PROPOSALS/2026-12-31--cross-goal-intent.md)
Review Boundary: local candidate on feat/c065-cross-goal-intent, stop before commit and push

## Outcome

A fresh agent can recover applicable commitments, retire obsolete directions and distinguish a finished milestone from the full user outcome.

## Non-Goals

No new workflow, automatic delegation, release or installation into existing projects.

## Acceptance Criteria

- [x] AC1 — Four standalone skills address enduring decisions, hidden prerequisites, interacting state and scoped completion. Keep optimization bounded.
  - Evidence: Four entries and the field example in PROMPTING.md cover the decision points.
- [x] AC2 — Exercise a fresh handoff and compare decisions against e309e59, recording misses and remaining human steering uncertainty.
  - Evidence: [Fresh handoff, comparison and repeat](../EVALS/2026-12-31--cross-goal-intent.md).
- [x] AC3 — Verify isolated packages, examples, fixtures, review and rollback.
  - Evidence: [Local checks and recovery](../REVIEWS/2026-12-31--cross-goal-intent.md).

## Authority Envelope

### May Continue Without Asking

Reversible T1 edits and authorized independent synthetic comparisons in local temporary directories.

### Must Pause for Approval

Scope expansion, private information, higher risk, destructive actions, compatibility breaks, external effects, commit and publication.

## Work Units

Follow [C065](../PROPOSALS/2026-12-31--cross-goal-intent.md#scope-and-decomposition) through local review.

## Progress

- 2026-12-31 — Opened on e309e59. No other goal active.
- 2026-12-31 — Compared decisions, clarified shared write access and repeated affected trials.

## Evidence

Four individually installed packages matched their trial copies. Offline fixture validation and fresh decisions are recorded separately.

## Discoveries

A successful operation may still rely on a person before the observed window.

## Decisions

Use existing project records and preserve the scope of prior decisions.

## Retry State

- Current attempt: 0
- Maximum attempts per unchanged failure: 2
- Last failure: none

## Next Action

- None. Local preparation complete.

## Pause Conditions

Pause affected work if isolation or authority is lost.

## Outcomes

Four revised entries and four synthetic cases. The revised handoff proposes shared wording when write permission is missing. No release or installation.
