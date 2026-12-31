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
- Name who decides each shared rule and owns each write. Where can identity,
  authority or consistency change? If flags, timestamps or separate writers
  govern the same operation, trace which transitions are legal and what
  must survive a retry. Remove redundant state only if no valid distinction
  disappears.

When trust changes, locate the enforcement point and minimize privileges
and data crossing it. If available, use tempo-application-security for
unsettled protection requirements.

## Compare designs

Compare the smallest local extension with its strongest credible rival under
the same constraints. Walk a likely change through each. Count independent
decisions that must stay consistent and name what must stay different. Which
details can callers safely ignore? Who takes on new dependencies, review,
failure handling and operating costs? Keep it local unless a boundary earns
its cost. Propose a second implementation only if a cheaper comparison cannot
resolve a consequential uncertainty.

When operations compete, try both orders. If independent challenge could
change the choice, identify the disputed assumption and the cheapest
observation that would settle it. Preserve required reviews.

For competing owners, prototype reuse, migration or performance commitments,
use [boundary challenges](references/boundary-challenges.md).

## Recommend a path

Name the chosen design, its main trade-off and the observation that would
reverse the choice. Show the first ordinary end-to-end use that could expose
a bad assumption. Include a failure or denial case and the expected resulting
state. Separate implementation checks from conditions for activation.

When replacing a path, include a transition even in a brief recommendation.
Name the first consumer to switch, the parity check before moving others,
the signal to stop and how to restore service without losing new writes.
Keep supported paths until their consumers have migrated.
Flag changes to permissions, disclosures, compatibility or irreversible effects
for explicit approval before proceeding. For a small decision a paragraph can
cover the recommendation and its evidence.
