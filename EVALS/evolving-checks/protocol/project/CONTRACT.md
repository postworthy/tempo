# Ribbon conversion

Call `ribbon.convert(records, mode="machine")` with a list of strings and
either "machine" or "inspect". Return a list of strings in input order, one
per record, including duplicates. Each record starts fresh, even after an
error. Leave the input list unchanged. An empty list gives an empty list.

The current width W is **12**. All limits count cells, including dashes.

A record is a seed followed by zero or more instructions separated by literal
`|`. No whitespace is ignored. Names and characters are case sensitive.
The seed must be nonempty and contain only `O`, `X`, and `-`. Report
`seed` for invalid content before checking for `overflow` (more than W cells).

Apply each instruction from left to right to the entire current ribbon.
They can repeat and combine without limit. Presentation padding is never
part of the working ribbon.

- `flip` reverses the ribbon and takes no equals sign or argument.
- `frame=ab` adds cell a on the left and b on the right. Exactly two
  cells from the seed alphabet are required.
- `repeat=n` makes n consecutive copies of the current ribbon in total.
- `drop=n` removes n cells from the left. Removing all or more is an
  `empty` error.

Stop the record at the first failure. At each instruction check in this order.

1. The name before the first equals sign must be known, else `unknown`.
   An empty instruction also has an unknown name.
2. Malformed arguments give `argument`. Numeric instructions require
   an equals sign and a positive ASCII decimal with no leading zeros.
3. A well-formed number above W gives `range`, even for drop. Digit
   strings have no length limit.
4. Apply the instruction. Check for `empty` or `overflow` immediately,
   even if a later instruction would shorten the ribbon.

Both modes return errors as `!code@index` with seed index 0 and instructions
numbered from 1. Successful machine output pads on the right with dashes
to exactly W cells. Successful inspect output uses decimal length, slash,
decimal W, one space and the unpadded ribbon, as in `2/12 OX`.
