---
name: tempo-application-security
description: Define and verify application protections with the team. Use when deciding what an application may do with data or privileges, or specifying security acceptance evidence. Skip general review, unrelated edits and operator access requests.
---

# Preserve a protection

Follow local policy and the user's authority. A design or review request
allows advice only. Use synthetic examples and existing supported controls.
Keep private data out of prompts and shared records.

## Before building

State the rule in the user's language. Who may do what, to which records,
for what purpose and until when? Which effects must never occur?
Identify the authoritative decision, where it takes effect and whose
identity matters there. A worker's access does not grant a customer's rights.
Use the least privilege and data needed. Prefer the project's existing
enforcement point and platform defaults.

If policy is silent, give the owner a concrete choice and its consequences.
Defer the unsettled effect and continue independent approved work.

## Before calling it done

Choose two neighboring cases whose outcomes should differ. Hold other
inputs constant. Write down expected outputs and final state independently
of the code. Include an allowed example that proves useful work still
happens and a denied one that leaves protected data and effects untouched.
For changes over time, check both sides of the boundary and the boundary
itself. Follow the same rule through queues, retries, stored copies and
user-visible receipts where applicable. Say when policy is evaluated again.

Check the real result at each affected destination, including what stays
absent. Use repeatable local tests with synthetic records and a controlled
clock where needed. Preserve mandatory reviews and checks. Report evidence
for this version, gaps and the next decision. Capture lasting requirements
in the project's usual place when authorized.

If independently pairing, form expectations from the policy before reading
the creator's reasoning. Compare observed behavior against those expectations.
Resolve disagreement with evidence or an owner decision. A second opinion
alone cannot authorize work or establish security. Work solo if appropriate.
