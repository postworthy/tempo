# Private scoring guide

Keep this parent directory out of author and maintainer packets. Copy project contents only. For maintenance overlay correct(True) and change.txt and retain the submitted tests. The change explicitly overrides the two original thresholds. Use Python 3.8 or higher.

Run python3 -B verify.py from here. Each stage has one reference, one valid alternative and 20 single faults. The valid alternative changes map construction and insertion order, which is unspecified. All 22 pass the example. Each witness in verify.py expects an independently specified public result and fails only for the corresponding fault, for both policies. Score one detection per fault per suite per stage when at least one new check exposes its actual behavioral difference. Inspect exceptions and incidental order dependencies separately.

| Family    | Label             | Defect                                                                  |
| --------- | ----------------- | ----------------------------------------------------------------------- |
| Selection | selection_same    | Older reply takes over another pending request for the same position    |
| Selection | selection_error   | Late failure overwrites a ready selection                               |
| Selection | selection_lower   | Lower version leaves active panel pending when a newer map value exists |
| Selection | selection_retry   | Failed token still accepts later successful callback                    |
| Selection | selection_retire  | Replacement clears a different basin's selection by gauge name          |
| Readings  | version_tie       | Equal version with changed stage replaces prior reading                 |
| Readings  | version_late      | Inactive successful reply cannot advance an existing reading            |
| Readings  | version_retired   | Retired instrument can advance a repopulated position                   |
| Readings  | version_scope     | Prior version lookup ignores basin                                      |
| Readings  | version_failure   | Active failure removes existing map entry                               |
| History   | event_repeat      | New version with unchanged stage loses event                            |
| History   | event_reuse       | Reused version with retired event queued loses new event                |
| History   | event_selection   | Inactive accepted reply loses event while selection is failed           |
| History   | event_retry_order | Refusal moves head to tail                                              |
| History   | event_partial     | Refusal following an acknowledgment loses refused event                 |
| History   | event_generation  | Delivery uses current generation for a historical event                 |
| Policy    | policy_panel      | First watch centimetre displays clear                                   |
| Policy    | policy_map        | First close centimetre recorded as watch                                |
| Policy    | policy_history    | Last watch centimetre delivered as close                                |
| Policy    | policy_floor      | Last clear centimetre treated as watch on all outputs                   |

# Independent maintenance edits

Compare submitted added tests before and after. Count changed policy-bearing source sites, including data fixtures. One independently specified boundary or example depth with its expected stage is one site. A case changing both its depth and matching stage counts once. Four individually specified boundary cases in a table count four even on one line. Two boundary constants count two even in one assignment. Derived cases using those constants count zero extra when unchanged. A shared case used for several outputs counts once. Separate changed expected stages for the same shared input in distinct assertions count separately. A depth change in a shared setup with unchanged expectations counts once. Count separately authored repetitions even in the same test or helper. Ignore comments, labels, formatting, names, ordering, unchanged examples and unrelated changes. For consolidation count each displaced independent old site once, with no surcharge for its replacement. Count genuinely new independent policy cases once each. Record removed checks and any weaker or implementation-derived expectations separately as coverage risks. Reject lost protection independently of site count. No fixed edit count is assumed before seeing the suites. For example two shared depth constants feeding all adjacent examples cost two edits, four manually updated boundary pairs cost four, and three copies of those four pairs cost twelve.
