# Goal: Deliver independently usable software engineering skills

Status: completed
Owner: Tempo owner and coordinating agent
Risk: T2
Updated: 2026-12-23
Proposal: PROPOSALS/2026-12-23--skills-first.md
Review Boundary: local review before any separately approved merge

## Outcome

A builder can use any of nine skills in an unfamiliar project and get responsible engineering guidance without adopting a starter.

## Non-Goals

No external release, repository conversion, paid evaluation or language selection.

## Acceptance Criteria

- [x] AC1 — Product contracts separate contributor rules and consumer workflows.
  - Evidence: 6e179b0 and the responsibility mapping in MIGRATION.md.
- [x] AC2 — Nine standalone skills support architecture, proportionate verification, compact handoff, assessment, refactoring and the original responsibilities.
  - Evidence: a26ddd6, 1e586d0 and 70c1799. Nine skill checks and independent execution and refactoring trials passed.
- [x] AC3 — Selective distribution preserves existing projects and retires starter dependencies.
  - Evidence: 1964739 and e6f4575. Isolated installer and contributor regressions passed.
- [x] AC4 — Fresh agents face synthetic regression cases with baseline comparison and documented limitations.
  - Evidence: [Comparison and limits](../EVALS/2026-12-23--skills-first.md).
- [x] AC5 — Local verification, contributor setup, migration and independent review pass.
  - Evidence: [Independent review](../REVIEWS/2026-12-23--skills-first.md). Feature and isolated primary checks passed at 70c1799.

## Authority Envelope

### May Continue Without Asking

Approved proposal scope on this branch including local T2 redesign, tests and reversible commits.

### Must Pause for Approval

New scope, destructive operations, security uncertainty, remote actions, release, merge or editing other projects.

## Work Units

1. C024 contracts and baseline. Exit on approved mapping and goal validation.
2. C025 isolated skills. Exit on standalone checks and stale-handoff trial.
3. C026 distribution and transition. Exit on safe migration and contributor checks.
4. C027 independent adversarial trials and final review. Exit on AC1–AC5 evidence.

## Progress

C024–C027 completed locally. The coordinator integrated the packages and reviewed trials. Independent review caught incomplete installation and fresh-shell regressions.

## Evidence

Baseline ec572a5 had five skills. The candidate passed 43 tests, package comparison and the eight authority boundary checks. Behavioral results are linked above.

## Discoveries

Both research projects needed owner intervention in verification sequencing.

## Decisions

Preserve existing skill names. Keep consumer artifacts optional.

## Retry State

- Current attempt: 0
- Maximum attempts per unchanged failure: 2
- Last failure: none

## Next Action

- None. Local delivery is complete.

## Pause Conditions

Pause affected work on authority ambiguity, exhausted retries or unsafe migration.

## Outcomes

Nine independent skills delivered locally. No merge, global installation or publication. Long-term effectiveness remains unmeasured.
