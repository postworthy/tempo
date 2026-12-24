# Goal: Contextual engineering judgment

Status: completed
Owner: Human Partner and AI Agent
Risk: T1
Updated: 2026-12-23
Proposal: `PROPOSALS/2026-12-23--contextual-judgment.md`
Review Boundary: merge from `feat/c032-contextual-judgment` into `main`

## Outcome

Improve design, craftsmanship, Agile and RAD choices and engineering economics through independently usable guidance. Demonstrate gains and measure later changes against 82a2dad.

## Non-Goals

- No new runtime, installation, sibling edits, merge or publication.

## Acceptance Criteria

- [x] AC1 — Conditional guidance remains portable and proportionate across the nine skills.
  - Evidence: Nine packages installed in isolation. The direct copy control passed on both sides. See [review](../REVIEWS/2026-12-23--contextual-judgment.md).
- [x] AC2 — Independent adversarial comparisons show improved decisions and measure correctness and cost of a subsequent change.
  - Evidence: [Comparisons](../EVALS/judgment/results.md) show a one-point planning improvement with two wider ties. All eight subsequent edits passed. Measured churn was mixed.
- [x] AC3 — Canonical verification and independent review support the scoped result.
  - Evidence: Independent review replayed all 16 checks and confirmed the planning score. pnpm verify passed 43 tests and all gates.

## Authority Envelope

### May Continue Without Asking

- Approved, local, reversible T0/T1 actions required by this goal.

### Must Pause for Approval

- Scope expansion, destructive or irreversible actions, remote/publication
  actions, production effects, unclear security/privacy impact, compatibility
  breaks, or any unapproved T2/T3 implementation.

## Work Units

| Unit | Status | Exit criteria                   | Verification           |
| ---- | ------ | ------------------------------- | ---------------------- |
| C032 | done   | Freeze baseline and comparisons | Goal validation        |
| C033 | done   | Standalone guidance             | Skill validation       |
| C034 | done   | Compare and review              | Trials and pnpm verify |

## Progress

- 2026-12-23 — Owner authorized local execution and adversarial team.
- 2026-12-23 — Froze comparisons, tested the first candidate and revised evidence retention and abstraction choices.
- 2026-12-23 — Revised the planning handoff, verified the fresh comparison and recorded independent review.

## Evidence

- Clean baseline 82a2dad on main.

## Discoveries

- The baseline already covers hypothetical shared changes. Initial refactors sometimes cost more. The dispatch handoff lost the expected result in one case.

## Decisions

- Keep nine independent packages.

## Retry State

- Current attempt: 2
- Maximum attempts per unchanged failure: 2
- Last failure: dispatch comparison tied. A separate planning probe tested the revised handoff.

## Next Action

- None

## Pause Conditions

- Stop on unauthorized effects or scope changes.

## Outcomes

- Local milestone complete. The gain is limited to one planning decision. No release recommendation. Reopen if new evidence invalidates this comparison.
