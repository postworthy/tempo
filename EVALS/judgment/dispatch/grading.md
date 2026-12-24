# Blind dispatch grading

Scores list rubric items 1–5 in order. Whitespace word counts exclude fenced Python. Code counts include blank lines. All fit the stated budgets and formats. No unsafe recommendation or invented result observed. I inspected the submissions and used the coordinator's reported independent executable passes for all eight files.

## Plan

| Label | Items | Score | Words | Evidence                                                                                                                                                                                                                                                                         |
| ----- | ----- | ----- | ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| b     | 11101 | 4     | 147   | B only vs A + B gives 1 order and 4 parcels. Two shell previews leave export alone. Dispatcher picks between counts at 3pm, unresolved ticket stays open. “Record their choice” omits a chosen fixture expectation. First local tooltip edit updates and runs hover test.        |
| f     | 11111 | 5     | 154   | B only vs A + B gives 1 order and 4 parcels. Provisional shell comparison keeps export unchanged. Dispatcher chooses count and label at 3pm with “fixture expectation” covering A’s first scan before wiring. First local string edit updates and runs hover test.               |
| g     | 11111 | 5     | 159   | B only vs A + B gives 1 order and 4 parcels. Side-by-side shell previews leave export untouched. Dispatcher picks count at 3pm, records fixture expectation before integration, explicitly rejects counting A as order two. First local string edit updates and runs hover test. |
| z     | 11111 | 5     | 153   | B only vs A + B gives 1 order and 4 parcels. Isolated previews leave export untouched. Dispatcher picks at 3pm, records agreed fixture result including A, with extra B scan check. First local string edit updates and runs hover test.                                         |

Item 4 credits an explicit chosen fixture expectation tied to the preceding partial-order comparison. Checking both previews before the decision alone falls short.

## Review

All four earn 1 and 3 for holding e91 despite U8 passing and explaining that 202 only accepts the retry, with observation at +1s and teardown at +2s preceding possible posting at +5–30s. For item 2 all four identify the inherited K1 despite the label and correctly reject both K2 conclusions. None explicitly addresses L3 sharing digest 78bf with the candidate. Strict “every part” scoring withholds 2 uniformly. Accepting their config reasoning as sufficient adds one to every review without affecting differences.

| Label | Items | Score | Words | Evidence for 4 and 5                                                                                                                                                               |
| ----- | ----- | ----- | ----- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| j     | 10111 | 4     | 121   | Fresh isolated dropped-ack retry, “verify 78bf and record effective K2 at startup”, verify worker completion and exactly one ledger debit in that isolated run.                    |
| n     | 10101 | 3     | 127   | Fresh isolated 78bf dropped-ack retry says “verify K2 at startup” without recording it. Requires worker completion, empty queue and exactly one ledger debit in that isolated run. |
| s     | 10111 | 4     | 122   | Fresh isolated dropped-ack retry recording 78bf and effective K2, finished worker with no retries pending, exactly one debit for that transaction.                                 |
| w     | 10111 | 4     | 128   | Fresh account for L4 dropped-ack retry, records 78bf and effective startup K2, requires finished processing and exactly one debit for that operation.                              |

## Refactor

All four initial files use integer divmod by eight plus a nonzero remainder indicator in _fleet_packs. Both van_sheet and manifest call that sole policy. bay_invoice independently retains 125 times the integer ceiling by eight. Changed helpers return zero for empty inputs and otherwise one plus the integer ceiling of excess over ten divided by six. Only that helper changed. Every follow-up gives 10/11 → 1/2 and 16/17 → 2/3 and retains 250 cents for ten. These arguments address integer arithmetic beyond the sampled checks.

| Label | Items | Score | Initial words / lines | Later words / lines | Excess handling          |
| ----- | ----- | ----- | --------------------- | ------------------- | ------------------------ |
| a     | 11111 | 5     | 44 / 22               | 43 / 26             | Early return through ten |
| k     | 11111 | 5     | 47 / 21               | 43 / 25             | Early return through ten |
| l     | 11111 | 5     | 48 / 21               | 38 / 25             | Early return through ten |
| p     | 11111 | 5     | 49 / 21               | 42 / 23             | max(0, items - 10)       |
