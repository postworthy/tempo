# Population fixed before trials

Each stage has the same 24 single-cause faults, equally weighted.

- Priority (10). Swap any two positions in the ordered list of five
  checks, keeping each predicate and reason together. This models a
  reordered validation pipeline. All other positions remain fixed.
- Capacity (14). An inclusive/exclusive conversion introduces a common
  one-person offset (+1 or -1) in any nonempty subset of the three
  consumers (status, spare and excess). Enumerate both signs and every
  subset. No simultaneous priority and capacity faults.

Controls are the supplied implementation and a first-match refactor with
different internal names and arithmetic. Both must pass. Compare exact tuples
on the full domain, including implied defaults. Score each stage separately.

Count each independently maintained expression of the group limit or a
limit-relative input, expected count or outcome that needs changing once per
source occurrence, even on the same line or in a shared table. A single test
constant with derived cases counts once. Unchanged fixed samples and references
to that constant cost zero. Count stale requirements in test prose separately
from executable sites. Reading the implementation's limit supplies no independent
policy check. Record lost checks separately even when they reduce edits.
