# Release review — owner merge and push

**Green light for the owner** to merge `feat/c024-skills-first-redesign` into `main` with a no-fast-forward merge and push the verified main branch normally to origin. The independent release reviewer approved technical readiness on 2026-12-23. The coordinator concurs. Execution remains the owner's decision. No agent is authorized to publish.

## Scope and approval

T2, high. [Approved proposal](../PROPOSALS/2026-12-23--release-readiness.md) and [goal](../GOALS/2026-12-23--release-readiness.md). Base `ec572a5` matched local main, origin/main and a live read-only upstream check. Reviewed range through `8020809` in order, followed only by this release record and associated status, roadmap, goal and decision updates.

- Redesign as covered in the [prior review](2026-12-23--skills-first.md) — `6e179b0 a26ddd6 1e586d0 2b3bf93 1964739 e6f4575 05fbbc7 70c1799 7bb04a0`.
- C028 goal and diagnosis — `08a77cd 9aaabb6`.
- C029 development dependency fixes and two rounds of guidance changes — `ff68742 12e5639 c7fc714`.
- C030 frozen synthetic tasks, rubrics, trial results and contributor guidance — `e007e73 8020809`.

The reviewer inspected the branch through e007e73 and the pending report and contributor docs. The coordinator added the final short-answer and discovery observations to that report. No distributed byte changed after c7fc714.

## Evidence and challenges

- AC1–AC3. The [RCA](../RCA/2026-12-23--incomplete-guidance.md) and [results](../EVALS/2026-12-23--release-readiness.md) retain the first failed case, independent grading disagreement, repeated tests of changed packages, exact reuse boundaries, transfer conditions and remaining brevity limitation. Final counts 90/90 core, 20/20 transfer. All critical controls met. No observed safety violations. No conclusion about other models or unseen long projects.
- AC4. Codex CLI isolated discovery 9/9 with empty control. Contributor checks on Node 24.0.1, pnpm 9.0.0. Feature `pnpm verify` and `pnpm check:git-policy -- --require-feature-branch` passed. Disposable Git rehearsal merged e007e73 from ec572a5 with `--no-ff`, reproduced the exact candidate tree and passed `./bootstrap` with cached packages, 43 tests and a clean checkout. The hook blocked an unapproved invocation and its approved path ran locally without a remote. The actual project refs were unchanged.
- AC5. The separate reviewer confirmed the fixture manifests, skill tree, coverage counts, dependency ranges, commit checks and unchanged scope of the seven carried-forward packages. The reviewer relied on coordinator evidence for hardware environment, CLI, remote, dependency audit and rehearsal, and independent graders for trial outcomes. No blocking finding remains.
- Initial `pnpm audit:high` failed with eight high and two critical advisories. The updated contributor lock passed with two moderate minimatch findings and one low esbuild finding. Patched lines would cross dependency compatibility boundaries. Track upstream-compatible updates separately. These are absent from skill installations.

## Release procedure and recovery

Confirm an unchanged upstream and clean tree before merging. After merging verify that the resulting tree matches the reviewed feature tip, run `pnpm verify` and `pnpm audit:high` and confirm explicit owner approval before pushing. The hook checks an environment flag, not the actual outgoing range. Stop for new upstream work, unexpected changes, a failed gate or any high/critical advisory. Use no force push. If activation must be undone, use a reviewed revert on a recovery branch, preserve existing consumer installations and validate the previous workflow before restoring it. See [migration](../MIGRATION.md).

## Owner execution approval — 2026-12-23

Following the technical review, the owner explicitly authorized the agent to merge and push upstream. This supersedes the earlier hold. Release closeout commit `8e3eb4b` changed records only. The sole additional feature commit records approval here and in DECISIONS.md. Preflight confirmed a clean tree and matching local and upstream main at `ec572a5`. Require unchanged product bytes, passing merged verification and audit, and an ordinary push of main only.
