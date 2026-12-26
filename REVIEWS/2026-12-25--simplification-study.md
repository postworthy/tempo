# Simplification study checkpoint

Local T1 review on docs/c057-simplification-study against c7f5085 under the [proposal](../PROPOSALS/2026-12-25--simplification-study.md). This is a self-review of the first two units. The independent designer did not review the patch.

## Commits in Scope

- 5437f74 established the study and preserved blocked work.
- 1ba9c1b compared the fresh proposal with the repository.

## Acceptance and verification

AC1 and AC2 have [design evidence](../EVALS/simplification/design.md). The original goal retained its failed criteria and reopening condition. The roadmap points to the new goal. The fresh context saw repository instructions. Its forecast has no measured support.

For each unit pnpm check:goal selected the study and pnpm verify passed with 47 tests. C058 initially failed formatting on the Markdown comparison table. Formatting that file and rerunning the gate resolved it. Offline evaluation validated 18 fixtures and eight authority cases with zero agent trials. git diff --exit-code 533bf78 HEAD -- .agents/skills confirmed unchanged packages.

## Rollback and safety

No implementation, installation into a user project or external action. After approval revert the scoped records newest first, then verify selection and run pnpm verify. The previous goal would again be active but unable to proceed.

## Approvals and follow-ups

Ready for the owner's design checkpoint only. AC3–AC5 remain open. No merge approval. A future no-fast-forward merge into main would require review of inherited changes and all later commits.

## C061 final local research decision

The owner chose resumption and authorized the remaining audit and trials. Additional commits reviewed were 992496b (checkpoint), 48d5ee7 (audit, treatment and protocol) and 021a689 (observations). This review supersedes the initial checkpoint's open items. It covers local research only.

### Findings and disposition

All five research criteria have evidence. The [comparison](../EVALS/simplification/design.md) establishes alternative designs. The [audit](../EVALS/simplification/audit.md) records the decision each proposed deletion could harm. The [pilot](../EVALS/simplification/results.md) establishes feasibility on two small projects with unusually clear local rules. It cannot establish a minimum effective instruction set or general equivalence.

| Mechanism                                                           | Decision and reason                                                                                                                                                                                                                                |
| ------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Nine independently selectable skills and local authority boundaries | Retain. Explicit invocation gives no evidence about changing discovery, merging routes or dropping constraints.                                                                                                                                    |
| Execution entry and recovery reference                              | Keep 533bf78. The shorter entry cleared the investigation threshold but tied on decisions and required the same production edits. Both entries led to full reference reads. Investigate selective access only if reading cost matters in practice. |
| Handoff and historical evidence                                     | Keep one current action while active. Remove duplicated live directions in the contributor roadmap. The blocked predecessor remains independently findable. Keep evidence that explains why old work stopped.                                      |
| Goal status, templates and validator                                | Retain current rules. Investigate conditional terminal fields and consolidated templates only with amendment authority and regressions for lost approvals, stale pointers and resumed closed work.                                                 |
| Installer, Git controls and required verification                   | Keep deterministic safeguards. Neither a prompt nor a passing example proves preservation of local files, actual approval or correct future behavior.                                                                                              |
| Additional modeling, rewriting and writing workflows                | Omit. Use state questions for disputed transitions, reconsider designs after a premise changes and test explanations through reader actions. No evidence supports compulsory phases.                                                               |
| Evaluation and extra reviewers                                      | Preserve independent expectations, subsequent changes and adverse findings. Stop sampling these tasks. The hidden grader checked behaviors that both supplied tests omitted. No standing panel or new runtime is warranted.                        |

### Transition and recovery

No user migration. Leave installed copies alone. Any future approved experiment should first use one isolated execution package, retain the old discovery path and compare the first authorized action and a later change. Stop on a missing obligation, false block, unsafe effect or unsupported completion. Restore the original discovery path and verify the resolved package and existing project records. Do not overwrite local customizations.

For contributor rollback, after authorization reverse C061 then 021a689, 48d5ee7, 992496b, 1ba9c1b and 5437f74. Check that the historical selection returns with its blocker intact. Do not rerun closed trials.

### Verification and approval

C059 and C060 passed pnpm check:goal and pnpm verify with 47 tests each. C061 checks goal closure, no active successor, unchanged skills against 533bf78, git diff --check and pnpm verify. The separate reader reviewed anonymous snapshots, not this branch. The coordinator reviewed the records and traces. No external effects, product approval, merge or publication. The original verification investigation remains blocked.
