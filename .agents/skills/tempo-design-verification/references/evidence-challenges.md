# Evidence challenges

## Match the check to what could break

- For a stable local rule, start with boundary examples. For many combinations,
  generate cases against an independent invariant. A round trip can hide
  matching errors in both directions, so include a known answer.
- If two writers can pass the same precondition, overlap their writes against
  an isolated real store and inspect the committed result. Sequential checks
  against a mock cannot establish concurrency safety.
- If success depends on interaction, follow the user through failure and
  recovery in the relevant client. A visible message alone cannot establish
  that a keyboard user can reach the field and continue.

## Break the comparison

Two versions can agree on an incorrect result. Define an independent
expectation from a required invariant, known example or manual calculation.

For a conversion of two kilograms to grams, check the output value of 2,000
and the unit. Try a result of 2,200 with a successful process exit. Supply
the same wrong value to both sides of a comparison. Confirm rejection at
the value check. A parser failure or unrelated timeout would leave that
check untested.

For denied operations inspect durable effects as well as the response. A
rejection after a write can look like a successful permission check. For
multiclient workflows, exercise the same operation through each supported
path and compare the resulting business state.

## Schedule a scarce environment

For a change to a restartable job, exercise the transition and its failure
control locally first. Test actual persistence across restart before relying
on the recovery claim. If final qualification needs a dedicated host, check
tool availability, inputs, capacity and the deployed candidate's identity
before reserving the long run. Serialize competing measurements. Track the
active run so a new session can collect it without triggering another.

After a change, trace which claims depend on the changed inputs. Reuse
evidence only where allowed and where relevant source, dependencies,
configuration, data, environment and test assumptions are demonstrably
equivalent. Rerun affected checks, required integrated gates and any check
whose applicability is uncertain. Preserve a failed attempt separately.
A recovered run establishes recovery. Reliability requires representative
repeated observations under defined conditions.

## Keep a useful handoff

Record a concise verdict per claim with candidate identity, environment,
command, result, exclusions and an evidence location accessible to the
intended reviewer. Distinguish durable records from temporary artifacts.
Keep sensitive material private. Where permitted, retain a sanitized summary
and reproducible procedure. Identify obsolete copies for authorized cleanup
while preserving unique evidence and required recovery material.
