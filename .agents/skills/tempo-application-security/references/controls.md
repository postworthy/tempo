# Choosing controls

Use only the sections relevant to the decision. Follow the project's
approved policy and supported platform guidance.

## Access and delegated work

A signed-in person may still lack permission for a particular record.
Use the project's trusted identity and policy service at the component
responsible for the effect. Keep the scope of a worker's service account
separate from the authority of the person requesting the work.

For example, a club allows coordinators to send reminders while on duty.
If policy requires current permission at delivery, check it when processing
the queue. With synthetic members, demonstrate one expected reminder and
receipt. End the assignment before the next delivery. Expect no message
or success receipt. Verify a retry preserves that result.

## Information crossing a boundary

Choose the fields the recipient needs. Apply the same disclosure policy
to downloads, notifications, diagnostics and stored copies. Use the
platform's validation and safe output APIs for the destination. Keep
secrets in the project's managed secret store. Use supported libraries
and project defaults for protected transport and storage.

For an agent-assisted workflow, keep instructions from documents and
generated text separate from the user's authority. Limit tools to the
approved operation. Confirm consequential effects under project rules.

## Retention and recovery

Name the clock, units, start event, exceptions and owner of each copy.
Use a controlled clock to check just before, at and after the deadline.
Check what survives a hold and what resumes after release. Preserve
unrelated records. Cover retries and partial completion where relevant.

For example, a 48-hour extension to a 96-hour retention period gives
144 hours from capture. If a separate lock ends at hour 120 from capture,
the later deadline is 144. Waiving only the extension moves it to 120.
An approved decision should say which rule the waiver changes.

## When evidence is incomplete

A local simulation can establish a policy decision without proving how a
deployed service is configured. State the missing observation, who may
authorize it and which claim remains open. Do not initiate external checks
or disclose sensitive examples to fill a gap.
