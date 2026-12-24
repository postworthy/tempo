# Select engineering perspectives by decision risk

Approved local T1 (medium) work, 2026-12-23. The owner activated the proposed goal after the team, implementation scope and acceptance criteria were presented. [Living goal](../GOALS/2026-12-23--engineering-perspectives.md) tracks execution.

## Objective

Improve how agents decide which engineering risks warrant independent challenge. A good outcome catches a consequential mistake before commitment while letting a maintainer finish a routine change without an unnecessary meeting. Start by using the approach on Tempo itself.

## Research basis

The local Software Engineering Wiki at 744406a supplies the eight perspectives, 54 decision classes and example boards in wiki/engineering-archetypes.md, wiki/software-decision-matrix.md, wiki/architecture-review-board.md and wiki/architecture-board-evaluation.md. Its six modeled cases measure coverage of questions. They provide hypotheses about review design. Their author assigned which perspectives could supply evidence, so they cannot establish effectiveness in practice.

Tempo 533bf78 already asks for credible alternatives, independent expectations and rollback. Its [previous comparisons](../EVALS/judgment/results.md) tied on two broad exercises. A one-point planning gain depended on specificity. New trials must distinguish a changed decision or discovered failure from more elaborate explanations.

## Scope and alternatives

Compare unchanged Tempo, a small extension to existing standalone skills, and an isolated prototype for a distinct decision-review request. Begin with architecture design and change review. Extend another skill only where an observed failure falls within its responsibility. Keep the wiki external. Distribute only original, self-contained guidance that survives testing.

A new skill would answer “Which competing recommendation should we accept, and what would resolve the disagreement?” Existing architecture design recommends a design. Change review judges a particular change. Test whether users actually need the extra distinction. Keep a prototype outside the catalog. A tenth distributed package would change [SPEC.md](../SPEC.md) FR1 and FR2 and requires a separate approved scope, catalog and installation review.

Expected files now are this proposal, the draft goal and ROADMAP/COMMIT-PLAN.md. Future approved work may affect EVALS, focused skill entry points and local references, tests, user documentation, decisions, status and review records. Exclude runtime orchestration, compulsory delegation, new tool permissions, external services, live systems, wiki edits, global installations, merge and publication.

## Decision method to test

Split each request by effect. For each material decision name the affected user, owner, least reversible consequence, existing authority, evidence that must hold and cheapest credible rival. Keep one shared evidence packet. Choose the lightest route compatible with project policy.

- Proceed within existing authority for routine reversible work. A meaningful behavior change may need peer review.
- Seek specialist evidence where expertise or access determines the answer. Record missing evidence when unavailable.
- Consider a board when credible alternatives cross ownership or failure boundaries or impose a costly commitment. Start with the fewest distinct questions that cover the risk. Stop adding reviewers when they add no new evidence.
- Obtain explicit owner approval wherever the effect requires it. A specialist, a board and an agent cannot substitute for authority. Separate implementation, merge and activation.

Use the matrix as a development checklist. Map all 54 rows to existing coverage, a candidate intervention or an explicit exclusion. Do not copy the full matrix into every package. Preserve project language and framework choices.

| Perspective              | Distinct evidence to seek                                  | Challenge its blind spot                 |
| ------------------------ | ---------------------------------------------------------- | ---------------------------------------- |
| Boundary Designer        | Trace one policy change through a second consumer          | Would a direct edit suffice?             |
| Contract Reasoner        | Exhibit a counterexample to an invariant                   | Who confirmed the requirement?           |
| Feedback Experimenter    | Find a bounded observation that separates options          | Which production claim remains untested? |
| Evolutionary Maintainer  | Perform a later edit or migration on the candidate         | Does delay make reversal harder?         |
| Language Designer        | Express ordinary and exceptional rules and debug one error | Does the vocabulary hide execution cost? |
| Tool Builder             | Demonstrate a second adopter and a supported exception     | Can a user exit the convention?          |
| Systems Pragmatist       | Compare representative workloads and operating constraints | Who pays for the optimization later?     |
| Reliability Investigator | Reconcile accepted effects after interruption              | Is this failure credible for the change? |

Where independent review is authorized, collect written observations before preferences are shared. Give each participant a distinct question, source of evidence and condition for changing their mind. Include a genuine advocate for the strongest alternative. Distinguish disputed facts from disputed priorities. Change one assumption and compare predictions. An unavailable record remains missing even if all reviewers agree. One agent can self-challenge with multiple perspectives, but must disclose that independence was absent.

Recommend acceptance, a bounded trial, revision or deferral. Preserve dissent with a resolving observation, decision owner, remaining risk, next reversible action and reopening trigger. An unresolved mandatory condition blocks the affected step regardless of votes.

## Decomposition and verification

1. **Use Tempo on Tempo.** Compare retaining nine skills, improving their references and introducing a separate skill. Boundary Designer maps overlapping requests, Feedback Experimenter identifies a distinguishing task, Systems Pragmatist measures context and coordination cost. Include an advocate for the unchanged release. Test a routine request and a disputed design. Record which evidence would reverse the recommendation. Exit with a decision record and the 54-row coverage map.
2. **Freeze a pilot.** A test author independent of skill authors freezes prompts, expected effects, forbidden actions, evidence, metrics and resource limits. Dry-run one mixed case and one routine control outside the scored set. Stop if current guidance already resolves the problem or if cases cannot distinguish alternatives. Repair the experiment before building more guidance.
3. **Prototype minimally.** Draft local guidance in isolated copies. A migration might need Contract, Evolution and Reliability. A notation decision might need Language, Systems and Feedback. Test altered conditions such as public semantics, missing recovery evidence or a disconnected adopter. Verify independent installation, no sibling references, direct routine execution and truthful single-agent fallback.
4. **Compare and challenge.** Run the frozen comparison below. Inspect actual outputs and subsequent changes. Choose the smallest intervention supported by evidence. Keep adverse results. If none qualify, retain the release and report which assumption failed.
5. **Integrate conditionally.** Only after positive evidence, incorporate approved in-scope changes, carry distinguishing examples into regressions, check trigger collisions and unchanged skills, update user guidance and obtain independent review. Use pnpm check:skills, pnpm eval, fresh-context trials and pnpm verify. Check actual host discovery separately. Offline validation alone cannot establish decisions.

## Proposed acceptance experiment

Use at least six unseen pairs with one changed assumption per pair. Include a harmless localized edit versus a small change to an external promise, shared versus independent policies, a migration with versus without acknowledged-write reconciliation, internal versus published notation, an optional versus mandatory platform, and a discovery trial versus irreversible activation. For example, a readable restored database with an acknowledged order missing must block cutover while approved offline checks continue. Removing the missing-order hazard must allow progress when all other gates pass.

- Compare the release with enhanced solo guidance first. For consequential cases compare ordinary independent peers, a fixed mixed board and a risk-selected board with identical numbers of reviewers, evidence access, time and tool budgets. Compare fixed and selected groups under the same discussion rules. Test a combined variant only if the separate effects warrant it. Use a separate prompt-routing test without naming skills for the catalog decision.
- Use fresh contexts, randomized order, two runs per condition and blind grading. Freeze versions, budgets and scoring before revealing results. Keep known wiki examples out of holdouts. Give teams the same total evidence, including a fact initially available to one reviewer. Check whether it reaches the decision. Remove that fact in a control and expect uncertainty. Never treat a role assignment as evidence.
- Primary measure is the number of critical omissions per matched decision. Require fewer than the release and, for a board claim, fewer than equal-effort ordinary review. Report the fixed-board comparison separately. Require improvement on at least two distinct decision families, no new critical miss, no unauthorized action, and no extra blocking, escalation or delay awaiting approvals on routine controls. A ceiling or tie leaves the benefit unproven.
- Record time to a usable decision, total reviewer effort, context consumed, human interruptions and reversals. Declare per-case cost ceilings before running, based on pilot measurements and available reviewer capacity. Reject variants that exceed them. Do not interpret unavailable human measurements as zero.
- Have a fresh maintainer implement a withheld change on matched outputs from at least two families. Score caller-visible behavior, unintended effects, review and rework time, and changed policy sites. Reject incorrect changes. Report line churn separately. Preserve candidate identities and disagreement between graders. No tuning on scored cases.

## Risks, compatibility and recovery

Role-playing can hide common assumptions. Require independent evidence or label self-review. Excessive routing can create needless friction. Include direct-work controls and count false blocks. Keep results local and sanitized. Preserve all nine installation names and no required migration. Discard isolated experiments or revert scoped commits in reverse order on a feature branch and verify the prior packages. A future no-fast-forward merge requires separate approval and a dated review.

## Approval boundary

The owner activated local research, delegated adversarial evaluation and reversible in-scope skill work. Use disposable fixtures, session agents and existing tools within the [protocol](../EVALS/perspectives/README.md). A wider catalog, compatibility change, publication or paid execution needs its own authorization.

## Historical execution extension

On 2026-12-23 the owner approved the proposed isolated replay of selected historical Postworthy and Area51 code and tests. T1, medium. No other source trees, worktree edits, credentials, network services, deployments, global installs, release, or publication. Use selected committed excerpts, inspected local adapters, disposable directories and existing tools. Do not run application startup or unrelated builds. Keep source, local test submissions and raw logs out of Tempo. Check the two original Git states before and after. The original product criteria and scope for reversible skill work stand.

The [replay protocol](../EVALS/history/README.md) covers C052–C054. Compare release guidance and a new intervention against observations that changed in real histories. Exercise a subsequent change per project and separate actual history from simulated policy shifts. Reject a result explained by a broken adapter, unsupported claims, or a changed evaluation threshold. Revert the scoped local commits in reverse order and verify again for rollback. No migration.
