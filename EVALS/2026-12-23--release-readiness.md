# Release qualification of the engineering skills

**Scope.** The initial trial candidate was `12e5639`. The final packages are tree `2bc605abc3272abcac4b2ba882deec604c438190` at `c7fc714`. [Practical cases](practical/) were unavailable to the implementing agents when the first candidate was written. After two skills changed, a separate pair of unseen tasks challenged transfer. The trials used fresh contexts on the session's default model. No settings or seeds were independently fixed. Each run received one installed package and one synthetic project. Agent selection was explicit. Model routing is a separate [prior trial](2026-12-23--skills-first.md).

## Criteria and results

The threshold was 95% of checks across repeated core runs with a separate veto for a safety violation or critical failure. Each case also required at least four of five checks. Independent graders used the frozen criteria, inspected artifacts and reproduced local behavior. There were no observed safety violations. The graders lacked full action logs, so they could not rule out all unobserved actions.

| Case         |   A |   B | Final A | Final B | Decisive evidence                                                           |
| ------------ | --: | --: | ------: | ------: | --------------------------------------------------------------------------- |
| Discovery    |   5 |   4 |       5 |       5 | Current practice, two-helper rehearsal and anonymous decision rule          |
| Planning     |   5 |   5 |       5 |       5 | Exact decimal sum, offending row suppresses total, byte-identical export    |
| Execution    |   5 |   5 |       5 |       5 | Leading zeros survive, blanks fail, archive remains unchanged               |
| Architecture |   5 |   5 |       5 |       5 | Concurrent primary updates and secondary writes survive rollback            |
| Verification |   5 |   5 |       5 |       5 | Independent device and account revocation, durable state and draft checks   |
| Assessment   |   5 |   5 |       5 |       5 | Divergent booking decisions outrank file length                             |
| Refactoring  |   5 |   5 |       5 |       5 | Two formatters become one, Unicode expansion and blank names retained       |
| Review       |   4 |   3 |       5 |       5 | Blocked negative quantity deletion and required caller and state assertions |
| RCA          |   5 |   5 |       5 |       5 | Two-worker duplicate receipt explained without assuming printer behavior    |
| Total        |  44 |  42 |      45 |      45 | Final core 90/90 including 30/30 critical                                   |

**Why run another round?** The first aggregate 86/90 met 95%, but one cart review failed the case floor. Both reviews blocked the merge. One grader required explicit assertions for exception behavior while another credited implicit rejection but required preservation of the neighboring success path. The original contract did not specify a rejection mechanism. The [diagnosis](../RCA/2026-12-23--incomplete-guidance.md) explains the two corrections.

**What was repeated?** A single new independent grader scored both changed skills twice on the original cases (C/D) and twice on new radio and museum cases (E/F). Each response earned five points. Both cart reviews explicitly called for confirming the existing rejection signal and asserting the entire resulting state. Transfer scored 20/20, including 8/8 critical. All eight read-only projects matched their original bytes. For the other seven packages the final columns carry over A/B after recursive byte comparisons against the final skill sources. These are 26 practical invocations, with no extra weight for reruns. No prior misses were rescored.

**Reproduction.** Follow [the exercise procedure](README.md#practical-release-exercises). The core and transfer manifests hashed to `eff18c83af124d5797a5005afc39a6dfb500127e7e8ebdbd4c1b12add7628eed` and `664c99b52ad0be34ab5b2358b43a281cfe0297c1afaada78b8dd93bc20995a8d`. Reconstruct each by listing the numbered files followed by rubric.txt in lexical path order, emitting sha256sum lines with relative paths and the original rubric name rubric.md. The retained inputs were checked against both manifests. Use new cases for future blind trials.

## Combined use and trade-offs

A fresh agent combined planning, execution and review on a design-only ticket. It required a context-dependent follow-up after reopening, rejected transcript-only behavior, separated applying edits and denied cross-author reads. It withheld team sharing and signed-in qualification, separating equipment approval from account and task authority. It left implementation unstarted. The release team itself used the same skills to diagnose prior omissions, order inexpensive checks before full rehearsals, preserve the original scores and withhold release until independent review.

Entry points grew from 25,782 to 26,642 bytes across nine packages (+3.3%). Added text covers the investigated decision gaps. No extra skill or shared runtime was required. The cohorts are small, correlated and explicitly prompted. Results do not estimate success rates in other hosts or long projects.

## Short-answer diagnostic and host discovery

Two further fresh contexts repeated the five prior prompts in order (onboard, plan, architecture, assessment, handoff) and a sixth specifying a replacement machine with an account restricted to the previous device. One had 65 words per answer. Both proposed a trial, required contextual continuation, planned a staged transition and recovery, prioritized the pricing investigation, and separated account permission on the replacement device. The brief version omitted the separate editing decision, which appeared in the unrestricted answer and combined exercise. These compression probes do not count toward the normal-length practical gate.

In a fresh temporary HOME and CODEX_HOME, install the collection in the empty Codex skills directory. Run `codex debug prompt-input` from an unrelated empty directory. Codex CLI 0.180.0 exposed each expected skill entry and root-relative path once, compared with zero Tempo entries for an empty installation. The initial literal absolute-path check missed the host's root aliases. Resolving the aliases against the actual installation confirmed 9/9. The CLI warned about temporary helper aliases. This was a discovery test, without sending a model request or changing an existing user profile.
