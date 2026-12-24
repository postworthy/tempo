# Reasoning about change cost

## Compare decisions

Suppose a customer wants the report retention period to change from 30 to 45 days.

| Path                 | Decision to locate              | Evidence to inspect                |
| -------------------- | ------------------------------- | ---------------------------------- |
| Interactive download | Whether an artifact has expired | Boundary tests, server handler     |
| Scheduled cleanup    | When deletion becomes eligible  | Job query, retry policy, clock     |
| Audit export         | Whether a hold overrides expiry | Retention agreement, access checks |

If download and cleanup independently compute the same expiry, an inconsistent
edit could delete a downloadable item. Check whether both use the same start
event, timezone and inclusive boundary. A hold may deliberately outlast user
access. Preserve that separate decision. A shared expiry calculation may help
without changing who can read, retain or delete an artifact.

An adapter forwarding an already computed deadline adds no independent expiry
rule. Five references to a constant might represent just one change site.
Conversely, one function with different policy branches can contain many.

## Calibrate a recommendation

- **Cost:** Cite a real consequence such as one missed caller in a previous
  change, repeated multi-component edits or a silent mismatch in a denial path.
  When history is unavailable, label a predicted consequence as a hypothesis.
- **Coverage:** Record the sample and exclusions. Keep generated, vendor,
  production, test and documentation counts separate. Inspect representative
  checks, including how they derive the expected result.
- **Trade-off:** Compare retaining, correcting locally and sharing. Who would
  absorb new dependencies, migration, review or coordination work? A long
  function might keep one invariant intact. Short helpers might expose an
  order every caller must reconstruct. Check whether a named operation lets
  readers predict effects without tracing its internals. Navigation counts
  alone cannot demonstrate comprehension.
- **Decision:** A high-impact mismatch with direct evidence deserves earlier
  attention than an attractive size reduction with uncertain benefits.
  Do not infer runtime performance from line counts or complexity alone.
