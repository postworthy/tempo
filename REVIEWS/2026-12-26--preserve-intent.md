# Local review of planning and execution

T1 on feat/c062-preserve-intent, base b337d99. [Approved scope](../PROPOSALS/2026-12-26--preserve-intent.md). The owner requested local improvements and authorized independent synthetic trials. No merge, installation into user projects or publication approved.

## Commits in Scope

- 8a6724d added the proposal, tracking and five synthetic cases.
- 8a78543 changed two skill entries, examples and comparison records.

## Acceptance and evidence

The coordinator reviewed both diffs. Planning distinguishes a demonstration from a constraint and preserves local exceptions. Execution keeps mandatory checks, approval and retry boundaries, traces a correction through dependent work and tests whether a constraint still justifies further effort. The new prompts are optional. The other seven packages, all triggers and reference files are unchanged. No source conversations or application data are distributed.

Both installed individually into empty temporary directories and matched the tested copies byte for byte. pnpm check:skills passed. The focused evaluation, installation and package suites passed 25 tests. pnpm verify passed 47 tests with 23 offline fixtures and eight authority cases. The [separate comparisons](../EVALS/2026-12-26--preserve-intent.md) used independent grading of decisions, not independent branch review. Execution tied and some handoffs still omitted the displaced assumption. Do not claim fewer interventions or generalize to long-running work.

## Decision and recovery

Accept as a local candidate. No migration. Before release check actual host discovery and review inherited commits separately. After approval reverse C064, 8a78543 and 8a6724d in order on a feature branch, compare .agents/skills with b337d99 and rerun pnpm verify. Existing user installations are unaffected.

## Owner-approved merge boundary on 2026-12-26

The owner subsequently authorized the local merge, GitHub main update and installed skill refresh. This supersedes the local hold above. T1, no-fast-forward merge from feat/c062-preserve-intent into main at 533bf782c0ada79709032cc6f630efe723376f80. The following exact commits include the earlier perspective, counterexample, verification, historical and simplification investigations. The final record-only commit updates this review, decisions and status.

- 90f7686 docs(planning): design adversarial engineering perspective trials
- 2ac6ca4 test(perspectives): map decisions and establish blind engineering comparisons
- b0d6cb8 test(perspectives): compare decision challenges and withheld maintenance changes
- 4818ea9 docs(review): retain current skills after adversarial comparisons
- ab87ec7 test(architecture): freeze independent counterexample and maintenance criteria
- 9565e39 test(architecture): retain the release after tied decisions and policy edits
- 83df10f docs(architecture): record independent site audit and guide correction
- 04bca8a test(review): add paired executable regressions and policy changes
- 6461081 docs(review): record ceiling and withhold unproven interventions
- 8ba858f test(verification): freeze behavioral and maintenance gates for evolving checks
- db52511 test(verification): expose cheaper edits that lose interaction coverage
- 71f4502 test(verification): measure interaction coverage after policy changes
- 73466b5 test(verification): measure all defined interaction faults and edit costs
- e9d7354 docs(review): preserve verification findings and withhold unqualified guidance
- fcfc8f1 docs(verification): distinguish execution cost from maintenance savings
- 1cd83a4 test(history): authorize isolated replay and freeze decision gates
- 5dd3f32 test(history): record paired defect detection and maintenance costs
- d87b46b docs(review): close historical trials and retain released guidance
- 8f736cb fix(perspectives): keep decision evidence when sharing review questions
- c7f5085 docs(review): record baseline findings and qualification blocker
- 5437f74 docs(research): establish the simplification study and preserve blocked work
- 1ba9c1b docs(research): compare a prompt-only design with recovery and installation guarantees
- 992496b docs(review): record the initial simplification study checkpoint
- 48d5ee7 docs(research): audit decision guidance and freeze resumption comparison
- 021a689 test(research): record resumption and maintenance outcomes across three conditions
- b337d99 docs(review): close simplification research and retain released guidance
- 8a6724d test(intent): cover misleading examples, stale plans and changed authority
- 8a78543 feat(skills): preserve workflow constraints and revisit stale assumptions
- be045c5 docs(review): record decision limits and close local intent changes

Reviewed the cumulative paths and prior review dispositions. Earlier work contributes research, synthetic examples, contributor tooling, tests and records. No historical source projects or raw sessions are included. The sole distributed changes remain the two reviewed entries. Earlier negative results and the blocked verification investigation stand. No setup, dependency or host policy change.

pnpm verify passed on the feature candidate. pnpm audit:high reported one low and two moderate advisories, none high or critical. An isolated local Codex app-server skills/list probe discovered all nine enabled packages. The two installed old entries compare exactly to main. Require clean verification on the merged tree before pushing. Confirm remote equality and installed bytes. If recovery is required, seek approval for a new merge revert on a feature branch, never rewrite upstream, and restore the backed-up entries after checking intervening edits.
