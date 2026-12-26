# Workshop group requests

Call workshop.assess(size, *, cancelled=False, closed=False, duplicate=False, clash=False).
Size is a proposed group of 1 through 24 people (integer). The four flags
are independent booleans. All combinations can occur on an existing request.
Inputs outside this domain are unspecified.

The group limit is 8. Return a tuple (status, spare, excess).

- Status is the first applicable reason in descending priority. Use "cancelled"
  for a cancelled workshop, "closed" for closed registration, "duplicate"
  for a duplicate request, "clash" for a timetable clash, then "oversize"
  for a group above the limit. Otherwise return "eligible".
- Spare counts how many more people would fit within the group limit.
- Excess counts how many would have to leave to meet the group limit.

Both counts are nonnegative and describe the proposed group even on refusal.
