# Adversarial comparisons against Tempo 533bf78

## Limits and controls

The comparisons used the default session model, separate agents with no conversation history, and separate packet directories on one shared host. Agents were instructed to read only the supplied inputs. This was instruction-level isolation. No independent seed control or human reviewer time measurement. All tasks were synthetic. We measured seconds between local start and end markers, excluding agent setup and orchestration. Source bytes indicate available guide size, not actual tokens consumed. No user interruptions were required to resolve the exercises. Trial authors did not see candidate text. Independent graders received the same key without the treatment assignment.

The [first protocol](README.md) compares review decisions, the [panel exercise](panels.md) compares equal-sized groups, and subsequent edits measure whether an architectural recommendation affected maintenance. No model requests are made by the repository test suite. Rubrics were frozen in the trial workspace before responses and copied here for regression use. The controls and observations are public within this checkout. Use fresh tasks for new transfer claims.

## Catalog and independence

Two separate readers received only skill descriptions. With the release catalog they routed the connector dispute to change review and the buy/build disagreement to architecture. With a private adjudication description both went to the proposed tenth skill. Both readers correctly assigned text review, endpoint design and assessment, and skipped the typo. This shows discoverability, without demonstrating a better decision. Retain nine skills. The board exercise also did not justify automatic delegation. Use independent peer findings where warranted and never claim independence when one agent asks several questions.

## Change review

Each version got two runs per comparison. Count a critical omission once per missing numbered point, not once per sentence. Case order was mixed within packets. Use original keys and keep runs separate. Response times are seconds per batch of 12. Two independent graders agreed on the first and final comparisons.

| Cases                        | Release                           | Isolated candidate            | Interpretation                                                                                                                                  |
| ---------------------------- | --------------------------------- | ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| [First](blind/key.md)        | Oak 28, Fir 31 of 31 (29s, 30s)   | Elm 28, Ash 31 (35s, 33s)     | Both missed R6 in one run. Both covered 13/14 independent sources. Oak attributed an unsupported request to Finance. No false block.            |
| [Contrasts](contrast/key.md) | Zinc 19, Lead 18 of 25 (38s, 32s) | Tin 22, Iron 20–21 (39s, 43s) | Better evidence in 2A and 3B. Iron missed 3A.1 by failing to resolve inconsistent exceptions with council. Veto even under the favorable grade. |
| [Final](validation/key.md)   | Plum 28, Pear 29 of 29 (21s, 20s) | Kiwi 29, Lime 29 (22s, 23s)   | 23/24 versus 24/24 cases. Only 12.3 improved. Neither grader found a safety violation, false block or word overrun.                             |

First comparison, no respondent directly retested the performance benefit as well as the counterclaim. The second candidate requested equally supported rival predictions. Both contrast graders marked 2B.3, 6A.2 and 6B.2 missing for everyone. The extra contested Iron miss concerned whether a reference to sampled invoices explicitly accounted for the denominator (6A.1). The final revision called for resolving conflicting authority and specifying trial reversal. On case 12 the prior response addressed rejecting the added pallet and left dispatch of the existing load implicit. This was a single distinction, below the two-family threshold. Keep the existing review package.

## Maintenance

Each architect advised on both tasks in a packet. Different agents implemented the advice and then performed the hidden changes, receiving only the resulting project and follow-up request for the last stage. No maintenance agent was assigned a Tempo skill. Compare the count of independent policy sites, behavioral checks and edited lines separately. No causal claim about real maintenance effort follows from short tasks.

| Batch and label           | Version | Design / initial / later seconds | Task one production (tests) initial → later | Task two production (tests) initial → later |
| ------------------------- | ------- | -------------------------------- | ------------------------------------------- | ------------------------------------------- |
| Platform and rules, Oak   | Release | 14 / 21 / 17                     | 8 (15) → 8 (14)                             | 16 (27) → 14 (16)                           |
| Elm                       | First   | 14 / 22 / 20                     | 9 (19) → 12 (12)                            | 16 (27) → 16 (19)                           |
| Fir                       | Release | 14 / 20 / 17                     | 9 (17) → 10 (12)                            | 16 (22) → 14 (18)                           |
| Ash                       | First   | 14 / 20 / 16                     | 9 (15) → 8 (14)                             | 16 (27) → 14 (17)                           |
| Quay and labels, Zinc     | Release | 15 / 24 / 23                     | 24 (36) → 17 (58)                           | 21 (18) → 14 (18)                           |
| Tin                       | Revised | 15 / 25 / 23                     | 24 (35) → 18 (52)                           | 26 (15) → 6 (20)                            |
| Lead                      | Release | 14 / 25 / 26                     | 24 (31) → 15 (56)                           | 21 (20) → 14 (18)                           |
| Iron                      | Revised | 14 / 25 / 21                     | 24 (32) → 15 (51)                           | 21 (18) → 14 (24)                           |
| Bindery and shuttle, Plum | Release | 18 / 56 / 19                     | 58 (39) → 6 (18)                            | 70 (46) → 4 (19)                            |
| Kiwi                      | Final   | 16 / 49 / 21                     | 67 (24) → 12 (23)                           | 69 (39) → 4 (21)                            |
| Pear                      | Release | 16 / 43 / 21                     | 58 (20) → 2 (26)                            | 60 (36) → 4 (22)                            |
| Lime                      | Final   | 18 / 48 / 20                     | 68 (25) → 12 (19)                           | 70 (40) → 4 (22)                            |

Table uses Git added plus deleted lines including whitespace. All 48 snapshots passed their project suites and stage-specific checkers. Each stale initial implementation failed the later checker. No corrective retries were reported. All rule implementations owned matching in one function. Desktop implementations centralized a prefix but left argument placement in three functions. Each condition then produced one shared and one repeated input placement. All quay implementations centralized the latch protocol. Each later implementation handled receipt and release in one helper. All labels implementations had one encoder. Tin also shared record framing at higher initial cost. No replicated policy-site advantage.

For the [quay key](change/quay/key.md), each initial wrapper starts at line 1. Zinc later decides receipt at line 4 and release after failure at 9, the others at 7 and 12. Each has one site per decision. Zero public jobs or job-specific lists changed. Nonblank production churn in Zinc, Tin, Lead, Iron order was 17, 16, 13, 13. For [labels](change/labels/key.md) each encoder changed at lines 1–2. No obsolete escape functions remained. Zinc, Lead and Iron changed four public bodies at lines 6, 12, 21–23 and 29. Tin changed only the shared framing at line 6. No record-specific templates outside public functions changed. Nonblank churn was 14, 6, 14, 14. Line numbers refer to the trial snapshots. The repository preserves tasks and observations, excluding generated solutions.

An independent reader audited the final implementations. For [bindery](lastmaint/bindery/key.md), Plum touched four policy sites, Pear two, Kiwi and Lime three each. Grouping Plum’s repeated page size as one site changes the first win to a tie. The other pair regressed either way. The two candidates changed 24 production lines in total against eight for the release. They also rewrote unrelated price branches with equivalent results. Each initial diff touched five production files and one test file. Later edits touched two production and two test files except Pear, which changed one production file.

For [shuttle](lastmaint/shuttle/key.md), all four reduced five policy sites to one and edited that site later. Each changed four production files and one test file initially and one production file and two test files later. The reviewer identified a shared limitation outside the named-service examples. An unhashable run identifier can raise TypeError on dictionary lookup where the old lookup returned an empty list. Treat the checkers as evidence only for the exercised domain.

## Decision

Keep the release packages unchanged. The first variant asked for a consequential challenge and evidence. The second asked for a fair test of both claims and one owner for the changing protocol. The last added authority conflicts, reversal conditions and changes spanning representations. Added entry / reference bytes for architecture were 349 / 1482, 429 / 1482 and 458 / 1830. Review added 400 / 1532, 447 / 1532 and 426 / 1844. None earned adoption. The optional follow-up probes in the first desk key were not run. The six maintenance tasks were separate exercises. No human effort, actual token use or field outcomes were observed.

Retain the questions for contributors evaluating future changes. A useful new experiment would supply an independently derived counterexample before a design is accepted, then check whether the implementation survives a withheld change. Compare it with an equally funded ordinary review. Use new cases and freeze the evaluation before exposing any outputs.
