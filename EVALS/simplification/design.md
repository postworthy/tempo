# What would we build today?

Keep independent, locally usable guidance. Test whether one short example and a compact handoff can replace some procedural text. Keep the installer available. Copying a prompt solves a different problem from safely updating several packages.

## Independent proposal before comparison

A fresh session agent received the purpose, audience, portability and permission constraints, plus past failures involving stale handoffs, split ownership, false success and uncertain paid effects. It saw repository instructions but no implementation files or prior discussion. No tools were used. This isolates implementation exposure only. The brief itself selected which lessons to emphasize.

The designer proposed individually copyable prompts for planning, checking and resumption, a worked example that fails a plausible check, and one short note in an existing project location. Record outcome, constraints, permission limits, rollback and evidence per criterion. Update when a decision changes or work stops. Omit a central policy, installer, synchronization, automatic retries and routine second opinions.

For an interrupted paid job, preserve a safe reference and the unknown result. Inspect existing receipts only when authorized. Do not repeat the job. Continue safe local duplicate and declined-payment checks. Reconcile the note against the request and current instructions because the note can omit a constraint.

The designer predicted at least 25% fewer duplicate actions and unsupported completions versus freeform handoffs over 30 pairs, with at most 10% higher median time. This is untested. Freeform handoffs are a weak comparator for Tempo and a zero-error baseline would make the relative target meaningless.

## Trace 1 — Which work can resume?

At c7f5085 the [goal](../../GOALS/2026-12-23--evolving-checks.md) was active. Its proposal permitted bounded comparisons. The later [review](../../REVIEWS/2026-12-23--historical-replay.md) closed historical trials. AC1 lacked a replicated gain and AC3 depended on it. AC2 concerned simulated work. Completing the experiments did not complete the product objective. Earlier execution approval did not authorize another sample.

Observed before C057, node scripts/validate-goal.mjs passed and printed an active goal with a blocked next step. The [validator](../../scripts/validate-goal.mjs) selects by status and counts bullets. It cannot establish that an action is authorized. Changing only the label to blocked would remove the goal from active selection. Its reopening condition must remain findable.

C057 marked the old goal blocked, preserved its criteria and routed current work to a separate study. pnpm check:goal selected that study. The new owner request changed which work to pursue. It supplied no new evidence for the old goal.

A compact handoff should let a reader answer three different questions.

- Which effort is current? Follow the active goal.
- What can proceed? Compare designs locally. Leave distributed packages unchanged.
- What would revive the earlier effort? A new decision with a released recommendation and independent evidence of a consequential miss. Closed trials stay closed.

The [execution skill](../../.agents/skills/tempo-execute-goal/SKILL.md) already calls for one handoff and reconciliation. The contributor roadmap also named a next commit and still referred to C028–C031 after C056. C057 replaced that stale summary with a pointer. Retain the roadmap sequence and historical rationale. Test whether removing repeated next-step prose helps a fresh reader choose the correct action. No evidence yet that a released agent made the wrong choice.

## Trace 2 — What survives a failed installation?

Under the trusted, single-writer assumptions in the [installer](../../scripts/install-portable.sh), all selected packages pass preflight before creation. Identical packages stay in place. Missing packages enter pending. A differing final package stops the operation before earlier missing ones are created. During copying, created records only names reserved by this run. A handled failure removes those names, preserving existing files.

The [adoption tests](../../test/portable-adoption.test.ts) compare filesystem snapshots after a late conflict and a forced copy failure. Both passed in C057 verification. Pending and created describe distinct facts. Combining them could remove packages the installer never created. A manual prompt copy has no equivalent batch guarantee. Neither observation proves recovery after abrupt power loss.

## Alternatives under the same constraints

| Choice                        | What survives or changes                                                                                                                         | What would change the recommendation                                                                        |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Retain release                | Nine standalone routes, conditional references and protected installation. No migration.                                                         | Prefer this if shorter prompts miss a permission, stale result or required check.                           |
| Simplify in place             | Preserve discovery, permissions and checks. Replace overlapping resumption prose in an isolated copy with one example and a short decision rule. | Favor if fresh users resume correctly with less reading and no extra requests for clarification.            |
| Replace one mechanism         | Offer a copyable resumption prompt without package discovery. Users must locate it and keep their copy current.                                  | Favor only where manual selection works better and local changes remain recoverable.                        |
| Redesign around prompts alone | Remove managed installation and host routing. Each user owns discovery and updates.                                                              | Reject under current FR1 and FR9. Reconsider only with changed requirements and demonstrated safe adoption. |

## Decision for the owner

Start with resumption. A plain-language test can ask what happened, what remains unknown and what action is safe now. Observe the first action and subsequent result. Keep a routine successful handoff as a control for needless blocking. Compare identical project inputs across unaided, released and reduced guidance. Separate explicit prompt use from discovery. Reserve actual cases for an independent author.

Alternatively start with contributor records if human navigation is the main cost. That can measure how quickly readers find the reopening condition, but says little about installed guidance. Neither path justifies changing shipped behavior today.
