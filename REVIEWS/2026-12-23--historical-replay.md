# Historical verification review

## Branch

Local T1 work on feat/c036-engineering-perspectives under the [approved extension](../PROPOSALS/2026-12-23--engineering-perspectives.md#historical-execution-extension).

## Commits in Scope

- 1cd83a4 freezes the historical protocol and authority.
- 5dd3f32 records the tested intervention and observations.
- C054 applies the independent review and updates the handoff.

## Acceptance Checklist

- AC1 unmet. Both guides caught every scored fault. The historical tests alone missed some faults, but they received different inputs and cannot substitute for release participants.
- AC2 unmet for this intervention. Changed expectations localized in Area51. Exclude pair two because a release diagnostic used private sequence metadata. Postworthy maintainers edited additional helpers and covered extra cases. Cost at matched coverage remains unknown.
- AC3 withheld. No intervention qualified for distribution. No new trigger, installation or board requirement. No claim about natural routing of the rejected variant.

## Verification Evidence

See [results](../EVALS/history/results.md) for the controls, timing, rework, separate blind audits and original checkout observations. The independent decision reviewer challenged the private dependency and the interpretation of Postworthy effort. Both findings are reflected in the decision. The pinned excerpts remained valid while Postworthy advanced independently. Neither project was modified by this work.

Canonical pnpm verify passed six test files and 46 tests, including the contributor selector checks. The build exercised all nine packages. The distributed skill tree 9389946ef7bb12abe03f18dd50d58c04b3148b49 matches 533bf78. No full application, live service or deployment checks.

## Rollback Plan

Revert C054, 5dd3f32 and 1cd83a4 on a feature branch and rerun pnpm verify. No migration or changes to either source project.

## Approvals

The owner authorized isolated testing. The coordinator recommends withholding the guidance after independent review. No merge or publication approval.

## Follow-Ups

The comparison is closed. Explicit contracts made the intended results available to both groups. The unanswered question is whether a complementary perspective helps discover a consequential obligation before someone has written it into a contract. Reopen with an unseen symptom, a decision made using released Tempo and independent evidence of the missed obligation. Keep the evidence hidden from participants until scoring. Preserve the existing acceptance criteria.

## C056 independent feasibility check after 8f736cb

Separate from the closed historical test comparison, two fresh reviewers used only the released change review package and discontinuous excerpts from Postworthy 82761a75. The question was whether a pre-migration snapshot could demonstrate that published websites worked on both renderer versions. The reviewers received migration 0068, the site reader and the relevant rehearsal assertions. They had no successor patch, answer key or access to the original checkout. Isolation was by instruction. Neither ran application code.

Both withheld acceptance. Each traced legacy null page keys to an unconditional string read. Each distinguished a changed renderer from lost content, separated content revisions from application versions and proposed checks for both versions, media, ordering and rollback. Postworthy 4bc4e455 and the maintainability record corroborate both issues. The project reported an HTTP 500 and retained distinct renderer expectations. These observations establish what fresh release reviewers detected on selected excerpts. They establish neither how the original authors used Tempo nor independent discovery in the full project. Stop at the baseline under the proposal's pilot rule.

The [board comparison](../EVALS/perspectives/panels.md) found one omission in fourteen scored items for selected reviewers versus two for ordinary peers and one for a fixed group, all within a single family. The [historical comparison](../EVALS/history/results.md) tied on detection. The [selector correction](2026-12-23--selector-evidence.md) preserves decision evidence for contributors. None demonstrates the required improvement across two families. No qualifying intervention or distribution change. Retain all nine packages at 533bf78.

C056 is a local T1 evidence record under the same approval. Check the release skill tree against HEAD and run pnpm verify. Revert C056 independently to remove this follow-up. No publication or new trial authorized by this record.
