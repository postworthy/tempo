# Challenge the diagnosis

## Separate competing explanations

If a user loses a newer selection when a slow response arrives, compare
an isolated request with two requests completed in reverse order. Record
the visible state and persisted value separately. This can distinguish
UI replacement from stale writes. A test that always waits for the first
request cannot expose the race.

For intermittent failures, preserve timestamps, environment, candidate,
workload and resource contention. Compare successful and failed trials.
Use deterministic ordering or controlled fault injection in an isolated
fixture where authorized. Avoid rerunning an expensive suite when a
smaller observation can distinguish the causes.

## Explain why it escaped

- Did the original criterion allow an unusable result?
- Did the test bypass a real entry point or assume a particular environment?
- Did implementation and test share a faulty assumption?
- Did competing jobs mutate the same state?
- Did a successful retry or recovery hide the initial failure?

A passing retry shows one attempt worked. Recovery shows state was restored.
A correction needs evidence linking the failure to a cause and a regression
that would reject the prior behavior. Reliability requires representative
repeated observations against a defined target.
