---
name: tempo-design-verification
description: Design tests and acceptance evidence proportional to risk and cost. Use when choosing checks, challenging whether a passing result proves a claim, or scheduling expensive qualification. Skip routine execution of an already selected test command.
---

# Design evidence for a decision

Identify the decision the evidence must support. Discover local instructions,
existing tests, commands, fixtures and mandatory gates. Preserve those gates
and their required timing. Designing a check grants no authority to run it.

## Connect the claim to an observation

1. State the smallest useful user outcome and the consequence of being wrong.
   Name the inputs, starting state, real entry point and observable result,
   including effects that must be absent. If the contract is unsettled,
   explore a distinguishing example and confirm the intended behavior
   before turning the current output into a regression test.
2. Identify an incorrect implementation that could still pass. Choose an
   independent expectation and a negative control that should fail for the
   intended reason. When several records contribute, identify which controls
   eligibility, which supplies each value and when each applies. Test a case
   where they disagree. For consequential operations check resulting state,
   authority, replay and interruption where applicable.
3. Select the least costly check that distinguishes the outcomes. Identify
   what a fixture omits and where the actual dependency, client or environment
   must be exercised. Turn recurring critical checks into reproducible
   acceptance operations when implementation is authorized.

For protected operations, pair an allowed result with the nearest denial.
Check final effects under the applicable policy, including delayed work.

## Sequence the evidence

Run focused checks during authorized iteration. Group related changes before
expensive integration or hardware runs when the project permits. Specify
which checks must precede implementation, acceptance or activation. Keep
independent safe work moving while a scarce resource is occupied. If repeated
test infrastructure work adds no decision-relevant evidence, reassess the
smallest useful demonstration before expanding it.

For uncertain test boundaries, costly runs, reuse or misleading comparisons, see
[evidence challenges](references/evidence-challenges.md).

## Deliver the strategy

For each material claim give the check, expected observation, failure control,
when to run it and remaining uncertainty. Use project commands where known.
Distinguish proposed checks from observed results. Record actual evidence
against the tested candidate and environment. Separate failed behavior from
blocked or skipped checks. An unverified requirement remains open.

Use isolated inputs and respect project boundaries. Require explicit authority
for sensitive data, spending, external actions, destructive tests or production
effects. Reconcile an ambiguous external result before considering a retry.
