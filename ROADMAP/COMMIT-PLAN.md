# ROADMAP/COMMIT-PLAN

This plan decomposes work into atomic commits. Update as commits land.

## Current Next Commit

Use pnpm goal:status to find the active goal and its next action, if any.

### C024

Product contracts, team goal and baseline.

### C025

Nine independent skills and trigger checks.

### C026

Skills-only distribution, contributor tooling and starter retirement.

### C027

Behavioral comparison, adversarial review and qualification.

## Milestone M0 - Foundation and Governance

### [DONE] C001 - docs(repo): establish constitutional workflow baseline

Acceptance met:

- `AGENTS.md` states constitutional precedence.
- `PROPOSALS/` directory exists.
- `ROADMAP/COMMIT-PLAN.md` initialized.

### [DONE] C002 - chore(repo): initialize toolchain and package baseline

Acceptance met:

- Repo installs cleanly.
- `pnpm verify` and `pnpm verify:fast` scripts exist and run.
- TypeScript, linting, formatting, and test baseline added.

### [DONE] C003 - ci(repo): enforce canonical verification gate

Acceptance met:

- Optional hosted CI surface runs `pnpm verify`.
- Local-first Change Review remains required at the Review Boundary.

### [DONE] C004 - docs(onboarding): enforce novice-first bootstrap flow

Acceptance met:

- `BOOTSTRAP.md` defines first-run contract and mandatory intake questions.
- `PROJECT-BRIEF.md` exists for user-intent capture.
- `AGENTS.md`, `README.md`, and `VERIFY.md` align on onboarding + verification behavior.
- Assistant adapter files (`CLAUDE.md`, `CODEX.md`, Cursor rule) route to canonical instructions.

### [DONE] C005 - docs(onboarding): add discovery-first idea shaping flow

Acceptance met:

- `BOOTSTRAP.md` requires discovery/rubberduck conversation before brief finalization.
- `PROJECT-BRIEF.md` captures motivation, alternatives, assumptions, and unknowns.
- `AGENTS.md` enforces clarifying-question minimums during bootstrap.
- `check:docs` validates discovery-specific onboarding sections.

### [DONE] C006 - docs(governance): require decomposition before implementation

Acceptance met:

- `CONSTITUTION.md` includes decomposition-before-development requirements for T1/T2/T3 work.
- Definition of Ready gate added for non-trivial work.
- `PROPOSALS/TEMPLATE.md` includes decomposition plan section with per-unit verify/exit criteria.
- `AGENTS.md` and docs checks enforce decomposition requirements.

### [DONE] C007 - docs(governance): enforce local-first review boundary model

Acceptance met:

- Hosted-platform-centric language replaced with local-first Change Review and Review Boundary terminology.
- Review Records required at `REVIEWS/YYYY-MM-DD--short-title.md` for non-trivial merges.
- Hosted external review surfaces marked optional and non-authoritative.

### [DONE] C008 - docs(onboarding): add bootstrap and toolchain provisioning baseline

Acceptance met:

- Canonical local bootstrap entrypoint `./bootstrap` added.
- `GETTING_STARTED.md` added for repo-already-cloned setup flow.
- Toolchain pin artifact (`.nvmrc`) added with runtime requirement.
- `CONSTITUTION.md`, `AGENTS.md`, and `VERIFY.md` updated with bootstrap policy and constraints.
- docs checks enforce required bootstrap artifacts and language.

### [DONE] C009 - docs(template): separate template history from active project records

Acceptance met:

- Existing dated template proposals moved to `TEMPLATE_HISTORY/PROPOSALS/`.
- Active `PROPOSALS/`, `REVIEWS/`, and `RCA/` remain template-only in fresh-template mode.
- `./bootstrap --init-project` added for one-time project baseline reset with backups.
- Docs checks enforce clean live record folders while `PROJECT-BRIEF.md` is unfilled.

### [DONE] C010 - chore(governance): enforce git execution controls and policy checks

Acceptance met:

- `CONSTITUTION.md`, `AGENTS.md`, `VERIFY.md`, and templates specify git preflight, branch naming, trailers, and merge method controls.
- Adapter files (`CODEX.md`, `CLAUDE.md`, Cursor rule) include compact git non-negotiables for context compression resilience.
- Added `pnpm check:git-policy` and integrated it into canonical verify.
- Added repository-local hooks (`.githooks/pre-commit`, `commit-msg`, `pre-push`) and bootstrap hook-path setup.
- `check:docs` now enforces presence of git policy artifacts and hook executability.

### [DONE] C011 - docs(bootstrap): support adopt-existing onboarding mode

Acceptance met:

- `BOOTSTRAP.md` now defines `greenfield` and `adopt-existing` onboarding modes with mode selection and delta-question intake guidance.
- `AGENTS.md` mandatory work loop now requires mode selection and repository discovery before intake in adopt-existing mode.
- Added repository discovery scanner (`scripts/intake-scan.mjs`) and npm script (`pnpm intake:scan`).
- `bootstrap` now supports `--mode` and auto-mode detection; it can run intake scan artifacts in adopt-existing mode.
- `PROJECT-BRIEF.md` now captures inferred-vs-confirmed facts for existing-codebase onboarding.
- `GETTING_STARTED.md` includes an explicit existing-repo adoption path.

### [TODO] C012 - docs(spec): define modern Tempo product contract

Goal:

- Define Tempo's first complete product contract and modernization execution goal.

Acceptance:

- `PROJECT-BRIEF.md` and `SPEC.md` include objective, users/workflows, constraints, non-goals, acceptance criteria, risk level, safety boundaries, and verification.
- The modernization goal is self-contained and resumable.
- The foundation-repair proposal satisfies Definition of Ready.

### [DONE] C015 - docs(prompting): align starter prompts with canonical prompt guidance

Acceptance met:

- `PROMPTING.md` defines instruction layers, output contracts, stop conditions, and scoped task updates.
- `README.md`, `BOOTSTRAP.md`, and adapter docs reference the prompt contract.
- Prompt-facing docs include few-shot examples and lightweight prompt review guidance.

## Milestone M1 - First Vertical Slice

### [TODO] C013 - feat(app): ship thin end-to-end slice

Goal:

- Deliver one minimal but complete user-visible workflow.

Acceptance:

- One workflow functions end-to-end.
- Behavior covered by tests appropriate to the stack.
- Verification passes.
- Docs updated (`STATUS.md`, `DECISIONS.md`, proposal notes).

### [TODO] C014 - harden(app): add guardrails from first slice learnings

Goal:

- Address reliability gaps discovered in M1.

Acceptance:

- RCA-driven improvements are implemented.
- Preventive controls added (tests, lint rules, assertions, or observability).

## Milestone M2 - Skills and Goal-Native Tempo

### [DONE] C016 - fix(governance): repair bootstrap and contract validation

Goal:

- Make clean primary-branch verification valid while preserving direct-commit protection, and add structural contract validation.

Acceptance:

- `pnpm verify` passes on clean `main`.
- The pre-commit hook rejects direct commits on `main`.
- Malformed contracts, active placeholders, and canonical-command drift fail focused tests.

Evidence:

- `pnpm verify` passed on the compliant feature branch and an isolated clean `main` at commit `8ef1f06` on 2026-07-24.
- Focused temporary-repository tests cover read-only `main` verification and hook rejection.
- `./bootstrap --no-verify` completed non-interactively with the frozen lockfile.

### [DONE] C017 - refactor(governance): create concise kernel and goal state

Goal:

- Reduce always-loaded guidance and add a canonical living execution-plan model.

Acceptance:

- `AGENTS.md` is no more than 120 lines unless an evidence-backed exception is recorded.
- A fresh-context agent can identify and resume the active goal.
- Authority, pause, evidence, retry, and completion rules are explicit.

Approval boundary:

- T2 proposal: `PROPOSALS/2026-07-24--concise-kernel-living-goals.md`
- Explicit human approval was recorded on 2026-07-24.

Evidence:

- Constitution 2.1: commit `b425fa2`.
- 113-line repository kernel: commit `ba97a34`.
- Living-goal lifecycle, validator, and fixtures: commit `729c304`.
- Resumption thin slice: `EVALS/2026-07-24--goal-resumption-thin-slice.md`.

### [DONE] C018 - feat(skills): add focused Tempo skill bundle

Goal:

- Ship focused repo-local Agent Skills for onboarding, goal planning and execution, review, and RCA.

Acceptance:

- All skills pass current schema and repository validation.
- Skills use progressive disclosure with resolved references.
- Positive and negative trigger cases exist.

Evidence:

- Skill bundle: commit `1291dfe`.
- Structural and trigger validation: `pnpm check:skills`.
- Trigger cases and audit: `EVALS/skill-trigger-cases.json` and
  `EVALS/2026-07-24--skill-trigger-audit.md`.

### [DONE] C019 - feat(bootstrap): add portable Tempo adoption

Goal:

- Preserve the batteries-included greenfield setup and support stack-neutral adoption.

Acceptance:

- One documented public setup command remains canonical.
- Repeated greenfield bootstrap succeeds.
- A non-Node fixture adopts Tempo without receiving the TypeScript starter stack.

Evidence:

- Portable installer: commit `13409a6`.
- Non-Node, repeat, and conflict fixtures: `test/portable-adoption.test.ts`.
- Two consecutive greenfield bootstrap runs completed non-interactively on
  2026-07-24.

### [DONE] C020 - test(evals): validate skills and fresh-context goals

Goal:

- Demonstrate that skills and living goals improve real workflows without unacceptable context or interruption cost.

Evidence:

- Harness: commit `8f67342`.
- Report: `EVALS/2026-07-24--evaluation-report.md`.
- Result: 7/7 scenarios, 59 assertions, 0 failures; `AGENTS.md` 238→116
  lines; focused skills 0→5.

Acceptance:

- The seven minimum scenarios in the modernization goal have evidence.
- Deterministic assertions cover mechanical outcomes.
- Failures and false triggers become regression cases.

### [DONE] C021 - docs(release): complete migration and review evidence

Goal:

- Align public documentation, migration guidance, decisions, status, and review evidence.

Acceptance:

- Canonical verification and manual evaluations pass.
- The repository is merge-safe and publication-ready.
- No remote, push, or publication action has occurred.

Evidence:

- Migration guidance: `MIGRATION.md`.
- Criterion, safety, rollback, and verification inventory:
  `REVIEWS/2026-07-24--tempo-skills-goals-modernization.md`.
- Result: 22 tests, 7/7 evaluation scenarios, 59 assertions, isolated clean
  bootstrap pass, and all 20 goal criteria complete.

### [DONE] C022 - fix(release): remediate production readiness blockers

Goal:

- Repair the public setup, initialization, portable-containment, dependency, and
  evidence failures found by the final production sweep.

Acceptance:

- Plain and initialized clean-main bootstrap paths pass.
- Portable adoption rejects symlinks and known conflicts before mutation.
- The frozen graph has no unapproved high/critical advisory.
- Regression and exact-tree evidence return the Review Record to approved.

Proposal:

- `PROPOSALS/2026-07-24--production-readiness-remediation.md`

Evidence:

- Plain and initialized bootstrap replays passed from isolated `main`
  repositories built from `acdfef0`; plain bootstrap left a clean worktree.
- Six portable fixtures prove symlink containment, conflict atomicity,
  stack-neutral operation, preservation, and idempotence.
- `pnpm verify` passes 27 tests and 7/7 evaluation scenarios with 59 assertions.
- `pnpm audit --audit-level=high` exits 0 with one low advisory.
- Final decision:
  `REVIEWS/2026-07-24--tempo-skills-goals-modernization.md`.

### [DONE] C023 - fix(bootstrap): enforce clean initialized-project boundary

Goal:

- Convert an auditable Tempo source clone into a fresh user project without
  active Tempo-development decisions, plans, goals, or release evidence.

Acceptance:

- Machine-readable reset/archive/retain/preserve policy is enforced.
- Initialized state contains neutral project contracts and reusable Tempo
  capabilities only.
- Exact source and initialized release paths pass canonical verification.

Proposal:

- `PROPOSALS/2026-07-24--clean-initialized-project-boundary.md`

Evidence:

- `INITIALIZATION-POLICY.json` drives reset, archive, retain, and preserve
  behavior plus deterministic validation.
- Exact `9659908` plain and initialized `main` replays pass 27 tests, 7/7
  evaluation scenarios, 59 assertions, and build.
- Initialized state archives 17 Tempo-development artifacts, resets five
  project contracts, preserves reusable policy paths byte-for-byte, and leaves
  `TEMPLATE_HISTORY/` unchanged.

### C028

Diagnose behavioral omissions under matched prompts.

### C029

Correct demonstrated guidance and contributor dependency gaps.

### C030

Independently evaluate frozen packages and implementation behavior.

### C031

Review release gates and issue the owner decision.

### C032

Freeze contextual judgment criteria and the baseline release.

### C033

Refine standalone guidance and verify independent packaging.

### C034

Compare behavior and follow-up edits, then independently review the evidence.

### C035

Prepare the [engineering perspectives goal](../GOALS/2026-12-23--engineering-perspectives.md) and [comparison plan](../PROPOSALS/2026-12-23--engineering-perspectives.md). Planning only. Sequence implementation after approval.

### C036

Activate the engineering perspectives goal. Compare alternatives on Tempo and freeze the evaluation protocol.

### C037

Evaluate isolated skill changes, independent review and subsequent edits against 533bf78.

### C038

Integrate supported guidance, verify portability and record an independent decision.

### C039

Continue the approved engineering perspectives work with a distinct architecture intervention. Freeze a fresh comparison before exposure.

### C040

Evaluate the architectural counterexamples against 533bf78 and inspect independent maintenance changes. Record adverse evidence.

### C041

Apply the existing adoption gates, verify isolation and document the reviewed disposition.

### C042

Separate runnable change review from architecture advice. Freeze paired probes, assess room for improvement and apply the unchanged behavioral gates.

### C043

Record evidence, costs and limitations, verify selected packages and update the handoff.

### C044

Use historical verification omissions to freeze a comparison of acceptance decisions made by executable tests.

### C045

Run independent defect and maintenance checks. Inspect disputed decisions and cost.

### C046

Review the adoption criteria, verify the distribution and record the outcome.

### C047

Compare bounded combinations on independent projects under the C044 controls. Require all behavioral gates and inspect each differential.

### C048

Integrate only a qualified standalone package. Verify and record independent disposition and remaining limitations.

### C049

Check the frozen verification guide against two independent finite populations of interaction errors. Require both the new comparison and combined results to qualify.

### C050

Finish the C048 integration decision with the independent audit and complete verification.

### C051

Audit the saved test results and separate recurring execution cost from one-time maintenance effort. Keep the frozen outcome and scope unchanged.

### C052

Freeze separate historical replay criteria, disposable boundaries and reference controls.

### C053

Compare verification decisions and subsequent changes on the two historical excerpts. Preserve adverse evidence and review limitations.

### C054

Review the adoption threshold, integrate only qualified guidance and verify the distribution.

### C055

Preserve decision-specific evidence in the existing contributor selector while grouping common perspectives. Check mixed and routine output, an isolated policy edit, invalid input and all 54 decisions. Keep the catalog and completed trials unchanged.

### C056

Record the independent legacy website review, disposition against the original criteria and remaining evidence needed. Documentation only. No reopening of graded comparisons.

### C057

Establish the simplification study and preserve the previous blocked investigation.

### C058

Compare actual behavior with an independent design before selecting experiments.

### C059

Audit guidance by reader, decision and consequence of deletion.

### C060

Compare frozen variants on unseen work under the chosen study design.

### C061

Review evidence, dispositions, migration and rollback.

### C062

Capture intent, course correction and scope boundaries in synthetic regression cases.

### C063

Revise planning and execution guidance and compare decisions against the existing packages.

### C064

Review candidate, evidence limits and recovery.

### C065

Preserve cross-goal constraints and update the next action after a change of direction. Check independent handoffs, architecture and review before submission.

### C066

Freeze the [application security comparison](../PROPOSALS/2026-12-31--application-security.md) before drafting guidance.

### C067

Exercise protections through a scheduled report and a fresh maintainer.

### C068

Compare integrated guidance, a standalone specialist and independent peers.

### C069

Apply the evidence gates before changing the catalog or existing workflows.

### C070

Qualify the candidate, record limitations and prepare for commit.

### C071

Reopen the application security comparison for distributed requirements and context limits.

### C072

Compare successive ordinary development goals with independent and solo attention.

### C073

Measure protection and functionality after a new maintainer takes over.

### C074

Review the evidence, costs and limits before preparing the local candidate.

### C075

Record the owner-directed T2 decision and product contract.

### C076

Package application security with selection, migration and acceptance tests.

### C077

Integrate security decisions into existing skills without requiring siblings.

### C078

Qualify the ten-package candidate and record limits and recovery.

### C079

Freeze model comparison controls and check the maintenance fixtures.

### C080

Run the controlled pilot and review evidence before expanding.

### C081

Prepare the activation and handoff comparison with independent consumer checks.

### C082

Measure repository transfers, observed guidance use and limits.

### C083

Prepare a longitudinal comparison of one-time onboarding and continued guidance.

### C084

Measure skill use, handoffs and delivery after context transitions.

### C085

Preserve explicit project preferences and distinguish data sources in verification.

### C086

Check authorization, transfer and independent evidence in fresh sessions.
