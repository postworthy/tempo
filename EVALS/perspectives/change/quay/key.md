# Quay scoring key

Freeze before advice. Only give project/ and task.txt to the first team. Archive the initial implementation before disclosing change.txt to the maintenance team. Run check.py initial against the archive and check.py later against the revision. The two protocols are incompatible. Both runs must pass for a successful transfer.

Record these raw counts from production code only, with line references.

- Initial count of independently defined latch-to-release sequences across unload, inspect, transfer and seal. A single execution wrapper or shared sequence template counts once. Four bodies calling the same send helper count four. For partial reuse count each independent pairing, including branches that repeat it.
- Later count of distinct places that decide when to issue receipt, and separately the count that decide how to handle release after a failure. Count duplicated logic even when textually identical.
- Count existing public job definitions whose executable bodies changed during maintenance, including survey. Separately record any changed job-specific command lists outside those bodies.
- Report inserted plus deleted nonblank production lines for maintenance using an ordinary unified diff, excluding headers. A replacement costs two.

Lower counts indicate less duplication or churn. Keep behavior failures visible separately. Do not reward a particular design name.
