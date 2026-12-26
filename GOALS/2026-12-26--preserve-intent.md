# Goal: Preserve intent through changes in direction

Status: active
Owner: Human Partner and AI Agent
Risk: T1
Updated: 2026-12-26
Proposal: [Preserve intent](../PROPOSALS/2026-12-26--preserve-intent.md)
Review Boundary: local review on feat/c062-preserve-intent before any separately authorized merge

## Outcome

Help an agent retain the promised user workflow, respond to corrections and change course when supporting work displaces delivery.

## Non-Goals

No new skill, mandatory report, source project edits, remote work or deployment.

## Acceptance Criteria

- [x] AC1 — Synthetic regressions distinguish a demonstration from scope, corrected assumptions from wider authority and activity from delivery.
  - Evidence: [Five new cases](../EVALS/scenarios.json). Prompt extraction, four evaluation tests and 23 fixtures passed.
- [x] AC2 — Standalone planning and execution guidance and examples address these decisions. Compare fresh decisions against the prior version and report misses.
  - Evidence: [Fresh decisions and misses](../EVALS/2026-12-26--preserve-intent.md).
- [ ] AC3 — Verify package boundaries, canonical checks, recovery and review.
  - Evidence: pending

## Authority Envelope

### May Continue Without Asking

Local reversible T1 changes and isolated checks in scope. Owner approved independent session agents for synthetic comparisons.

### Must Pause for Approval

Expanded scope, higher risk, private data, external effects, irreversible actions, compatibility breaks and publication.

## Work Units

Follow [C062–C064](../PROPOSALS/2026-12-26--preserve-intent.md#acceptance-and-decomposition) in order.

## Progress

- C062 opened from b337d99. Earlier trials remain closed.
- C063 compared planning and execution against the prior packages. No general advantage established.

## Evidence

Use synthetic prompts only. Separate evaluation inventory from model observations.

## Discoveries

An example can become a prerequisite even when the user only intended to demonstrate a workflow.

## Decisions

Improve existing decision points. Keep local project rules authoritative.

## Retry State

- Current attempt: 0
- Maximum attempts per unchanged failure: 2
- Last failure: none

## Next Action

- Review the candidate, verify the final tree and record limitations.

## Pause Conditions

Stop affected work for unavailable evidence, authority conflicts or unsafe effects.

## Outcomes

Pending comparison.
