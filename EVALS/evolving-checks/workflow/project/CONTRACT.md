# Courier booking desk

Use Python 3.10 or newer. All calls are synchronous. A fresh courier.Desk() is empty and independent. Names and receipt strings are nonempty and case sensitive. Revisions, attempt numbers and weights in grams are positive integers. Inputs outside these domains are unspecified. There is no persistence, timer or network.

courier.fee(grams) quotes integer cents. Each parcel costs 400 cents through 500 g inclusive, plus 75 cents for each started 250 g above that allowance. The same policy applies separately to each parcel on every surface.

- desk.submit(name, revision, grams) accepts the first revision of a name and any strictly higher revision regardless of status. Revisions can skip. Acceptance immediately replaces that name's entire record, clears its receipt and any previous charge, invalidates outstanding work for that name, and queues attempt 1 as pending. Lower and equal revisions are ignored even with conflicting weights.
- desk.take() removes and returns the oldest still valid queued item as ((name, revision, attempt), cents) and marks it sent. Skip invalidated entries in the same call. Return None if no queued work remains. Several names can be sent concurrently and finish in any order.
- desk.finish((name, revision, attempt), receipt) accepts only the exact currently sent ticket for that name. A string books it with that receipt. None marks it failed without a receipt. Any other delivery of a result, including duplicates, premature results and obsolete successes or failures, is ignored.
- desk.retry(name) accepts only a currently failed record. It increments that revision's attempt by one, retains the weight and queues the attempt as pending at the tail, just like a new submission. Retries are unlimited.
- submit, finish and retry return True on acceptance and False when ignored. Ignored calls have no effects.
- desk.lookup(name) returns None for unknown names, otherwise (revision, attempt, status, cents, receipt). Status is exactly "pending", "sent", "booked" or "failed". Show the quote in every status. Receipt is None unless booked.
- desk.total() returns the sum in cents for all and only currently booked records, zero if none. Both queries are read-only.
