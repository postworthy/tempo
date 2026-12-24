# Migration and measurement

## Example of a safe consolidation

An interactive request and a queued retry each validate the same quantity range.
The request checks the user's current permissions. The retry must honor its
original reservation and may expire before dispatch.

1. Test the lower and upper bounds, one invalid quantity, a denied request and
   an expired retry. Check the expected state and side effects independently.
   Two equal error messages can conceal two incorrect charges.
2. Extract only the common quantity decision. Leave access checks, retry
   ordering and reservation handling with their existing owners.
3. Move one caller and exercise it, then the other. Confirm both use the same
   rule and no old validation survives in a fallback. Verify a rejected input
   cannot create a reservation. Compare actual persisted outcomes.
4. Replay a hypothetical range change. If a maintainer still needs to edit
   both callers or pass a growing set of mode flags, reconsider the design.

If the queue instead honors yesterday’s agreement after today’s limit
changes, test a quantity with opposite outcomes. Keep limit selection with
each owner even if the range comparison is shared. A new flag per caller
can cost more to review than two direct checks.

## Stop conditions

- When old and new readers coexist, verify compatibility in each required
  direction. Define when old paths can retire. Never assume an older binary
  can reopen changed data. Require an approved restore or forward recovery
  plan before an irreversible transition.
- Use fast checks during implementation where permitted. Group costly checks
  on a stable candidate. Repeat evidence affected by changed dependencies,
  configuration, environment or inputs. Honor every required release gate.
- Track production logic, supporting scripts, tests, generated files and docs
  separately. Count new plumbing and adapters in the total cost. Formatting,
  moving files, deleting scenarios or shrinking evidence cannot establish a gain.
- For performance claims compare repeated runs on matched inputs and environments.
  If variation spans the proposed savings, record the result as inconclusive.
  Further investigation needs a plausible decision it can change.
