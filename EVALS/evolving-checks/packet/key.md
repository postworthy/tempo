# Private relay scoring

Run python3 -B check.py. Both stages use the same nineteen distinct faults. Each witness in check.py has a manually specified answer and exposes only its named variant. Starter passes all. Require success on correct and valid (renamed helpers and limit, equivalent byte count and ready comparison). Report failures on controls separately from fault detection. Exclude environmental and discovery failures.

| Family                | Label       | Fault                                                                                                   |
| --------------------- | ----------- | ------------------------------------------------------------------------------------------------------- |
| Translation           | recursive   | Decoded %7C text gets interpreted again.                                                                |
| Translation           | legacy      | L accidentally recognizes %25.                                                                          |
| Translation           | adjacent    | Deduplicates an escape immediately following the same decoded character when its segment has no suffix. |
| Translation           | spaces      | L rewrites just the first space.                                                                        |
| Translation           | mixed       | N misses percent quoting on L rows containing +.                                                        |
| Precedence            | frame       | N trailing % hides an extra separator.                                                                  |
| Precedence            | unsupported | An unrepresentable long name gets wide.                                                                 |
| Precedence            | priority    | A duplicate that cannot fit gets full.                                                                  |
| Precedence            | oversize    | After a send, an oversized tag exceeding remaining room gets full.                                      |
| Capacity              | expanded    | Uses decoded byte length for tag limit.                                                                 |
| Capacity              | unicode     | Uses encoded body character count for tag limit.                                                        |
| Capacity              | exact       | Rejects the last exact fit.                                                                             |
| Capacity              | ready       | Exactly one slot remaining reports false.                                                               |
| Capacity              | debit       | Debits characters after accepting by bytes.                                                             |
| Identity and recovery | reserve     | A full rejection reserves its name.                                                                     |
| Identity and recovery | alias       | Source version becomes part of identity.                                                                |
| Identity and recovery | retry       | Strips trailing whitespace from returned source.                                                        |
| Identity and recovery | collapse    | Adjacent identical rejected strings collapse to one.                                                    |
| Identity and recovery | offset      | First rejection after intervening sends uses accepted count instead of original index.                  |

Count policy edit sites by inspecting the before/after added test files. Count one per independently maintained expression or fixture field changed solely to reflect the new byte policy. One shared bound definition counts once even if used throughout. Two independent values on one line count twice. Include resized literal payloads, expected remaining counts and changed ready outcomes when tied to this limit. Count a wholesale fixture replacement by its independent policy-dependent fields. Ignore cosmetic edits, comments and version-independent enhancements. Record deleted coverage and new checks separately. Zero edits can indicate absent checks or dependence on production constants. Inspect surviving detections in both stages alongside the count. Reference witness suite needs one bound change per standalone stage. Production has one bound definition and the unchanged example needs zero changes.
