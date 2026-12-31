# DECISIONS - Tempo

Record durable decisions and why they were made.

Format:
`YYYY-MM-DD - Title - Decision - Rationale - Consequences`

## 2026-02-12 - Constitutional Governance Baseline

Decision:
Adopt `CONSTITUTION.md` as the highest-precedence governance document for this repository.

Rationale:
Human + AI collaboration needs explicit, enforceable process controls to keep delivery reliable and reversible.

Consequences:
All workflow/process docs must align with `CONSTITUTION.md`; conflicts resolve in favor of the constitution.

## 2026-02-12 - Canonical Verification Gate

Decision:
Use `pnpm verify` as the single required pre-merge verification command.

Rationale:
A single canonical gate reduces ambiguity and ensures consistent local + CI health checks.

Consequences:
No merge to `main` without a passing `pnpm verify`; fast checks are optional but not sufficient.

## 2026-02-12 - Public Template Toolchain Baseline

Decision:
Standardize on Node.js 20+, pnpm 9, TypeScript, ESLint (flat config), Prettier, and Vitest for template baseline execution.

Rationale:
These tools are widely adopted, lightweight for fresh projects, and provide meaningful verification from day one.

Consequences:
Template consumers inherit this baseline and can tighten or replace it later through explicit proposal-driven changes.

## 2026-02-12 - Hosted CI as Optional Verification Surface

Decision:
Use a hosted CI workflow that runs `pnpm install` and `pnpm verify` as an optional review surface.

Rationale:
Hosted automation provides additional signal, but local-first governance should not depend on external platforms.

Consequences:
Hosted CI may aid confidence; authoritative merge readiness remains in local Change Review evidence.

## 2026-02-12 - Mandatory First-Run Intake for Novice Projects

Decision:
Require assistants to complete an intake interview and fill `PROJECT-BRIEF.md` before non-trivial implementation when using this template.

Rationale:
Novices need a predictable, low-friction start that captures intent before code is generated.

Consequences:
`BOOTSTRAP.md` and `PROJECT-BRIEF.md` become first-run mandatory artifacts; assistants must prompt users instead of assuming scope.

## 2026-02-13 - Discovery-First Ideation During Bootstrap

Decision:
Require assistants to run a short discovery/rubberduck phase with clarifying questions and scoped option trade-offs before finalizing the project brief.

Rationale:
Early idea expansion reduces ambiguity, improves spec quality, and helps novice users articulate a buildable v1 scope.

Consequences:
Bootstrap now includes minimum clarifying-question expectations, explicit assumption handling, and additional brief structure for alternatives, assumptions, and unknowns.

## 2026-02-13 - Decomposition Gate Before Implementation

Decision:
Require decomposition planning for T1/T2/T3 work before implementation, including ordered work units with per-unit verification notes and exit criteria.

Rationale:
Decomposition improves reviewability, reduces big-bang changes, and makes progress measurable for human + AI collaboration.

Consequences:
Definition of Ready now includes decomposition approval; proposal template and governance checks enforce decomposition artifacts.

## 2026-02-13 - Local-First Review Boundary and Review Records

Decision:
Define Change Review as local-first and require Review Records at `REVIEWS/YYYY-MM-DD--short-title.md` for non-trivial merges into `main`.

Rationale:
Local-first governance must be executable without hosted platforms while preserving auditable review evidence.

Consequences:
Hosted external review surfaces are optional only; remotes/push/publish actions require explicit approval and `DECISIONS.md` recording.

## 2026-02-13 - Canonical Bootstrap for Non-Git Toolchain Provisioning

Decision:
Require a canonical local bootstrap command (`./bootstrap`) and a repo-already-cloned onboarding guide (`GETTING_STARTED.md`) to provision non-git tooling safely.

Rationale:
Non-developer users need a deterministic setup path that does not assume preinstalled runtimes or package managers.

Consequences:
Bootstrap now validates tooling, provides safe install paths or explicit instructions, and aligns with canonical verification without managing `git` acquisition.

## 2026-02-13 - Template History Separation from Active Project Records

Decision:
Move template-development governance records into `TEMPLATE_HISTORY/` and keep active project record folders clean by default for fresh clones.

Rationale:
Users starting new projects should inherit process templates, not historical project-specific records.

Consequences:
Fresh-template mode enforces template-only live record folders while `PROJECT-BRIEF.md` remains unfilled; `./bootstrap --init-project` provides a one-time baseline reset with backups.

## 2026-03-04 - Git Policy Enforcement Baseline

Decision:
Adopt mandatory git preflight, branch naming, commit trailer, and local hook enforcement (`.githooks`) with `pnpm check:git-policy` integrated into canonical verification.

Rationale:
Instruction-only controls degrade under long context windows. Lightweight executable guardrails reduce drift and keep git history conformant.

Consequences:
Bootstrap now configures repository-local hooks; local development is blocked on direct-to-main commits, non-conventional commit messages, and missing roadmap/proposal trailers.

## 2026-03-04 - Dual-Mode Onboarding for Existing Repositories

Decision:
Support onboarding in two modes: `greenfield` for new projects and `adopt-existing` for repositories with existing implementation, including a repository intake scan before discovery questions in adopt-existing mode.

Rationale:
Tempo should remain focused on startup projects while being deployable into active repositories where standard blank-slate intake questions are inefficient and miss context available from code.

Consequences:
Bootstrap now supports mode selection/auto-detection and intake scan execution; onboarding artifacts include inferred-vs-confirmed project context and emphasize delta questions over generic startup prompts in existing codebases.

## 2026-03-06 - Canonical Prompt Contract for Prompt-Facing Docs

Decision:
Add `PROMPTING.md` as the canonical prompt-design document for reusable output contracts, stop conditions, scoped task updates, and lightweight prompt review.

Rationale:
Governance-heavy docs improve safety and process control, but assistants also need prompt-native structure to behave consistently across different hosts and model versions.

Consequences:
Starter prompts, onboarding docs, and adapter docs should reference `PROMPTING.md`; prompt-facing documentation changes should include a lightweight manual prompt review.

## 2026-07-24 - Skills and Goal-Native Modernization Direction

Decision:
Modernize Tempo around a concise repository kernel, focused open-format Agent Skills, a canonical living goal artifact, deterministic enforcement, and evidence-based evaluations.

Rationale:
Current agent hosts can progressively load reusable procedures and continue persistent goals. Tempo's large always-read instruction stack and duplicated execution state prevent those capabilities from delivering their full value.

Consequences:
Always-applicable policy will remain in `AGENTS.md`; reusable procedures will move to skills; active execution state will have one canonical owner; broad governance changes require a separate T2 proposal and constitutional amendment process.

## 2026-07-24 - Preserve One-Command Batteries-Included Setup

Decision:
Keep `./bootstrap` as Tempo's canonical in-repository setup command and preserve the default TypeScript starter profile while separating portable governance and skills from that profile.

Rationale:
Tempo's primary user should not need to assemble an agent environment or become a software engineer before starting, while existing non-Node repositories should not inherit an unrelated application stack.

Consequences:
Greenfield setup remains opinionated and batteries included; adopt-existing setup must be stack-neutral; clean primary-branch bootstrap and repeated setup become release acceptance criteria.
Plain `./bootstrap` is the deterministic contributor verification path;
new-project users run explicit `./bootstrap --init-project`, which creates a
recoverable backup before retiring Tempo's active development records.

## 2026-07-24 - Focused Skill Bundle Instead of Monolithic Skill

Decision:
Provide separate skills for onboarding, goal planning, goal execution, review, and RCA, with optional host-specific plugin metadata layered on top.

Rationale:
Focused skills trigger more accurately, use progressive disclosure, and avoid loading irrelevant workflow instructions.

Consequences:
Each skill requires independent validation and trigger evals; open-format `SKILL.md` content is canonical; public plugin publication is deferred until the repo-local bundle is proven.

## 2026-07-24 - Separate Verification from Mutation-Time Branch Enforcement

Decision:
Allow canonical read-only verification on a clean primary branch while retaining feature-branch enforcement at active-development preflight and commit-hook boundaries.

Rationale:
Bootstrap and verification must succeed for a newly cloned public starter on `main`, but that does not authorize development commits there.

Consequences:
`pnpm check:git-policy` permits `main` for repository verification; its `--require-feature-branch` mode and the pre-commit hook reject active development or direct commits on `main`.

## 2026-07-24 - Constitution 2.1 Living Goals and Bounded Authority

Decision:
Approve Constitution 2.1, recognizing one repository-native Living Goal as the canonical active execution state and permitting approved, reversible T0/T1 work within a recorded Authority Envelope to continue without repeated confirmation.

Rationale:
Long-running agents need durable resumption state and enough bounded authority to complete approved routine work, while meaningful safety and product boundaries remain human-controlled.

Consequences:
`GOALS/*` becomes authoritative for active execution state. Explicit approval remains mandatory for scope expansion, destructive or irreversible work, remote/publication actions, production effects, unclear security/privacy impact, compatibility breaks, and all T2/T3 implementation.

## 2026-07-24 - Concise Repository Kernel

Decision:
Limit `AGENTS.md` to always-applicable invariants, authority boundaries, task routing, preflight, the core work loop, and completion/recovery rules.

Rationale:
Loading every conditional procedure for every task wastes context and makes durable instructions harder to follow. The Constitution 2.1 responsibility map provides authoritative destinations for procedural detail.

Consequences:
Onboarding, prompting, proposals, reviews, RCA, and active-goal procedures are loaded when relevant rather than duplicated in the repository kernel. A deterministic check enforces the 120-line limit.

## 2026-07-24 - Canonical Focused Skill Bundle

Decision:
Ship `tempo-onboard-project`, `tempo-plan-goal`, `tempo-execute-goal`, `tempo-review-change`, and `tempo-perform-rca` as Tempo's canonical repo-local skill bundle.

Rationale:
These boundaries match distinct lifecycle intents, produce precise trigger descriptions, and let agents load only the procedure needed for the current task.

Consequences:
Skills live under `.agents/skills/`, canonical frontmatter uses only `name` and `description`, host interface metadata remains optional, and deterministic validation enforces direct references and positive/ambiguous/negative trigger coverage.

## 2026-07-24 - Target-Based Portable Adoption

Decision:
Use `./bootstrap --mode adopt-existing --target <repo> --verify-command <command>` as the stack-neutral adoption form while retaining default `./bootstrap` for the batteries-included starter.

Rationale:
One public entry point is easier for novice users, but an existing repository must not inherit Tempo's Node/TypeScript application profile or have its files overwritten.

Consequences:
Target adoption runs before Node/pnpm checks, installs a portable Constitution/kernel/goals/skills profile, backs up and marks existing `AGENTS.md`, records the target verification command as data, refuses conflicts, and remains idempotent.
Every managed path component must be a real directory rather than a symlink, and
known conflicts must be rejected during preflight before target mutation.

## 2026-07-24 - Audited Development Toolchain Floor

Decision:
Require Node.js 20.19 or later, upgrade the verification stack to current
compatible ESLint 10, Vitest 4, TypeScript ESLint 8, and related tools, and pin
patched transitive versions when upstream dependency ranges otherwise resolve a
known-vulnerable release.

Rationale:
Every greenfield Tempo user installs and executes the development toolchain.
High and critical advisories in that graph are therefore release blockers even
though Tempo has no runtime production dependencies.

Consequences:
`.nvmrc`, package engines, bootstrap validation, hosted verification, and
documentation use Node 20.19 as the minimum. Public release review runs
`pnpm audit:high`; the network-backed audit remains separate from the offline
canonical verification gate.

## 2026-07-24 - Initialized Project as a Distribution Boundary

Decision:
Treat `./bootstrap --init-project` as the explicit conversion from Tempo's
auditable source repository into a fresh user project. Reset project-owned
contracts and decisions, archive Tempo-specific execution and release state,
retain reusable capabilities, and preserve explicitly quarantined
`TEMPLATE_HISTORY/`.

Rationale:
Tempo maintainers need source history and evidence, while novice users must not
inherit active decisions or plans that appear to govern an unrelated product.

Consequences:
`INITIALIZATION-POLICY.json` defines the behavior, initialization creates one
recoverable ignored backup, and canonical verification rejects residual
Tempo-development state in an unfilled project.

## 2026-07-24 - Approve Modernization Merge and GitHub Publication

Decision:
The Human Partner explicitly approved merging
`docs/c012-tempo-modernization-goal` into `main` with `--no-ff`, then pushing
`main` to `origin`.

Rationale:
The final production-readiness review found no blocking issue. Exact
minimum-runtime, merge, bootstrap, initialization, portable adoption,
security/artifact, and dependency gates passed.

Consequences:
Execute one local no-fast-forward merge and one push of `main` to `origin`.
This approval does not authorize tags, releases, deployments, other branches,
remotes, or later publication actions. Verify merged `main` before pushing and
confirm the remote ref afterward.

## 2026-12-23 - Skills are the distribution unit

The owner explicitly approved a skills-only product, an adversarial team and local implementation. Constitution 2.2 clarifies that repository governance covers maintainers. Supersede prior product decisions requiring a starter, portable governance installation or universal goal syntax. Prior revisions retain those interfaces. New packages carry their own procedures and respect receiving project policies.

Both field studies documented sequencing interventions, late discovery of duplicated responsibilities and stale handoffs. Add design and assessment capabilities. Keep coordination and progress checks inside execution until independent demand justifies another trigger. Compare decisions on synthetic tasks, with no source project data distributed.

## 2026-12-23 - Owner release decision boundary

The owner requested a green light for their own merge and upstream push. The independent technical review and coordinator recommend the no-fast-forward merge of the reviewed redesign into main and ordinary push of verified main to origin under the [release procedure](REVIEWS/2026-12-23--release-readiness.md). The owner retains the go/no-go decision. Only set TEMPO_PUSH_APPROVED=1 on the single push command after explicit owner approval, a matching tree, passing gates and an unchanged upstream. This record authorizes no automated remote action. Retain the earlier release for rollback.

## 2026-12-23 - Owner approved merge and upstream push

After the independent review and release recommendation, the owner instructed the agent to “merge and push upstream”. This supersedes the earlier execution hold for this release only. Merge reviewed tip `8e3eb4b` plus this approval record and the corresponding review update into `main` with a merge commit. Push verified `main` to `origin/main` from base `ec572a5` without force. No other refs or publication actions are authorized.

2026-12-23 - Contextual engineering judgment - Retain nine independent skills. Put discovery and experiment decisions in existing skills and conditional examples in package references. This keeps direct work available and avoids a required research service or workflow. Test the impact on a fresh maintainer alongside first-pass correctness.

## 2026-12-23 - Owner approval for contextual judgment merge and push

After receiving the evaluation limits and recommendation to hold, the owner explicitly directed “i want you to merge and push this upstream”. This authorizes the reviewed 41dcda8 changes plus these approval records on feat/c032-contextual-judgment to merge with --no-ff into main at 82a2dad and an ordinary push of verified main to origin/main only. The owner decision leaves the recorded trial results unchanged.

## 2026-12-23 - Retain the release after targeted challenge trials

Keep the nine skills at 533bf78. The [comparisons](EVALS/perspectives/results.md) failed to demonstrate a safe replicated improvement. A separate trigger attracted disputes but has no demonstrated decision advantage. Selected reviewers tied fixed reviewers. Preserve the [eight perspectives](EVALS/perspectives/challenge.md) as optional contributor questions. No additional installation, approval or delegation step. Reconsider when fresh cases show fewer consequential mistakes across families and correct, cheaper subsequent policy changes under equal effort. No merge or push authority follows.

## 2026-12-23 - Counterexamples and adoption limits

Keep architecture and review unchanged. The new [architecture comparison](EVALS/counterexamples/results.md) tied on all decisions and policy sites. The [runnable review](EVALS/paired-probes/README.md#feasibility-result) reached its ceiling in both baseline runs. No claim about the unrun treatment. Before another variant, establish an observable release shortfall on unseen work. Use history to challenge predictions about which consumers must change. Keep previous cases for regression only.

## 2026-12-23 - Keep verification design unchanged

The [frozen verification revision](EVALS/evolving-checks/guide.md) reduced the cost of changing tests for evolving policy in controlled exercises. Initial detection tied and later detection improved in one family. The [observations](EVALS/evolving-checks/results.md) do not support the required decision-quality gain. Retain the nine packages at 533bf78. Do not extend sampling to overturn this result. A proposed next step would run selected historical source and tests on isolated temporary copies. That expansion beyond reading snapshots and running synthetic fixtures needs owner approval. Never modify the original projects or use their secrets or external services.

## 2026-12-23 - Owner permits isolated historical testing

The owner answered “i agree you can proceed” to isolated historical testing of Postworthy and Area51. This resolves the previous hold for that specific work. Use temporary copies of selected source and tests, without changing either original, using credentials, contacting external services or publishing. No product acceptance follows from this authorization.

## 2026-12-23 - Close historical verification trials

Retain 533bf78 guidance. In the [historical comparison](EVALS/history/results.md) no release suite missed a scored obligation. One release diagnostic depended on private state, excluding its pair. Increased Postworthy edits accompanied additional coverage. Only one eligible Area51 pair showed cheaper policy changes. Do not infer a general gain in judgment, defect detection or maintainability. See the [review](REVIEWS/2026-12-23--historical-replay.md) for reopening conditions.

## 2026-12-25 - Separate simplification research from product qualification

The owner requested a tracked simplification study. Mark evolving checks blocked because its next step requires new independent evidence. Preserve unmet criteria and closed trials. The [new study](GOALS/2026-12-25--simplification-study.md) compares designs before selecting experiments. It grants no product or publication authority.

## 2026-12-25 - Retain distributed guidance after the subtraction pilot

The [resumption comparison](EVALS/simplification/results.md) tied through later maintenance, including the no-guide control. Keep the 533bf78 packages and conditional guidance. Remove the duplicated current action from the contributor roadmap by directing readers to goal status. Preserve the blocked predecessor. The [local review](REVIEWS/2026-12-25--simplification-study.md#c061-final-local-research-decision) records recovery and reopening conditions. No product migration.

## 2026-12-26 - Preserve intent in existing planning and execution skills

Keep the changes local to the two decision points where an example can become scope or an outdated assumption can keep work going. Preserve approval, privacy and required checks. The [comparison](EVALS/2026-12-26--preserve-intent.md) found one rubric gain with tied independent cases and outstanding omissions. Accept the added 93 entry words across two packages for explicit guidance requested by the owner. No performance claim or release decision.

## 2026-12-26 - Owner authorizes main, GitHub and local skills

After receiving the trial limitations the owner explicitly requested the merge to main, GitHub push and local availability. Supersede the earlier publication holds for this delivery only. Merge feat/c062-preserve-intent including the reviewed ancestry and this record into main with --no-ff from 533bf78. Push only verified main to postworthy/tempo on GitHub without force. Back up the two matching prior local entries and update them in the existing Codex skill directory. No tags, separate releases or other repositories.

## 2026-12-31 - Keep enduring rules separate from permission to act

Prepare C065 locally. Planning checks surviving decisions and the full cost of a workflow. Architecture tests competing transitions. Execution replaces stale instructions and proposes wording when shared edits lack approval. Review distinguishes a completed milestone from a wider promise. These changes add 126 words across four entries and no workflow, required artifact or delegation step. The [trial](EVALS/2026-12-31--cross-goal-intent.md) supports a concrete planning clarification and exposed a permission ambiguity. Retain the tied guidance as explicit decision cues, with no claim of better performance. Reconsider the added text if fresh comparisons show extra ceremony or loss of scope control.

## 2026-12-31 - Deliver C065 to GitHub and local Codex

The owner approved committing, pushing upstream and updating local skills after reviewing the wording. This supersedes the preparation boundary for C065 only. Merge the reviewed feature branch into main with --no-ff. Verify main and push only main to postworthy/tempo without force. Back up the four unchanged baseline entries before refreshing them from verified main. Preserve other installed files. No tags or other repositories.

## 2026-12-31 - Keep application security guidance experimental

The owner approved the [conditional plan](PROPOSALS/2026-12-31--application-security.md) through local preparation. The [comparison](EVALS/application-security/README.md) found identical final report implementations and full baseline scores on both decision families. A specialist was discoverable but offered no measured improvement over existing guidance. Keep the prototype and reusable checks outside distribution. Preserve the nine standalone skills, existing controls and optional collaboration. Revisit if fresh evidence shows a consequential omission under more realistic maintenance conditions.

## 2026-12-31 - Separate attention from access to decisions

The owner challenged the initial ceiling. Reopened the comparison through C074. All six approaches preserved the sampled outcomes across successive goals. Those agents used small working sets. A separate full review reached over 90% input occupancy and compacted in both sessions. The current and specialist-assisted implementations both passed afterward. See the [results and limits](EVALS/application-security/continuity/README.md).

Retain the nine packages and prototype. The experiments do not qualify a new skill, mandatory pairing or a claim that sustained security review is unnecessary. The clearest distinction was between recovering implemented behavior and recovering the owner's intent. Before adding instructions, test whether a successor can find the applicable decision after a real transfer using the existing execution guidance. Preserve write authority and private records.

## 2026-12-31 - Offer application security as an independent responsibility

After reviewing the evidence limits, the owner chose an optional tenth skill and small integrated cues. This supersedes the previous catalog hold for local preparation. The reason is to give developers a dedicated way to establish and preserve application protections even when a feature request omits them. The trials do not demonstrate superior security. The owner retains control of policy, delegation and delivery. Keep reviewing the effect on real maintenance under the [product plan](PROPOSALS/2026-12-31--application-security.md).

## 2026-12-31 - Deliver the application security skill

The owner authorized committing and pushing the application security work and updating local skills. Include the supporting C066–C074 studies and C075–C078 product changes in one reviewed merge from feat/c066-application-security. Push only verified main to postworthy/tempo without force. Preserve the nine original local packages in a backup, refresh them and install tempo-application-security. Defer model comparisons.

## 2026-12-31 - Publish the model studies and guidance refinements

The owner requested delivery to GitHub. Merge the reviewed C079–C086 work from test/c079-model-pilot into main with a merge commit. Push only verified main to postworthy/tempo without force. This delivery leaves user-installed skills unchanged.
