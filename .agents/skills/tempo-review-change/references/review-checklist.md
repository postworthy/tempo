# Challenge consequential changes

## Scope and candidate

- Which revision, working changes, dependency set and environment were tested?
  Do later edits undermine the result? Are unrelated changes, credentials,
  caches or operational records included?
- Is this an ordinary product path? Can a second consumer use the same
  capability without impersonating the first? Identify intentional differences.
- If comparing alternatives, summarize the shared behavior once and spend
  review time on differences that could change the decision. For a claimed
  simplification, walk a likely next change and identify any work shifted
  to callers, reviewers or operators.

## Evidence

- Use an independent expected result. For example, two receipts with the
  same missing balance can compare equal. Require the expected balance,
  fields and types, then challenge either side and both together.
- Test interruption, stale inputs, duplicate delivery and concurrent changes
  when relevant. Separate success on fixtures from installed or live results.
  A recovered attempt can leave the original reliability defect open.

## Risk and recovery

- Trace authorization across each reachable entry point. Look for changed
  trust, widened permissions, private disclosure and ambiguous accounting.
- Check migration from an actual supported baseline, compatibility during
  transition, preservation of historical decisions and restoration of a
  compatible application and data pair. Identify abort criteria and any
  effects that require compensation.
- Include operator instructions, observability and unresolved dependencies.
  Check the project's own release controls and independent review requirements.
- For release readiness, trace the reviewed revision through trusted build
  records to the exact tested artifact and authorized target. If delivery
  is claimed, match the observed artifact too. Flag missing or conflicting
  evidence even when version labels agree.
