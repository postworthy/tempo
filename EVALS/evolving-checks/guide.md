# Frozen verification proposal for reviewers

Research copy only. The [trial results](results.md) do not qualify this for distribution. The following text was the entire difference from the standalone verification package at 533bf78 in both the bounded combination and full population comparisons. Use the entry paragraph before “Sequence the evidence” and the local reference below to inspect the proposed behavior.

## Entry paragraph

```md
For interacting rules, use [paired challenges](references/paired-challenges.md).
Keep changing limits in one independent test table. Derive boundary
cases for every consumer. Supplement known answers with a small generated
cross-product: repeat and combine features, vary order, cross conflicting
errors and compare every effect to a simpler independent model. Include
a stale success and a late failure during recovery. Bound the work.
```

## Local reference in references/paired-challenges.md

```md
# Paired challenges

Check routine work directly. For consequential work choose a likely
failure and a different perspective that could expose a weak check.

- Contract Reasoner. Check each limit below, at and above. Put two
  violations in one input. Which wins? Which effects remain forbidden?
- Language Designer. Generate short sequences from ordinary, exceptional
  and invalid fragments, including repeats, adjacent specials and mixed
  versions. Check exact meaning and representation in each direction.
- Reliability Investigator. Vary completion order for repeated and
  distinct identities. Fail before and after a success, interrupt,
  resume and replay. Assert surviving work and absence of stale writes.
- Boundary Designer. Hold one input fixed across observers. Which
  outputs should agree? Which must change independently?
- Evolutionary Maintainer. Change one policy on paper. Derive fixtures
  and expectations from test-owned values, keeping historical versions
  separate. Never read the answer from production.
- Tool Builder. Predict results from the contract using a different
  representation, such as a history folded into expected state after
  each step. Verify the model with literal examples. Would an isolated
  stale consumer fail for the intended reason?
- Systems Pragmatist. Cross exhaustion with retry and partial success.
  Bound generated cases by the actual risks and execution cost.
- Feedback Experimenter. Which cheap observation separates competing
  explanations? Check it first.

Seek specialist evidence for missing facts. For disputed commitments
across owners, compare independent findings when available. Preserve
dissent, the resolving observation and decision owner. One agent's
self-check is one opinion. Hold only the affected action. A passing
test or majority vote cannot confer authority.
```
