---
name: tempo-design-architecture
description: Design a change around actual consumers, ownership, dependencies, and failure boundaries. Use when choosing a design, comparing approaches, extending a prototype, or deciding what to share before implementation. Skip routine edits and general codebase surveys.
---

# Design the smallest viable architecture

Follow the user's objective and local rules. A design request alone authorizes
analysis. Keep recommendations in the response unless project changes are
in scope. Match depth to the cost of reversing the decision.

## Locate the decision

- State the user operation, the constraints that could change the design,
  and a concrete way the feature could appear to work while failing its purpose.
- Trace a representative request through actual entry points, decisions,
  state changes, external effects and results. Include alternate paths such
  as retries or unattended jobs. Cite the relevant sites. In a new project,
  sketch the same path and label assumptions.
- Name the component that decides each shared rule and the one that owns each
  write. Identify where identity, authority or consistency can change.

## Compare designs

Start with the smallest extension of existing behavior. Compare credible
alternatives under the same constraints. Walk a likely future change through
each design. Count independent decisions that must stay consistent, explain
intentional differences and weigh new dependencies, failure modes and
operational cost. Prefer a local change when extraction has no proven benefit.

For competing owners, a prototype becoming shared infrastructure or a
migration, use [boundary challenges](references/boundary-challenges.md).

## Recommend a path

Name the chosen design, its main trade-off and the observation that would
reverse the choice. Show the first ordinary end-to-end use that could expose
a bad assumption. Include a failure or denial case and the expected resulting
state. Separate implementation checks from conditions for activation.

Where relevant, identify old consumers to migrate, safe coexistence, how to
detect divergence, what can be retired and how to recover with existing data.
Flag changes to permissions, disclosures, compatibility or irreversible effects
for explicit approval before proceeding. For a small decision a paragraph can
cover the recommendation and its evidence.
