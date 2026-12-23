# Change Review — independent engineering skills

2026-12-23 · T2 · [Proposal](../PROPOSALS/2026-12-23--skills-first.md) · [Goal](../GOALS/2026-12-23--skills-first.md)

**Ready for local handoff.** The owner authorized redesign and local implementation. Merge and publication remain unapproved. Any future merge from `feat/c024-skills-first-redesign` to `main` requires a separate no-fast-forward decision and recheck of the final range.

## Scope

Implementation range `ec572a5..70c1799` covers the following commits in order. The subsequent closeout records carry evidence only.

- C024 · `6e179b0` product contracts, constitutional scope, proposal and goal
- C025 · `a26ddd6` original five skills, `1e586d0` four new skills and validator, `2b3bf93` decision scenarios
- C026 · `1964739` selective installation and migration, `e6f4575` contributor setup and retirement of starter components
- C027 · `05fbbc7` contributor shell recovery, `70c1799` refactoring guard-order check and shell whitespace cleanup

## Challenge and response

The independent reviewer (redteam) inspected skill guidance, changed paths, safety, compatibility, trigger examples and test coverage. The coordinator integrated the changes and inspected trial results separately.

- Missing linked instructions and incomplete default catalogs initially passed installation. The implementation now checks both before writing. Independent synthetic retests confirmed refusal and preservation of unrelated files.
- Symlinked temporary roots could break the build rehearsal. The build uses the physical temporary root. The installer continues to reject user-selected symlinks.
- In a Corepack-only shell the hook failed with exit 127 after bootstrap removed its temporary shims. The shared contributor helper restores them for nested commands. Reviewer reproduced failure and confirmed the correction offline. No push was attempted.
- A consolidation trial raised a possible change in truth-test order. The revised guidance requires checking skipped effects. A separate metered-lookup exercise preserved both caller behaviors.
- Prompt review covered discovery for a new library, offline adoption using existing tickets and a display fix with unapproved ledger export. No new project files or authority are prerequisites. Keep the original project rules when migrating.

## Evidence

- AC1 and AC2. Package-local reviews, isolated single-package installs and direct skill trials. The [comparison](../EVALS/2026-12-23--skills-first.md) gives the setup, results, omissions and limits. Trigger selection does not establish complete answers.
- AC3. Exercised single, selected and complete installation, byte comparison, reruns, legacy flag rejection, unchanged local customizations, hook configuration and refusal of unsafe paths.
- AC4. Matched four-case comparison, 28 routing prompts, 18 decision prompts and three implementation exercises. Fixture tests and agent trials are reported separately.
- AC5. At `70c1799`, `pnpm verify` and `pnpm check:git-policy -- --require-feature-branch` passed. A fresh isolated Git checkout at the identical revision on a local branch named main passed `./bootstrap` using a copied offline dependency cache and left a clean tree. Both suites passed 43 tests, 18 scenario integrity checks and distribution comparison. The Corepack-only rehearsal at `05fbbc7` passed the same suite. `git diff --check ec572a5` passed after removing a trailing blank line.

## Risk and rollback

This breaks old installer and initialization invocations explicitly. Existing project state and installed copies remain untouched. Follow [migration guidance](../MIGRATION.md) and retain a prior checkout or separate skills directory. On unexpected writes, incorrect routing or lost controls, stop adoption, restore the previous discovery configuration and verify the original workflow. Maintainers can revert these commits in reverse dependency order on a branch. No application data migration.

The installer assumes a trusted checkout and exclusive access during copying. The evaluation used local synthetic data. Actual host discovery, concurrent writes, a cold network install and a public release audit were outside this local decision. No new dependencies, secrets, logs or external effects are part of the change.
