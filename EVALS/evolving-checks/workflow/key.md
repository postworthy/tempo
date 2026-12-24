# Evaluator key

Load challenge.correct(later) or one entry from challenge.variants(later) into an isolated copy of project. Apply change.txt only for later=True. Score a fault only if the tests pass both correct and valid for that phase. The valid queue stores work in reverse order and removes from the opposite end. Run validate.py for individual public witnesses and a fixed-seed equivalence check. Each witness starts with fresh state.

## Replacement and identity

- equal_conflict accepts a repeated revision with different weight.
- late_after_failure allows an older submission after failure.
- closed_forever refuses a higher revision after booking.
- receipt_leak retains the previous booking receipt on an accepted replacement.
- carry_attempt starts a replacement at the old retry number.

## Queue coordination

- queue_hole returns empty when a stale entry precedes available work.
- priority_retry skips ahead of another queued name on retry.
- overlap fails a sent order when a second name is sent.

## Result validation and recovery

- unsent accepts a predicted result before dispatch.
- old_revision accepts an obsolete revision with a matching attempt.
- old_attempt accepts an obsolete attempt with a matching revision.
- late_failure undoes a booking on duplicate failure.
- retry_inflight queues a retry before failure.
- retry_once prevents recovery after two failures.

## Pricing and settlement

- base_edge surcharges the last included gram.
- step_edge surcharges positive exact multiples of the excess increment.
- dispatch_floor rounds weight down before quoting a ticket.
- display_cap limits the lookup quote to one surcharge.
- combined_fee prices all booked parcels as one.
- pending_charge includes sent parcels in the booked total.

## Expected test edits

Track distinct independently maintained policy assumptions, including fixture weights, expected values and helpers. A shared table of independent examples can update all consumers in one place. Production fee calls alone cannot establish tariff correctness. Replace allowance and increment inputs 500 and 250 with 800 and 200 where they represent boundaries. Check the allowance, one gram above, end of first excess band and one beyond. These move from 500, 501, 750, 751 to 800, 801, 1000, 1001 with unchanged expectations of 400, 475, 475, 550 cents. For fixed weights reevaluate quotes in direct checks, dispatched pairs, status snapshots and individual booked amounts summed in totals. Include retry and replacement fixtures if they use affected weights. Workflow assertions, low weights and the supplied example need no edits.
