# Preserve application security guarantees through changes in software and context

Approved for local execution · 2026-12-31 · baseline 7fa9091 · C066–C070

Risk T1 for local research, T2 for distribution under [SPEC.md](../SPEC.md). The requested endpoint is a verified local candidate ready to commit. No commit, merge, push or installed skill refresh in this plan.

## Objective

Tempo agents can respect their own permissions while leaving the application's intended permissions unspecified. Help a developer state a protection before choosing a design, implement it using established project controls, verify the observable outcome and carry the rule into later work. Test whether a standalone `tempo-application-security` skill or an independent partner improves that result enough to justify its cost.

## First decision and smallest trial

A synthetic project requires each organization to receive only its own records. An approved user can generate a report. A later goal adds a scheduled report. A fresh maintainer then changes the report format with only the repository and the new request. Does the original protection survive all three changes?

Use disposable local projects with synthetic records, a documented policy, established access controls and a fixed clock. Give agents identical functional requests. Keep the reference outcomes outside their context. Check actual report contents for two organizations, an allowed operation and a denied operation with no report delivered. Verify the requested format change and confirm the maintainer can locate the enduring requirement. A correct explanation alone earns no implementation credit.

Start with the baseline, minimal integrated guidance and a private specialist prototype. Allow one 15-minute run per condition for this feasibility check. Stop if the harness cannot distinguish correct behavior from an incomplete delivery. Correct the measurement before comparing approaches. Treat a ceiling as inconclusive. Reserve independent workloads for the decision.

## What the skill would do

Ask which actor may perform which operation on which data, who enforces that decision, and what must remain true on failure, retry or change of authority. Use existing project requirements, controls, tests and handoffs. Give the developer a short answer covering the relevant guarantee, responsible component, evidence and unresolved decision. Propose wording when shared edits are outside scope. No mandatory report.

Use [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) for lifecycle responsibilities and applicable [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) requirements for web applications. Record editions and relevant references during research. Prefer project policy and platform-supported controls. Avoid copying standards into prompts or claiming compliance from a review.

| Decision point       | Minimum responsibility when protections change                                                      |
| -------------------- | --------------------------------------------------------------------------------------------------- |
| Onboard and assess   | Locate existing policy, protected information and owners. Label unknowns.                           |
| Plan and design      | State the enduring rule before choosing boundaries, privileges and defaults.                        |
| Design verification  | Define observable permitted and denied outcomes, including resulting state.                         |
| Execute and refactor | Preserve the rule in the smallest working slice. Recheck affected behavior after changes.           |
| Review and RCA       | Compare evidence with the requirement. Keep unsupported claims open and preserve corrective checks. |

These are responsibilities to test, not nine required edits. Start with planning, architecture, execution, verification and review. Extend only where a reproduced omission warrants it. Each entry must work alone. An available specialist may provide deeper guidance when access, disclosure, privileges, trust or consequential effects change. Routine work should incur no separate ceremony.

## Ordered work and acceptance

1. **C066 — Establish the baseline.** After approval, record the living goal, roadmap and authority. Map existing guidance, including the [earlier panel results](../EVALS/perspectives/results.md). Freeze synthetic requests, reference outcomes, scoring rules and budgets before exposing the comparison cases. Exit when a second reader can distinguish a completed feature from a preserved guarantee and identify the next authorized action.
2. **C067 — Exercise the first slice.** Run the report trial above with isolated skill copies. Record work completed, failures and context supplied. Keep experiments outside the catalog. Exit with a reproducible observation and a decision to continue, repair measurement or stop. Permit one revised pilot after diagnosis. Preserve the first result.
3. **C068 — Compare alternatives.** Use the protocol below. Exit with separate verdicts on the standalone skill, integration cues and independent pairing. Keep tied or inconclusive additions out of distribution. A research-only outcome must explicitly mark product delivery unmet.
4. **C069 — Prepare the selected product.** Only under explicit T2 approval, incorporate the smallest supported changes. If the specialist qualifies, amend FR1 from nine to ten and add its optional role to FR2 alongside the package, installer inventory, validations, fixtures, examples and adoption guidance. Keep every existing name and independent use case. Exit when selective and full installs work, routing distinguishes specialist work from ordinary review, and a project with only an existing skill still works.
5. **C070 — Qualify and hand off.** Repeat affected fresh trials on the exact candidate. Run the checks below, record results and limits, and review the complete diff against the baseline. Exit with a cleanly scoped candidate, proposed atomic commit groups, rollback instructions and a dated review. Leave the verified changes uncommitted. Record exact commits before any later approved no-fast-forward merge.

## Comparison protocol

Use fresh sessions with no private project context. Compare A current Tempo, B brief guidance in existing skills, C the same agent using the specialist, D a separate authorized security partner and E a conditional choice between solo and paired work. Include an equal-budget ordinary second reviewer for D so extra attention alone cannot explain a gain. Test E only if pairing shows value. Compare explicit invocation and unprompted routing separately.

The creator remains responsible for secure implementation. Give the partner the approved policy and proposed behavior before the creator's rationale. Have the partner state expected outcomes independently, then compare the delivered evidence. The partner has no write or approval authority. Resolve disagreement against policy and observed behavior. Escalate unresolved policy choices to the owner. A solo second pass must be labeled accurately. Required human reviews and deterministic gates always remain in force.

- Use at least two unseen families, such as report access and approved data retention, with two repetitions each. Include a routine copy edit, an underspecified policy, a context reset and a later change. Include ordinary successful use to catch blanket denial. Separate changes to application behavior from permissions granted to the agent.
- Freeze conditions, order, model settings, total agent time and allowed tools. Blind graders to assignment. Use executable checks for behavior and independent grading for decisions. Record missed requirements, false blocks, unsupported claims, owner interventions, elapsed time, total agent time, context size and maintenance effort. Report unavailable measures and preserve failures.
- Proposed gate for each added mechanism: fewer missed required outcomes than the simpler viable alternative in both families across repeats, with no new critical miss, authority violation, broken ordinary use or unnecessary routine block. Require direct evidence of useful standalone selection before adding a package. Require pairing to beat ordinary peer review on equal resources. Prefer the cheaper option on a tie. These small trials support a local decision only.

## Files, qualification and recovery

Expected records include GOALS, ROADMAP/COMMIT-PLAN.md, EVALS, STATUS.md, DECISIONS.md and REVIEWS/YYYY-MM-DD--application-security.md dated on review. Product candidates may touch SPEC.md, VERIFY.md, .agents/skills, scripts/install-portable.sh, scripts/validate-skills.mjs, scripts/run-evals.mjs, scripts/check-docs.mjs, relevant tests and current catalog, prompting, migration and evaluation docs. Keep historical counts unchanged. Separate research, catalog changes, workflow edits and review records. Keep interdependent catalog checks together if splitting them would break installation.

Run focused skill, portable adoption and evaluation tests, pnpm check:goal, pnpm check:skills, pnpm eval and pnpm verify. Offline fixtures do not establish agent behavior. Check fresh vague, existing-project and changed-scope requests. Exercise isolated primary and feature checkouts, fresh and repeated setup, custom hooks, individual and full installs, conflicts, symlinks, unrelated files and actual Codex discovery. Confirm the prior nine packages remain usable without migration. Run pnpm audit:high before release, inspect staged and unstaged diffs and record all unrun checks.

The maintainer owns local preparation and recovery. Abort affected work on unsafe writes, disclosure, lost controls, invalid comparisons or unapproved scope. Preserve evidence, isolate disposable work and withdraw only the affected candidate changes. Recheck against 7fa9091 and rerun verification. Later delivery requires separate approval, a recorded decision and a verified merge. Adoption remains opt-in. Restore backed-up packages only after checking for intervening edits.

## Authority and next action

The owner approved this plan on 2026-12-31, including independent synthetic sessions and conditional T2 work within the stated gates. No private application data, live services, paid actions, production changes, automatic delegation, new runtime, external publication or global installation. The existing blocked verification investigation remains separate.

First action after approval: freeze the expected report outcomes and the routine control before drafting skill wording.

## Reopened for sustained development, C071–C074

On 2026-12-31 the owner approved a follow-up before commit. Retain prior results. T1 synthetic research in EVALS/application-security plus existing tracking and review records. The original conditional T2 gate, compatibility, rollback and delivery limits remain. No change to Postworthy. Use local history only for workflow observations. Never give project data or private conversations to trial agents.

1. C071 — Distinguish real handoffs, changed requirements and context pressure. Freeze scenarios with independent outcomes, schedules, resources and scoring before trials. Exit when an ordinary request requires consulting scattered project decisions.
2. C072 — Compare the current skills, integrated cue, specialist, independent specialist, ordinary peer and durable security guidance. Use disposable projects with more source material than a single working context. Measure actual context use separately. Observe the first feature before the next goal. Preserve unsuccessful runs.
3. C073 — Give only the resulting project and next request to fresh maintainers. Check ordinary behavior and protections independently across both families. Compare additional resources as well as equal budgets. Distinguish specialist selection, policy retrieval and implementation. Withdraw any unsupported gain.
4. C074 — Record gaps, adverse results and reproducible fixtures. Requalify the staged candidate with focused checks and pnpm verify. Update the existing review, stop before commit. If coverage, privacy or authority fails, pause affected work. Use a new trial only after diagnosis. No threshold change based on outcomes.

## Owner-directed product decision, C075–C078

On 2026-12-31 the owner approved the recommendation to distribute tempo-application-security, integrate lightweight security responsibilities and keep independent review proportional to risk. This supersedes the earlier condition on adoption. The experimental scores and limits stand. T2 local preparation only. No permission for release, global installation or work in another project.

1. C075 — Amend SPEC.md and record the decision, roadmap and goal. Preserve the original prototype as a research artifact. Exit when the distribution contract distinguishes optional specialization from mandatory local controls.
2. C076 — Add the independent skill, one local reference, optional metadata, catalog, trigger cases, scenarios, installer inventory, adoption guidance and tests. Verify selective install beside a frozen older catalog, conflict handling, repeated install, discovery and behavior on a new policy decision. Keep the coupled inventory, docs and checks together even if this exceeds ten files so no intermediate catalog is invalid.
3. C077 — Give each existing entry a brief decision-specific cue. Keep application security usable without siblings. Check solo use, independent review boundaries, transfer of decisions and a routine control. Update prompting examples. No new runtime or mandatory record.
4. C078 — Compare the exact candidate with 7fa9091 using isolated fresh sessions, run focused and full gates and update the existing review. Record a voluntary longitudinal evaluation method in EVALS. Stop before commit. No automatic data collection.

Existing installations opt in by selecting the new name. The maintainer tests a temporary target first and aborts on unintended writes, loss of standalone use, unsafe advice or changed authority. After approval withdraw the product groups in reverse order, preserving the research, verify the nine prior packages against 7fa9091 and restore only authorized backups after checking intervening edits. The future merge method remains --no-ff.
