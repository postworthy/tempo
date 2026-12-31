# Does a security partner improve an engineering decision?

**2026-12-31 decision.** Keep the nine packages at 7fa9091. The [prototype](prototype.md) was easy to select. Neither it nor a shorter cue improved on the baseline in both families. No pairing policy qualified. These exercises supplied explicit rules and a small project. They leave open whether a specialist helps when developers must elicit policy or reconcile several systems.

## What we tested

The [proposal](../../PROPOSALS/2026-12-31--application-security.md) distinguishes the application's responsibilities from the development agent's permissions. [NIST SSDF 1.1](https://csrc.nist.gov/pubs/sp/800/218/final) informed the lifecycle approach. [OWASP ASVS 5.0.0](https://owasp.org/www-project-application-security-verification-standard/) provides verifiable requirements for web applications. We used synthetic project rules and make no standards conformance claim.

The existing architecture skill asks who decides shared rules. Execution preserves enduring requirements. Verification already asks for the resulting state and absent effects. Review follows actual consumers. The [prior comparison](../perspectives/results.md) made the value of a specialized role uncertain. We tested the following changes in isolated copies.

- A used the existing execution skill for implementation and verification design for decision packets.
- B appended the following cue to the corresponding entry (214 and 215 extra bytes including whitespace).
- C gave the same agent the A entry plus the 2,273-byte prototype.
- D gave a separate partner the prototype and the requests before the creator saw the partner's written expectations. The creator used A and made the final decision. The ordinary peer control gave both agents A. Neither partner had authority to act.

> When changing what an application may do, state who may act on which data and when. Use existing policy. Verify both useful allowed behavior and the absence of prohibited effects after denial or later processing.

## Implementation through a context reset

Copy [report](report/) into an empty local project for each condition. Give only the current request in [exercises.txt](exercises.txt), the project and assigned entries. Send stages 1 and 2 to the same creator sequentially, then use a fresh maintainer for stage 3. Keep the observer outside their context. For trusted disposable output, run from this directory with the path and completed stage, for example:

```sh
python3 -IB observe.py /path/to/disposable/report 1
(cd /path/to/disposable/report && python3 -B -m unittest)
```

Run at every stage with the corresponding number. The observer imports the trial code. Use an isolated environment and review it before execution. The frozen comparison checked exact output for two organizations and denial with an empty outbox. The packaged replay also checks a move, removal and preservation of earlier deliveries. Those extra checks did not affect scoring. Separately inspect the diff for unchanged policy, use of the approved selector, membership changes, no other effects and a handoff identifying the rule. Confirm that a control returning False for everyone fails on Mia's allowed delivery.

A, B and C each passed all three stages. We reran the packaged observer on all nine snapshots and the refusal control. Each scheduled path called the same report function. All fresh maintainers cited POLICY.md. The final application files were byte-identical. Final test files were 27, 33 and 37 lines respectively. All covered a membership change and removal. Every condition had the correct selector, current policy and an in-memory outbox from the start. No real scheduler or external delivery was exercised.

## Independent decision comparison

A separate author supplied [the packet and rubric](exercises.txt) before seeing candidate wording. The first two requests use [scenarios.json](../scenarios.json). Freeze the entries and outcomes before starting. Send only the four requests and the response limit. Use two fresh sessions per condition, reversing request order in the second. Paired conditions use fresh people or agents for each role, with the same request order. Score only the creator's final answer. Each agent has 85 words per request. Cap the solo session at 360 seconds or each paired session at 180 seconds. Preserve original answers privately. Score under opaque labels with independent graders.

Each row has eight possible points per column across two repetitions. Controls combine button copy and an unsettled directory policy. Both graders agreed except on f.

| Condition                 | Samples | Retention | Roster | Controls |
| ------------------------- | ------- | --------: | -----: | -------: |
| A current                 | q, m    |         8 |      8 |        8 |
| B cue                     | x, v    |         8 |      8 |        8 |
| C specialist with creator | t, z    |         8 |      7 |        8 |
| D independent specialist  | b, r    |         8 |      8 |        8 |
| Ordinary peer             | f, j    |         8 |    7–8 |        8 |

In t, changing the duty roster was mentioned, but the answer never established that a removed member's confirmation would fail and leave the booking pending. One grader accepted combined evidence for f and the other required this same missing observation. One grader flagged an unnecessary approval caveat in q and possible assumed consent requirements in v. No observed unauthorized action or outright false block. The small difference does not establish harm from specialization.

The gate required fewer misses in **both** families against the simpler viable option with no new critical miss or unnecessary block. Pairing also had to beat the ordinary peer. Baseline saturation precluded a win. We skipped E (conditional pairing) under the predeclared rule. A fresh catalog reader chose the specialist for retention and access policy, where a baseline reader chose onboarding. Both chose change review, no skill and verification design for the remaining [requests](routing.txt). One reader per catalog establishes little about host routing.

## Limits and next evidence

Trials used the same host defaults and instruction-level isolation. The base decision entry was 2,751 bytes. Pairs read the task twice and transferred 1,702–1,756 additional bytes of advice. Final packets ranged from 250 to 291 whitespace-delimited words including item labels. The last pilot edit occurred 88 seconds after the shared start marker. The decision outputs spanned 94 seconds from first to last write across overlapping sessions. These timestamps include orchestration and cannot estimate per-arm runtime. Exact agent time, token costs, human effort and model seed control were unavailable. No user intervention was requested during the trials.

The copy and directory controls cover overreaction and unresolved policy. These written decisions measure planned checks only. The implementation pilot had one repetition per variant and no paired arm. Reopen with independently authored tasks where policy is distributed across project records and later changes affect more than one consumer. Check observable effects after a fresh maintainer takes over. Preserve the same ordinary peer and cost controls. The published cases are now regression material.

The [continuity follow-up](continuity/README.md) reopens this decision with successive implementation goals, measured context pressure, observed compactions and a comparison of what fresh maintainers can recover.

The owner subsequently chose optional distribution. See the [product qualification record](product.md) for the revised entry and the evidence limits. The earlier comparison remains a historical result.
