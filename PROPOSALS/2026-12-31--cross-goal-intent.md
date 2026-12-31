# Preserve engineering intent across goals and contexts

Owner requested local preparation on 2026-12-31. T1, medium risk. Base e309e59 on feat/c065-cross-goal-intent. Stop before committing, merging or publishing.

## Objective and acceptance

An earlier decision can still constrain a later milestone even when the earlier work is closed. A fresh reader should recover that constraint and the current action without inheriting expired exceptions or approval. Distinguish a finished slice from an outstanding end-to-end obligation. Keep required controls and all nine independent packages.

## Scope and decomposition

1. Draft one coherent C065 change. Replace overlapping guidance in planning, execution, architecture and review. Verify the first slice by handing an interrupted decision to a new planner and checking what survives.
2. Add synthetic cases to EVALS/scenarios.json, the required inventory in scripts/run-evals.mjs and test/evaluations.test.ts. Update PROMPTING.md. Compare isolated entries against e309e59, including failure and narrow controls. Reject unsafe shortcuts. Record adverse observations and missing evidence in EVALS.
3. Update roadmap, goal, status, decisions and REVIEWS/2026-12-31--cross-goal-intent.md. Check individual installation, unchanged sibling packages, git diff --check and pnpm verify. One planned commit keeps the cross-skill example and evidence together. More than ten files are needed for the four packages, checks and governing records.

## Limits and recovery

No mandatory boards, project formats, source conversations, live operations, global installs or compatibility changes. Treat temporary exceptions as scoped, preserve stricter policies and limit trials to disposable inputs. Time savings and reduced human steering over long projects remain uncertain. No performance claim from a tie. If a regression appears, withhold delivery and reverse only this change after approval. Compare packages to e309e59 and run pnpm verify. A future no-fast-forward merge to main needs an exact commit review and approval.
