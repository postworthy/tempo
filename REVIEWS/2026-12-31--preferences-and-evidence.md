# C085–C086 local review

T1 on test/c079-model-pilot from 456dcb9. Owner approved both guidance refinements. The coordinator reviewed the [scope](../PROPOSALS/2026-12-31--preferences-and-evidence.md) and these commits.

- 3e314892c1fc4e97ea4bb396e3a7c2fb38db67c8 feat(skills): preserve owner preferences and verify source responsibilities
- a99d447da050aa547dcf2d1e9c6e529676bc76be test(evals): document preference transfer and source selection trials

[Fresh trials](../EVALS/model-pilot/preferences.md) confirmed scoped examples, permission boundaries and recovery by both successors with the direct README prompt. Optional wording still lost the preference in one pair. The guidance is advisory. No measured advantage on source mutations. Inventory follow-up and scope responses were partial. No installation, packaging contract, dependency or external action changed. No private sessions in Git.

The final candidate passed pnpm verify with 49 tests, 32 scenarios and eight authority cases. Ready for local review with the recorded limitations. Withdraw the two changes to roll back. No merge or publication approval. A later no-fast-forward merge requires the full inventory including the earlier evaluation and review commits.

## C079–C086 delivery review, 2026-12-31

The owner approved GitHub delivery. This supersedes the local-only disposition for the following T1 changes against 0990454c4e2b78f4160834f3812489ea34e254a1. The scope includes the pilot, transfer and adoption studies, two guidance revisions and their review records.

- 176c8736f03fc78af566e79173f54312f6eda6de test(evals): prepare matched gallery maintenance trials for three models
- 6a6ecef9a72f33cf99582623617f266f4ff6a5d3 test(evals): report matched outcomes and duplicate delivery sensitivity
- bbeb4ad7d33294fb9923ef1ac388feb1658b824e docs(review): record model pilot verification and limits
- 95d6b03a4daed21703f26e9c4b1e52f4350bf189 test(evals): isolate skill activation and repository handoffs
- e28d1dc1db29683eed7cbd0be358d5e1be0332c3 test(evals): distinguish lost decisions from inherited errors
- 83cf330b603384aa1052d7d85c874b20f62d6ab5 docs(review): record transfer evaluation boundaries and checks
- 22fb3f66eb9b473904d97f9f4c3006dfc4a1e807 test(evals): compare one-time onboarding across context changes
- 7be2f470eb3c6fcaee74bd20bd8fabbd6a3ac2a6 test(evals): report adoption through compaction and fresh handoffs
- 456dcb99bb23804fbfaf9df56076b1b43f1445a6 docs(review): record onboarding study checks and limits
- 3e314892c1fc4e97ea4bb396e3a7c2fb38db67c8 feat(skills): preserve owner preferences and verify source responsibilities
- a99d447da050aa547dcf2d1e9c6e529676bc76be test(evals): document preference transfer and source selection trials
- 010e0c02962cc9915f367c21089796ef5279834d docs(review): record guidance qualification and remaining limits

Only this review and the decision record change in the final approval commit. The audit found one low and two moderate advisories, none high or critical. Retain the documented trial limitations. Verify the feature branch and the no-fast-forward merge before pushing main. If rollback is approved, revert the merge on a new feature branch and repeat verification. No data migration.
