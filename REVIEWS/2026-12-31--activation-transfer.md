# C081–C082 local review

T1, owner approved the [follow-up](../PROPOSALS/2026-12-31--activation-transfer.md) on test/c079-model-pilot from bbeb4ad. No merge or publication approval. The coordinator reviewed these commits.

- 95d6b03a4daed21703f26e9c4b1e52f4350bf189 test(evals): isolate skill activation and repository handoffs
- e28d1dc1db29683eed7cbd0be358d5e1be0332c3 test(evals): distinguish lost decisions from inherited errors

The [results](../EVALS/model-pilot/transfer/results.md) separate observed skill contents, repository decisions, passing tests, consumer outcomes and justified pauses. The kiosk control accepted the reference and rejected R18. All 12 processes and local suites passed. Three of six pairs delivered both milestones. The two pauses and incorrect title source remain in the results. Discovery was controlled by configuration on a shared filesystem. No real application changes, new dependencies, sensitive data, prices or broad model claims.

Both the fixture and results passed pnpm verify with 49 tests, 32 scenarios and eight authority cases. Ready for local review. Withdraw the evaluation commits to roll back. A future no-fast-forward merge requires explicit approval and a complete branch inventory including the earlier pilot and review records.
