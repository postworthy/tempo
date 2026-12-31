---
name: tempo-refactor-system
description: Improve an existing implementation while preserving its observable contracts. Use when asked to perform an approved refactor, consolidate duplicate rules, simplify dependencies or reduce measured maintenance cost. Keep assessment-only requests read-only. New features and incident diagnosis have different outcomes.
---

# Refactor a system

Make the next real change easier while preserving what users and callers rely on.

## Set the bounds

1. Follow local instructions. Establish the requested outcome, revision,
   local work, affected callers, exclusions, risk and granted authority.
   Preserve unrelated changes. Use the project's existing tools and records.
2. Identify the smallest reversible change and how to undo it in isolation.
   Confirm explicit approval for broad or high-risk work. Pause affected work
   for scope expansion, destructive actions, compatibility breaks, external
   effects, deployment or unclear security or privacy implications. A request
   for assessment alone grants no edit authority.
3. Define a meaningful improvement before editing. For example, a policy
   change should require editing one rule instead of three. Record how to
   measure it, the comparison inputs and what would invalidate the result.
   A local simplification may need only a short before-and-after explanation.

## Preserve behavior

- Trace all affected consumers, including indirect calls, background work,
  configuration and recovery. Separate shared rules from deliberate differences
  such as permissions, deadlines, billing, transaction boundaries and retries.
- If matching policies have unclear ownership, consider one plausible change
  to a single policy. Which callers must follow and which must stay fixed? Keep
  uncertain rules local. Prefer one owner for a shared promise. Extract
  mechanics separately only if they hide meaningful complexity. Check
  that a change to one rule leaves unrelated behavior and tests intact.
- Check evaluation order before combining guards. A caller may deliberately
  skip a lookup, validation or side effect. Test that skipped work stays
  skipped for supported inputs, or retain the caller's original guard.
- Capture existing outputs and side effects using focused checks on safe
  fixtures. Include a failure or denial case. Compare against an independent
  expectation where both implementations could be wrong. Record pre-existing
  failures. Separate changes to the intended behavior for explicit approval.
- For migrations, high-cost checks or uncertain savings, consult the
  [migration and measurement guide](references/migration-and-measurement.md).

When moving enforcement, verify the same permitted and denied effects
through each affected caller. Preserve deliberate differences in authority.

## Change and verify

1. Reuse an existing owner where practical. Start with a representative caller.
   Test the decision at the actual boundary. For consolidation, try a second
   distinct consumer early to expose false equivalence.
2. Migrate the remaining equivalent callers in reversible increments. Keep
   sequencing with the rule it protects. Extract a coherent operation when
   its callers can ignore the details. Avoid speculative frameworks, empty
   forwarding layers and permanent parallel implementations.
3. Check each changed path. Search for residual callers and obsolete branches
   before retiring superseded code within scope. Preserve required compatibility
   routes and recovery behavior. Stop on unexpected divergence and diagnose
   before retrying. Investigate a reported failed fix before another correction.
4. Run applicable integration and project-required verification on the final
   candidate. Compare the original workload and measurement against that
   candidate. Report unavailable checks and leave affected claims open.

## Decide

Report the baseline, measured change, surviving exceptions, regression evidence,
rollback and unresolved risk. If the gain is marginal, costs moved elsewhere
or checks fail, withhold completion. Explain the trade-off and propose the
smallest correction or scoped rollback. Never discard unrelated work.
