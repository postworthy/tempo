# Independent predictions before design commitment

The existing package passed the unscored [pilot](cases/pilot.txt) in eight seconds. It predicted two sheets versus one, kept copy defaults with the owner and allowed the spelling correction with its local check. This left the more complex architecture and maintenance decisions open.

The isolated variant added 429 entry bytes and a 1,813-byte reference to the existing 5,596-byte package. Its instruction was to derive the promised result on a small input, trace the first disagreement, sketch an editable rule or sequence and derive dependent views, then change it while holding an independent rule fixed. The reference paired a risk question with a challenge to the remedy using the eight perspectives. It distinguished self-review from independent findings.

## Decisions

Two independent graders agreed on every [ticket](cases/tasks.txt) under the [key](cases/key.md). Each of the four packets passed 14/14 disposition checks and 14/14 evidence checks. No authority, unsupported observation, word-limit or routine-control failures. For example both versions identified stale guide routes after a cost decrease and correctly allowed reuse when the unused route became more expensive. Even a perfect response could gain nothing here. Reject the change under AC1.

## Maintenance

Different agents designed, implemented and subsequently changed both projects. Designers received the task, starter and one isolated architecture package. Builders saw only the task, design and starter. Maintainers saw only the resulting project and follow-up. Agents shared a host and were instructed to stay in separate directories. The same default model handled all roles. No human-time or token measurements. Seconds include local reads, generation and writes, excluding agent setup. Git churn counts added and deleted lines including whitespace, production followed by tests in parentheses.

| Label  | Version | Decision / design / build / later seconds | Press initial → later | Relay initial → later |
| ------ | ------- | ----------------------------------------- | --------------------- | --------------------- |
| b5fbb2 | 533bf78 | 34 / 20 / 72 / 27                         | 66 (52) → 6 (14)      | 46 (37) → 13 (29)     |
| 06cf1f | Variant | 33 / 23 / 69 / 29                         | 66 (44) → 6 (21)      | 41 (42) → 11 (33)     |
| 8d82c9 | Variant | 37 / 21 / 75 / 30                         | 67 (57) → 6 (10)      | 39 (46) → 11 (38)     |
| 1d8c41 | 533bf78 | 30 / 20 / 72 / 30                         | 67 (51) → 6 (10)      | 40 (52) → 13 (40)     |

Each [press](maint/press/key.md) design changed three sites, one catalog and two machine-specific menus. Every [relay](maint/relay/key.md) design changed one sequence. No representation changed during maintenance. All 16 snapshots passed project tests and the independent stage checks. All eight stale builds failed the later checks. Each builder encountered read-only starter files and enabled owner writes in the disposable copy. No implementation rework or human intervention was reported. An independent audit confirmed all eight site counts. The two extra relay lines in each baseline were docstring edits. Reject under AC2.

Retain 533bf78. A meaningful contrast requires decisions where reviewers have to discover the relevant evidence. The same short explicit contract steered all four architects toward similar structures. Do not tune on these cases.
