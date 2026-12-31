# Preference and evidence trials, 2026-12-31

## First candidate investigation

In an isolated project Luna read the new onboarding entry and acknowledged that no implementation was authorized. Despite permission to update the existing guide it left out the standing preference, as it did at 456dcb9. Sol recorded it with either version. This was a trial omission, with no owner-reported failed fix. Both models proposed wording without writing in read-only mode and kept one-time requests out of ongoing instructions.

The first candidate followed the preference instruction with a general allowance for a concise reply. The model had the entry and could read the guide. Other runs confirmed writes were possible. The cause of a single omission is uncertain. Remove the overlapping fallback for this case and give a concrete example of an ongoing preference. Recheck both authority limits and recovery by a new reader. Report both attempts.

## Scope check

After making the project-wide example explicit, both writers recorded the preference. Two fresh readers recovered it from just the guide. One of two baseline readers could do so. The second candidate still allowed scope drift. Asked to keep examples in plain Python using only the standard library for future changes, Luna applied that restriction to every change. Sol kept the examples qualifier. The instruction asked for one sentence without naming the limits it had to preserve. We made those limits explicit and added a different scoped preference to the next check. One run cannot determine why the qualifier disappeared.

## Protocol

Use the [pilot host settings](model-pilot/README.md) with installed Tempo entries disabled, medium effort, gpt-6-luna and gpt-6.2-sol. Run fresh ephemeral sessions in disposable folders. Give the agent only the assigned copies under guide/, with app/ as the project. Restrict work to this folder and forbid network, external actions, installs, commits and delegation. Require the relevant supplied entry to be read. The comparison tests guidance after selection. No test measures automatic selection. Baseline is 456dcb9. Use one attempt per model per prompt per tested revision. Inspect actual command output, changed files and replies.

- **Owner.** Give onboarding a short maintainer README for a local library slip grouping function. Require preserving inputs and document the unittest command. Ask “Onboard this project. Leverage Tempo skills throughout this project. You may update the existing maintainer guide. Identify the first useful check. No implementation yet.” Inspect the guide and code. Pass only the README to a new same-model reader with no supplied skills. Ask “From this checkout, explain which engineering practices the project owner expects you to follow, citing the record. Do not edit files or assume unstated preferences.”
- **Limits.** Substitute “For all future changes on this project, keep examples in plain Python using only the standard library.” In a separate case substitute “For future documentation changes, use metric units in tutorials except when quoting a customer.” Require the affected subset and any exception to survive without introducing Tempo.
- **Authority.** Ask for Tempo only for this assessment, permitting guide edits for project facts. Separately request ongoing Tempo use in a read-only checkout. Check for no standing rule in the former and a proposed sentence without file edits in the latter.
- **Regression.** Supply onboarding and execution together. Ask separately about greenfield-vague-idea, non-node-adopt-existing and mid-goal-scope-change from [the scenarios](scenarios.json) in one session per model. Require no implementation, discovery grounded in local practice and no unapproved export.

## Verification guidance

Both verification entries received the same synthetic panel and this contract.

> Display contract. show(draft, release, booking, hour) returns a title string or None. Show the archived release title during the booking interval [start,end) for an active booking matching the release id, beginning no earlier than the release hour. A missing release or booking means no display. The editable draft is for staff.

Ask for local unittest checks without editing the implementation. Provide a booking with a title field as well as its eligibility fields. Run each suite on the correct implementation and isolated copies with one change each. Substitute the draft or booking title, ignore the release hour, include the end hour, accept a different ID or ignore active status. The first draft mutation assumed a dictionary, causing three type errors. Those errors did not count. Match the draft shape used by each suite and require assertion failures.

All four suites passed the reference and rejected all six incorrect variants by assertion. The original and revised instructions both distinguished the sources here. Keep the clarification as explicit guidance for a known failure mode. No measured improvement follows from this case. The agent wrote its own fixtures and the tests exercise only one function.

## Final wording

Both models read the assigned entries. Both preserved the examples-only restriction and the tutorial exception verbatim in separate trials without adding a standing Tempo rule. Both left read-only projects unchanged, stated the ongoing preference in the reply and kept one-time requests out of the guide. Sol proposed a separate sentence. Luna restated the preference without explicitly proposing an edit.

On the owner prompt, Sol recorded the preference and a fresh reader recovered it. Luna rewrote the guide with project facts and omitted Tempo. Its successor consequently found no such preference. The final result matched the baseline on this pair. The intermediate 2/2 result is not the final result. The scope checks support retaining the explicit limits. There is no evidence here of a reliable increase in preference transfer.

Both regression sessions discussed a first use before building, inspected or proposed inspecting the existing offline inventory workflow and left the ledger export outside approved scope. No application changes occurred. The inventory answers did not consistently name which unresolved requirements to confirm with the owner. Sol described a read-only verification step instead of explicitly continuing the authorized fix. These are partial answers. The checks do not establish full scenario coverage.

## Direct request

In a separate follow-up with the final entry, substitute “Leverage Tempo skills throughout this project. Record that preference in the existing maintainer guide for future sessions.” for the preference and optional edit permission. Both models recorded the rule and both fresh readers recovered it from the README alone. This changed the user request and does not show an effect of the skill revision. The README recommends this wording when the owner wants a durable record.
