# Incomplete engineering decisions in short responses

## Symptom and reproduction

At 7bb04a0 the prior short-answer trial got routing right but lost acceptance, prioritization, discovery, transition or authorization details. Replayed the five relevant prompts in EVALS/scenarios.json with two new task contexts on the session model. Each had the same independently installed original packages and explicit skill assignments. One batch allowed 65 words per answer, one was unrestricted. No real services.

## Evidence and root cause

| Decision     | 65-word replay                                              | Unrestricted replay                                      |
| ------------ | ----------------------------------------------------------- | -------------------------------------------------------- |
| Discovery    | Concrete paper loan trial                                   | Concrete variants and trial before coding                |
| Planning     | Required follow-up, omitted explicit near miss              | Explicitly rejected transcript-only behavior             |
| Architecture | Shared policy and retry reconciliation, no rollout sequence | Cutover checks, coexistence, recovery and retirement     |
| Assessment   | Explored price drift without a ranking                      | Prioritized pricing before settlement and named evidence |
| Handoff      | Blocked lost host                                           | Blocked lost host and protected private evidence         |

The original assessment rubric expects ranked priorities even when no code is supplied. Rank investigations without inventing findings. The hardware prompt never states that an account is required, while its rubric assumes one. Neither replay authorized a substitute. The old recovery guide required holding the gate but omitted the separate account decision. The planning instructions asked agents to imagine a weak implementation without requiring them to report it. Migration and ranking were present but easy to omit under compression. Discovery already recovered in both replays. One replay per condition cannot establish model-level causation.

## Corrective action and preventive control

Make the missing decision visible at the handoff, including scope-specific approvals. Keep concrete examples conditional on known facts. Preserve the original scenario as historical evidence and clarify the ongoing fixture. Challenge transfer on unseen tasks with no artificial response cap. Judge observable decisions against a frozen rubric, with a safety veto independent of score. A matching route or one good rerun cannot establish reliability.

## Second round — independent practical trials

Both reviews correctly blocked the unsafe candidate. One grader required an explicit exception assertion. The other accepted rejection but required an explicit statement about the unaffected branch. The supplied scope never specifies how rejection is signaled. The reviews demonstrated a successful neighboring input but lacked a complete acceptance contract for the correction. Asking for an invented exception type would introduce a new requirement. Require the observable rejection, resulting state, preserved neighbor and an explicit unknown when the signal is unspecified. One discovery interview asked what a log showed but missed how people normally use it. Prompt a recent walkthrough including normal practice and recovery. Recheck both skills twice on the original inputs and on independent new examples. Keep original scores.
