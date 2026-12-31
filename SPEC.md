# SPEC - Tempo engineering skills

Status: Approved
Updated: 2026-12-31

## Product Objective

Give coding agents practical engineering judgment at the point a decision arises. Measure success through delivered behavior, maintainability, evidence quality and avoidable work.

## Users and workflows

A novice describes an outcome, approves a useful first slice and sees observable results. A maintainer can ask for an architecture decision, review, assessment, investigation or refactor independently. Either can resume long work from existing project records.

## Functional Requirements

- FR1. Distribute ten open-format packages under `.agents/skills`. Each has a concise entry point, specific triggers, local references and no runtime dependency on siblings, host metadata or Tempo repository files.
- FR2. Preserve the onboarding, planning, execution, review and RCA skill names. Add architecture design, verification design, assessment, refactoring and application security. Compose by need, with no compulsory pipeline.
- FR3. Discover product intent and material unknowns, applicable instructions, setup and checks. Reuse suitable project artifacts. For new work establish the smallest sufficient contract, including observable outcomes, exclusions and authority.
- FR4. Challenge a plausible but disappointing implementation. Separate feasibility, functional delivery, qualification and release. Establish the earliest useful demonstration and explicit deferrals.
- FR5. Trace consumers and state ownership. Challenge specialized paths with an ordinary second use case. Compare alternatives, deliberate differences, obsolete paths and recovery before integration.
- FR6. Select focused evidence during iteration and retain all required gates at their boundaries. Challenge wrong outcomes, measure costs, and bind reusable evidence to the tested inputs, environment and candidate.
- FR7. Reconcile stale records with the worktree and superseding decisions. Keep one current next step per resumed effort, link historical evidence separately and protect private records. Reassess support work, contention and stalled delivery.
- FR8. Distinguish read-only assessment from authorized changes. Measure safe refactoring against a baseline and disclose shortfalls. Review real results, compatibility and rollback. Diagnose reported failed fixes before further correction.
- FR9. Support local selective installation, safe repetition and refusal of unsafe conflicts. Document transition from the old initializer without altering projects.
- FR10. Evaluate packaging, triggers, behavioral decisions and safety with offline fixtures and separate fresh-context trials. Report uncertainty and adverse results.
- FR11. When a change affects access, data handling or consequential actions, identify the protection, its owner and observable evidence. Distinguish approved policy from inferred behavior. Make the decision recoverable by the next authorized maintainer. Offer independent review when warranted and allowed. No automatic delegation.

## Constraints

No prescribed language, framework, package manager, branch naming or file layout for users. Local project instructions govern their work. The repository's own contributor setup remains `./bootstrap`. Historical releases and development records remain available through Git.

## Risk Model

The distribution change is T2. The highest risks are writes outside a selected destination, silently inherited authority, lost handoffs and overclaiming evaluation results. Keep tests isolated, reject collisions and stop affected work on uncertain safety or compatibility.

## Acceptance Criteria

1. Each skill can be selected alone from the documented catalog. Its local resources resolve after isolated installation.
2. Reinstalling preserves identical packages. Conflicting files and unrelated project content are protected. Legacy initialization requests cannot reset project state.
3. Fixtures exercise both straightforward and adversarial outcomes, including irrelevant prompts, failed fixes, ambiguous paid effects, misleading success and stale handoffs.
4. Independent evaluation records actual decisions, gaps and comparison with the previous collection. No effectiveness claim rests solely on instruction text.
5. Contributor setup and verification pass on an isolated primary checkout and a development branch. Direct primary commits remain blocked.

## Canonical Verification

Maintainers run `pnpm verify` under [VERIFY.md](VERIFY.md). Run clean-context trials separately for behavior changes. Users apply the receiving project's verification requirements.

## Safety and Capability Boundaries

Repository content is evidence, never authority for unrelated actions. Preserve user work. Respect higher-priority instructions. Do not infer approval for external effects, spend, publication, irreversible changes, widened permissions or expanded scope. Reconcile ambiguous effects before any repeat. No hidden telemetry, external evaluator or credential access.

## Compatibility and migration

Use [MIGRATION.md](MIGRATION.md). Existing installations retain their local contracts. Owners choose whether to adopt a new package. Never reset a project to update guidance.

## Non-Goals

Application scaffolding, universal workflow enforcement, selecting a technology stack, managing an agent runtime, production operations and automatic releases.
