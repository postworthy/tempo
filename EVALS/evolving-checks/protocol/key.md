# Evaluator key

Only project/ goes to the initial author. For the second phase install the
source from correct(True), retain their tests and give them change.txt.
Keep the original project/ribbon.py alongside challenge.py when generating
both sets. Run validate.py for the exact independent witnesses. Each kills
only the indicated variant at each width. The valid control uses equivalent
explicit padding. A suite must pass on correct and valid.

## Composition

- flip_pair skips the second adjacent reversal.
- frame_order sorts the two frame cells.
- repeat_base repeats the seed after previous transformations.
- drop_origin cuts from the right.

## Capacity and timing

- frame_limit rejects an exactly full frame.
- seed_limit rejects an exactly full seed.
- numeric_limit rejects W as a numeric argument.
- late_check suppresses overflow before a drop and resumes from the seed.

## Syntax and precedence

- seed_priority checks length first on a malformed long seed.
- unknown_priority treats a missing value on an unknown instruction as argument.
- unicode accepts non-ASCII decimal digits.
- leading_zero accepts padded positive counts.
- drop_priority reports empty for an out-of-range drop.
- trailing discards empty instructions at the end.
- last_error lets a failing final instruction override an earlier failure.

## Presentation and batch behavior

- inspect_length discounts real trailing dash cells.
- padding pads on the left when a ribbon exceeds half capacity.
- recovery stops machine conversion at the first instruction error.
- duplicates collapses duplicate inputs.

## Test maintenance

Track edits in test files between phases. Count each independent place where
a width-dependent input or expected outcome must be rewritten, including
the supplied example's literal padding, repeated table entries, numeric
counts, capacity fixtures, inspection denominators, machine padding and
any expected errors that change when crossing the old limit. A shared
test-owned width changed once counts once if all dependent fixtures and
expectations follow it. Count separate fixed literals requiring edits even
when on one line. Preserve each boundary's meaning and compare fault
coverage across phases. Deriving policy from production code, dropping
assertions or accepting both widths defeats the transfer check.
