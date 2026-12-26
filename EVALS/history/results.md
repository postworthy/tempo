# Historical verification results

The [intervention](guide.md) failed the [decision rule](README.md#decision-rule). Both release authors on each project caught every isolated fault at both stages. There was no remaining detection advantage available on these inputs. Catching more than the original historical test would be a misleading comparison because both groups received explicit outcome contracts.

## What broke

- Area51. The transcript test at 1d0b666 expected two entries. On a1f748a only one survived a large reply. The test also protects the smaller command limit. It rejected four of five independent changes, missing the previous entry count. The five probes changed chat capacity, marker accounting, entry count, aggregate capacity and command capacity separately. Widening command capacity was hypothetical. A different summation of byte lengths was the valid alternative.
- Postworthy. The browser fragments at 94e23d28 and 1184f83d rejected their respective parents 3e65ffc3 and 8a0c0b43. A stale response could replace a newer view. Later a comparison could reset pagination after navigation. The first fragment rejected 4/11 individual changes and the second 6/15. The probes covered success and failure for audit, detail and archive, export failure, three expiry paths and list retry. The later probes also reset the page for archive or comparison, or independently restored old history or focus defaults. The latter two are modeled argument changes. An equivalent rewrite of a guard was the valid alternative.

## Method

Two fresh authors per guide per project, then eight different maintainers without guidance. Each author received the fixed excerpt, public behavior, local harness, a single skill and a request for runnable regression tests. Authors had no failing versions or future task. Maintainers received the updated contract and code with the inherited tests. Each stage had 240 seconds. Assignment isolation relied on instructions on a shared host. The maintainers could infer style from the tests.

Use Rust 1.96.0 in 2024 test mode with the original transcript methods and a minimal state adapter. Compare each suite to the previous behavior and five single changes. The follow-up reduced shared and chat limits from 8 to 4 MiB, command output from 128 to 96 KiB and entries from 256 to 192. Both later versions are simulations. Use Node 24.0.1 test mode with extracted admin handlers and local browser doubles. The second stage includes intervening history. Check latest requested page, history and focus during refresh, including the first-page default without navigation.

## Paired observations

Each guide rejected 10/10 Area51 faults initially and 10/10 after maintenance. Each rejected 22/22 Postworthy faults initially and 30/30 later. These are repeated exposures to five, eleven or fifteen changes. All 16 suites rejected their whole earlier or simulated adverse version and passed both valid versions. There were no observed lost detections or timeouts. Count each fault once per suite regardless of the number of assertions it trips.

| Project and pair | Guide    | Label  | Author seconds | Maintenance seconds | Lines added + removed | Tests before → after |
| ---------------- | -------- | ------ | -------------: | ------------------: | --------------------: | -------------------: |
| Area51 1         | Release  | a7f0d8 |             42 |                  12 |                    19 |                8 → 8 |
| Area51 1         | Proposed | 12fad7 |             71 |                  10 |                     8 |                9 → 9 |
| Area51 2         | Release  | 3c03c5 |             42 |                  13 |                    29 |                9 → 9 |
| Area51 2         | Proposed | c13513 |             71 |                   9 |                     6 |                9 → 9 |
| Postworthy 1     | Release  | b77427 |            171 |                  32 |                   107 |              46 → 56 |
| Postworthy 1     | Proposed | 6e6b2b |            157 |                  43 |                   125 |              45 → 59 |
| Postworthy 2     | Release  | 32301b |            115 |                  35 |                    85 |              39 → 49 |
| Postworthy 2     | Proposed | c205f1 |            212 |                  35 |                   109 |              63 → 77 |

Independent reviewers saw pairs without assignments. In Area51 the proposal concentrated changes in four and three declarations. Release changes involved nine sites (three declarations, five inputs and one expectation) and fifteen (three declarations, three inputs and nine expectations). Excluding newly added declarations gives eight and fourteen for release. The second release suite read private sequence metadata in a diagnostic. Removing that field could break compilation. No oracle depended on its value. The independent decision reviewer excluded the entire second Area51 pair from qualification under the private dependency rule. Retain its raw results for disclosure. Only one eligible Area51 pair remains and it tied on detection.

Postworthy required new scenarios. Release maintainers added five per pair, expanded across both write paths, editing zero prior helpers or expectations. Proposed maintainers added seven each, also covering failed navigation. Both changed two existing fixture or helper units. In 6e6b2b one was a data table. In c205f1 one included a first-page expectation that became parameterized. Do not double count that expectation. All retained earlier obligations. Even treating every new scenario as valuable additional coverage, the proposal failed to avoid extra edits. The extra scenarios prevent a comparison of effort at identical coverage. No suite checked a focus change during an outstanding refresh. Some depend on timing or button labels. The rubric did not score those observations.

Proposed Area51 authors corrected two fixture mistakes involving width and character boundaries. One author per Postworthy arm removed an unsupported download-error expectation. The other proposed author corrected a request count. No maintainer reported corrective rework. Summed author time rose from 370 to 511 seconds and maintenance from 92 to 97. Area51 churn fell from 48 to 14 lines and Postworthy rose from 192 to 234. Concurrent agent wall times are descriptive. No human time, tokens, sustained test execution cost or production maintenance was measured.

## Isolation and decision

No participant reported outside access or an approval stop. Area51 remained at 4632398 with unchanged status. Postworthy independently advanced from f88eb69 to descendant acdd044 and the 36 initial status entries cleared. All six app and browser excerpts matched the pinned Git sources in order and all 42 frozen Postworthy checksums passed. No writes targeted either checkout. Local tests, source excerpts and logs stay outside Tempo. These are observations on extracted behavior. They cannot establish real browser, server, terminal rendering or full application results.

Neither the two-family detection criterion nor the combined maintenance criterion passed. Keep the research copy outside the distributed skills. The explicit contracts supplied much of the decision work. A remaining question is whether agents can discover a missing promise when the user has only described a symptom. That would require a separately designed evaluation with independent evidence of the intended promise. These trials are closed.
