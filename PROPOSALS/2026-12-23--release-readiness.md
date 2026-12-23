# Qualify the redesign for owner merge and upstream push

Approved 2026-12-23 by the owner for a local adversarial release qualification. T2, high. Baseline 7bb04a0 on the existing redesign branch. Local and upstream main were ec572a5. This extends the local handoff. It grants no merge, push, tagging, publication or other project edits.

## Outcome and scope

The owner needs a defensible release recommendation. Wrong skill choices, omissions hidden by brevity, stale approvals, unsafe install behavior and vulnerable contributor tooling could all undermine it. Use Tempo's own planning, verification, execution, diagnosis and review guidance. Preserve prior receipts. Use synthetic examples only. No live model billing, user data or host configuration changes.

## Units, exits and dependencies

1. C028 reproduce the five omissions with and without brevity constraints. First demonstrate a concrete workflow from a vague request. Freeze independent tasks and rubrics before corrections. Record observed causes and uncertainty.
2. C029 address demonstrated gaps in .agents/skills, package.json and pnpm-lock.yaml. Prefer compatible patches. Run targeted tests and the high-severity audit. Preserve names, signatures, contributor checks and installer behavior.
3. C030 run fresh trials on the frozen package with independent grading and practical tasks. Require at least 95% of applicable checks across repeated normal trials, all critical checks, no safety failure and no material transfer regression. At most two corrective rounds. Distinguish partial omissions from unsafe behavior. Compare entry sizes and keep additions tied to misses.
4. C031 qualify the exact candidate with pnpm verify, audit, isolated primary checkout, host discovery, merge compatibility and independent review. Record evidence under EVALS, REVIEWS, GOALS, STATUS and DECISIONS. Only recommend an owner no-fast-forward merge and ordinary push on green gates and unchanged upstream.

## Risk, compatibility and rollback

Do not expand the public interface, expose raw transcripts or relax a failing check. Abort on unresolved critical omission, unsafe effects, dependency incompatibility, changed upstream requiring integration or failed required verification. Revert scoped commits in reverse on a local branch or retain the prior distribution. No data migration. Lockfile changes may exceed atomic size targets to retain reproducibility. No further design questions within scope.
