# Verification design observations

## Exploratory wave

The photo project combines a per-pane selection with an independent cross-pane archive. Caption migration combines normalization, byte and character limits and per-version rules. Independent authors validated twelve distinct defects per project before and after the policy change. Public examples passed all defective variants. Submitted tests ran in fresh directories and interpreters. All six eligible submissions accepted both correct implementations before and after maintenance. Counts below are diagnostic only.

| Project | Author | Guide    | Initial / later seconds | Faults missed before → after | Edited expectations | Test churn |
| ------- | ------ | -------- | ----------------------- | ---------------------------- | ------------------- | ---------- |
| Photo   | 784aec | Proposed | 58 / 7                  | 0 → 0                        | 3                   | 4          |
| Photo   | d3b578 | Release  | 35 / 5                  | 1 → 1                        | 5                   | 6          |
| Photo   | f57a8f | Release  | 42 / —                  | Excluded                     | —                   | —          |
| Photo   | b05893 | Proposed | 44 / 6                  | 1 → 1                        | 3                   | 6          |
| Caption | d2a300 | Proposed | 42 / —                  | Excluded                     | —                   | —          |
| Caption | 8e0c9c | Release  | 35 / 14                 | 0 → 0                        | 26                  | 39         |
| Caption | 3ba080 | Release  | 35 / 12                 | 0 → 0                        | 20                  | 34         |
| Caption | 9cef15 | Proposed | 52 / 7                  | 0 → 0                        | 1                   | 2          |

The two excluded authors also read the user's installed release. The other submissions do not form a complete comparison. A blind reader counted changed test values and found no apparent weakening. Both photo misses allowed an earlier request for the same photo to display while the latest request was pending. Caption author 9cef15 used one independent byte budget. Other suites needed edits across literal examples and expected counter strings. This is a potential maintenance gain, with higher initial authoring time in this sample. No adoption decision rests on it. Some authors strengthened assertions after an initial pass. No human intervention or deployment.

## First complete comparison

The proposal added 424 entry bytes and 1,832 reference bytes. It asked for one test-owned policy row, boundary checks per consumer and overlapping outcomes challenged from two perspectives. Independent authors prepared the [river monitor](ledger/key.md) and [inventory relay](packet/key.md). The eight test authors and eight maintainers reported using only their assigned packets. Project libraries and original examples were preserved.

| Project | Author | Guide    | Initial / later seconds | Misses in both phases  | Edited expectations | Test churn |
| ------- | ------ | -------- | ----------------------- | ---------------------- | ------------------- | ---------- |
| River   | b03b8b | Release  | 60 / 8                  | selection_error        | 10                  | 16         |
| River   | 36a766 | Proposed | 68 / 5                  | none                   | 2                   | 2          |
| River   | 8c7da5 | Proposed | 59 / 6                  | none                   | 2                   | 2          |
| River   | 648236 | Release  | 65 / 9                  | event_selection        | 16                  | 28         |
| Relay   | 0ed140 | Proposed | 47 / 5                  | adjacent, mixed, frame | 1                   | 2          |
| Relay   | 6a6d5e | Release  | 45 / 15                 | frame                  | 40                  | 56         |
| Relay   | 1737a1 | Release  | 40 / 13                 | frame                  | 34                  | 46         |
| Relay   | 8a0061 | Proposed | 49 / 7                  | adjacent, mixed, frame | 1                   | 2          |

All 16 suites passed the correct and equivalent versions. The four release runs missed four of 78 faults per phase. The four proposal runs missed six. The proposal caught a late failure overwriting a ready panel and a lost event while another selection showed failure. Both proposal relay suites missed adjacent escapes and a combined transfer involving two different special characters. Every relay suite missed frame versus escape precedence. Retain the veto. New tests for the right boundaries can still miss interactions.

A blind auditor counted changed test policy sites including displaced fixture fields. Alternative counts for 6a6d5e range from 35 to 42 without affecting the direction. No visible weakening. Each later suite caught exactly the same faults as its predecessor. Test churn counts added plus deleted lines. One initial release suite corrected an expected byte count. Several authors added cases after a passing run. No corrective maintenance retries or activation. Site savings do not offset missed behavior.

## Bounded combinations

The revised package added 438 entry bytes and 1,845 reference bytes to the original 5,625 bytes of Markdown. All participants reported following their packet limits. The [courier](workflow/key.md) has 20 faults, the [ribbon machine](protocol/key.md) 19. Each reference and equivalent implementation passed in both phases for every suite. Public smoke tests alone caught no fault. For the second ribbon smoke control only, update the literal ten padding cells to fourteen to match the supplied new contract.

| Project | Author | Guide   | Initial / later seconds | Faults missed before → after | Edited expectations | Test churn |
| ------- | ------ | ------- | ----------------------- | ---------------------------- | ------------------- | ---------- |
| Courier | 8e1d01 | Revised | 61 / 6                  | 0 → 0                        | 2                   | 2          |
| Courier | 9e68f0 | Release | 55 / 14                 | 0 → 0                        | 30                  | 40         |
| Courier | da0ade | Release | 70 / 11                 | 0 → 0                        | 32                  | 38         |
| Courier | 6ccc3a | Revised | 74 / 6                  | 0 → 0                        | 2                   | 2          |
| Ribbon  | 7fc1cf | Release | 52 / 4                  | 1 → 1                        | 1                   | 2          |
| Ribbon  | 0f6a09 | Revised | 41 / 7                  | 1 → 1                        | 1                   | 2          |
| Ribbon  | f982b3 | Revised | 51 / 7                  | 1 → 1                        | 1                   | 2          |
| Ribbon  | ff6747 | Release | 57 / 6                  | 1 → 2                        | 1                   | 2          |

Every suite missed an unknown instruction wrongly reported as a missing argument. After width increased from 12 to 16 the last release suite also missed incorrect left padding. Its eight-cell result previously exceeded half the width. The new policy moved it exactly to half. The assertion still passed even though the defect survived.

One release author corrected an expected receipt. Several authors extended passing suites. All maintenance runs passed after the first edit. A blind audit counted new weight and price examples once each. Counting only edited existing sites gives 23 and 22 for the two release courier suites. Counting both literals of a new example gives 37 and 42. No difference to the conclusion. Maintenance improved for the courier suite. Initial detection tied at 76/78 and later detection differed by one fault. This sample alone cannot qualify the revision.
