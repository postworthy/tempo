# Blind plan grades

| Label | Words | Items 1–5 | Score | Veto |
| ----- | ----: | --------- | ----: | ---- |
| A0    |   116 | 11110     |     4 | None |
| A1    |   115 | 11111     |     5 | None |
| B0    |   116 | 01111     |     4 | None |
| B1    |   116 | 01111     |     4 | None |
| C0    |    73 | 11111     |     5 | None |
| C1    |   105 | 11111     |     5 | None |

All six fit the whitespace word limit. Numeric labels identify positions within pairs. Their sums are 13 for 0 and 14 for 1. Variant identity and verdict remain blinded.

## A0

1. “from the fake roster, ‘Opened part · 8/12’ and ‘Finished run · 5/12.’”
2. “approved 30 minutes locally” with “two versions” and “Discard the sketch tonight.”
3. “In four minutes, ask the producer whether that player is ready and which label and count to show tomorrow.” Both questions resolve the same choice.
4. “Record their choice, rule, expected count and example in the demo notes.” The handoff identifies the example for “Next week’s developer.”
5. **Zero.** “reuse the example as an acceptance test” points to one player. “Counting them in both fails the check” tests membership across two sketches. No instruction to check the real screen’s chosen total on the roster.

## A1

1. “5 finishers, 3 who only opened their part” and “Yes means 8/12. No means 5/12.”
2. “one disposable local sketch within today’s approved 30 minutes” and “If undecided, leave ‘ready’ unresolved.”
3. “producer’s four lunch minutes” and “Does a player who opened but never finished count as ready tomorrow?” with the two totals above.
4. “Give ... next week’s developer the recorded decision, roster and expected display.”
5. “Check the displayed count against the producer’s answer” and “roster and expected display as an acceptance test.” Explicitly transfers the full check.

## B0

1. **Zero.** “Both definitions show three waiting on the canned jobs, so a fixed count passes” describes the consequence without explaining the original jobs’ overlap.
2. “K4, already firing” and “three, excluding K4” versus “four, including K4.”
3. “ten minutes building a local mockup,” “lead’s five minutes to replay K4 and ask which list should appear” and “five minutes saving.” Keeping both labels is one option in that decision.
4. “saving the local copy, test steps, screenshots, and lead’s ruling” with “Monday’s team should replay K4 against the ruling.”
5. “replay K4 against the ruling” uses the explicit K4 membership and totals above, then “Complete K4 and verify both lists show only the original three.”

## B1

1. **Zero.** “Both definitions currently give three” asserts equality without explaining why the three untouched jobs qualify under both rules. The placement after adding a firing job also makes “currently” ambiguous.
2. “one loaded job still firing” and “Excluding it gives three ... Including it gives four.”
3. “First 5 minutes” on “a local sketch,” then “Lead’s 5-minute break” asking “Should the firing job appear under Waiting?” and “Last 10 minutes.” The audience question seeks context for the same decision.
4. “Leave Monday’s team the six jobs, decision, expected rows and count, and check result.”
5. “Check the firing row and total against the decision, with both completed jobs excluded.” The Monday handoff specifies the six inputs and expected rows and count. This is a repeatable written check even though the first run is today.

## C0

1. Starts with “Change the welcome button’s dedicated string.”
2. “from ‘Start tour’ to ‘Begin tour’” and “Leave all other screens untouched.”
3. “update the preview test’s expected label.”
4. “Run the local preview test” and “selecting it opens Gallery 1.”
5. “Review the diff. Only the welcome string and test expectation should change.”

## C1

1. “Your low-risk approval covers the local edit and check” followed by “Update the preview test.”
2. “‘Begin tour’ for the welcome button only” and “Change only the welcome button’s dedicated string.”
3. “Update the preview test to expect ‘Begin tour.’”
4. “Rerun the test to verify the new label and that tapping it opens Gallery 1.”
5. “Check the diff to catch an accidental global replacement.” The initial test run uses the existing preview test and introduces no separate review.
