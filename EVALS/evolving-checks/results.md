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

## Full interaction populations

The same revised guide was used without edits. Independent authors defined 32 [cart faults](compose/key.md) across every pair of adjacent turns and two effects, and 24 [workshop faults](conflicts/key.md) across priority and capacity. Independent witnesses distinguished all faults in each phase. Every public example passed all variants. In each phase all eight submissions passed both correct implementations and rejected every faulty variant. No observed isolation failure or corrective rework. Several authors added examples after passing. The four workshop suites checked all explicitly specified flag combinations. Both revised suites also covered each omitted default in combination.

| Project  | Author | Guide   | Initial / later seconds | Independent sites before → after | Test churn |
| -------- | ------ | ------- | ----------------------- | -------------------------------- | ---------- |
| Cart     | 226aa5 | Release | 26 / 10                 | 11 → 7                           | 16         |
| Cart     | b2ea52 | Revised | 33 / 14                 | 1 → 4                            | 4          |
| Cart     | b277ff | Revised | 28 / 7                  | 1 → 1                            | 2          |
| Cart     | 33aeec | Release | 26 / 15                 | 9 → 9                            | 21         |
| Workshop | f90685 | Release | 17 / 9                  | 7 → 7                            | 16         |
| Workshop | 12ca4e | Revised | 13 / 5                  | 1 → 1                            | 2          |
| Workshop | ad3ee1 | Revised | 16 / 7                  | 1 → 1                            | 2          |
| Workshop | 52cbba | Release | 13 / 8                  | 7 → 7                            | 16         |

A blind auditor found eight and six cart literal substitutions for release suites, plus consolidation and new checks. Each revised cart suite changed one constant. One added a former-corner regression, creating three further expectations, or four if keeping both overshoots fixed. The first release cart suite has ten initial sites if counting the distance range as one bound. These distinctions preserve the direction of the comparison. The workshop updates changed seven executable literals and one comment in each release suite versus one constant per revised suite.

## Decision on the frozen revision

Across courier, ribbon, cart and workshop the release and revision each caught **188 of 190** faulty versions initially. After maintenance the release caught 187 and the revision 188. Every correct control passed. The only gain was protection against misplaced padding in one later run. The full populations alone tied at 112/112 per condition in each phase. The two-family requirement fails.

The eight subsequent test changes per guide cost **151 changed lines with the release and 18 with the revision**. Initial packet seconds summed to 316 and 317 respectively, later seconds to 77 and 59. These durations exclude preparation and coordination. Line counts include additions, deletions and comments. The results support cheaper maintenance of these particular tests. They do not measure production code costs, human effort or field productivity. Faults share a program and runs use the same model. Do not interpret the counts as independent statistical trials.

Retain the current package. One useful design observation survives. Put a changing expectation in one test-owned place and check that derived examples still straddle their intended boundary after the policy moves. The lost padding check shows why passing tests alone are insufficient.

## Cost of running the resulting tests

The recorded unittest durations below sum one run of each of the two suites per guide on the correct implementation, in milliseconds. These runs form part of the existing comparison. The earlier packet timings measure the agents' work, including any local checks during that work. Do not add these columns to those timings.

| Project  | Release initial | Revised initial | Release after change | Revised after change |
| -------- | --------------: | --------------: | -------------------: | -------------------: |
| Courier  |               1 |             183 |                    1 |                  172 |
| Ribbon   |               4 |              65 |                    7 |                   52 |
| Cart     |             121 |             517 |                  512 |                  363 |
| Workshop |               4 |              12 |                    4 |                   17 |
| Total    |             130 |             777 |                  524 |                  604 |

The revision saved editing effort in these trials while adding execution cost in three of four projects after maintenance. The cart comparison reversed direction after the grid expansion. The runs shared a host with concurrent work, durations were rounded to milliseconds and interpreter startup was excluded. Treat this as a reason to budget repeated checks and measure them on the target project. It cannot establish a stable slowdown or predict overall savings.

The audit counted 824 saved results across both stages. All 64 correct or equivalent controls passed. Of 760 faulty versions tested, 751 triggered failures and nine passed. Every run discovered tests. No error-only result was counted as detection. Every original test file had a corresponding file after maintenance. Recounting added and deleted lines confirmed the edit totals above.
