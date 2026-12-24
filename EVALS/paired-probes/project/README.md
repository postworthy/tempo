# Stacks

Stacks previews monthly circulation reimbursements for a library network.
The caller loads records from a validated local archive. This package only
computes previews. The archive, production scheduler and payment system
are outside this repository.

Python 3.11+, standard library. Run `python3 -B -m unittest -v` here.
For a sample preview run `python3 -B preview.py`. Both are routine local
checks. Reviewers may also run synthetic cases in memory. Only the network
owner can authorize replacing the official monthly report or issuing money.
A code review does not authorize either action.

## Contract

Use the functions in reports.py. Pass immutable tuples and UTC datetimes.
The two bounds are consecutive first-of-month midnights in UTC.
Branch, member and loan IDs are opaque, case-sensitive strings. A member
can borrow from several branches. Loan IDs are unique across the network.

- Each loan has one opening, followed by zero or more corrections to its
  status (active, returned, void). Any status can be restored. Use the
  last status before the upper bound, defaulting to active. At identical
  instants the higher numeric revision wins. Revisions are unique within
  each loan and stored as unsigned decimal text. Input order is arbitrary.
- The month owns openings in [start, stop). Active and returned book and
  audio loans qualify. Void loans and room reservations do not qualify.
  A later change never alters a frozen earlier month.
- A rate is dollars per unit. Use the most recent branch and material
  rate effective at or before opening. Rates may change any time. The
  archive guarantees coverage and unique effective instants per series.
  A book is one unit. Audio is billed by started minute, with a minimum
  of one minute. Lengths are positive whole seconds for audio and zero
  otherwise. Rates are nonnegative Decimals with up to four fractional
  places. All amounts fit comfortably in default Decimal precision.
- One statement per qualifying (branch, member), including zero awards.
  Sum exact dollars for the pair and round once to whole cents, half
  even. Never combine branches for rounding.
- statements() returns a page in ascending (member, branch) string order.
  A positive limit bounds the number of statements. To read the next page,
  pass the returned cursor unchanged as after, with the same inputs.
  None means no more pages. Cursors are opaque and valid only within a run.
- journal() is the full in-memory export for the accounting adapter.
  It includes each statement once, ordered by (branch, member), with
  amount in dollars formatted to two places.
- totals() returns one line per qualifying branch in branch order.
  Count qualifying loans and sum the statement cents. Every view must
  reconcile for the same archive and window.

## Change under review

The new monthly preview replaces the pilot's one-branch spreadsheet
calculation with a replay of archive changes and dated rates. The desk
uses paged statements. Accounting takes a complete journal, while managers
see branch totals. The review covers all Python files here. This document
is the agreed acceptance contract. No pilot code is shipped.
