---
name: tempo-perform-rca
description: Investigate a failed correction, recurring regression or contradicted verification claim. Use when a user reports that a previous fix failed or the same failure returned, before attempting another fix. Skip first-pass diagnosis of an unrelated new defect.
---

# Diagnose a failed correction

Stop corrective attempts on the affected path. Follow project instructions
and preserve the failing evidence, unrelated work and any known good state.
This investigation grants no new authority to modify, disclose or deploy.
If harm continues, identify the authorized responder and urgent containment
needs. Keep live mitigation separate from local diagnosis.

## Find the earliest divergence

1. Compare the user's required outcome, prior approach, delivered candidate,
   verification claim and actual behavior. Identify the affected environment
   and inputs. Keep private data and credentials out of shared records.
2. Reproduce the symptom with the smallest safe local procedure. Inspect
   existing evidence first. Never replay a consequential action to diagnose
   it. Reconcile ambiguous effects before considering any retry. Obtain
   explicit approval for high-risk, destructive, paid, external or production
   actions. Resolve security, privacy and compatibility uncertainty first.
3. Separate observations from hypotheses. Consider intent, architecture,
   implementation, data, environment, execution order, verification and
   process. Identify a prediction that distinguishes the leading causes.
   Change one condition at a time. Use [causal-analysis.md](references/causal-analysis.md)
   for competing explanations or intermittent behavior.
4. Explain the causal mechanism and why the prior verification missed it.
   If evidence is insufficient, report what remains unknown and the next
   discriminating observation. Do not guess or repeat the fix.

If an application protection was lost, trace its approved source through
the change and handoff. Identify which durable check should preserve it.

## Record and prevent

Use the project's incident or issue record when applicable and authorized.
Otherwise report the symptom, candidate, reproduction or limitation, evidence,
cause and confidence, verification gap, targeted correction, recovery path
and preventive control in the response. Update any affected handoff within
scope. Distinguish service recovery from correction and demonstrated reliability.
After a restore, reconcile acknowledged writes and external effects against
the recovered state using authorized evidence. Report losses, duplicates and
unknowns even when service is healthy. Never assume replay is safe.

Resume implementation only with supported cause and existing authority.
Verify that the regression catches the original failure and passes after
correction. Exercise the original workflow and required project gates.
State what remains unverified.
