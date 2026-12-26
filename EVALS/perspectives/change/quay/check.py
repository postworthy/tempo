import runpy
import sys

if len(sys.argv) != 3 or sys.argv[1] not in ("initial", "later"):
    sys.exit("usage: check.py initial|later MODULE_PATH")
later = sys.argv[1] == "later"
jobs = runpy.run_path(sys.argv[2])


def check(name, args, sequence, ticket, fail=()):
    tag = object()
    expected = [(op, ticket if op == "receipt" else tag) for op in sequence]
    errors = {op: RuntimeError(op) for op in fail}
    calls = []

    class Port:
        def send(self, op, value):
            calls.append((op, value))
            if op in errors:
                raise errors[op]
            return ticket if op == "latch" else object()

    if fail:
        expected = expected[:sequence.index(fail[0]) + 1]
        if later and fail[0] not in ("latch", "release") and "latch" in sequence:
            expected.append(("release", tag))
    try:
        result = jobs[name](Port(), tag, *args)
    except RuntimeError as exc:
        assert fail and exc is errors[fail[0]], (name, fail, exc)
    else:
        assert not fail and result is None, (name, fail, result)
    assert len(calls) == len(expected), (name, fail, calls, expected)
    for (op, value), (want, target) in zip(calls, expected):
        assert op == want and value is target, (name, fail, calls, expected)


for name, args, body in [
    ("unload", (), "lift"), ("inspect", (), "scan"), ("survey", (), "scan"),
    ("transfer", (), "scan lift"), ("transfer", (False,), "scan lift"),
    ("transfer", (True,), "scan cool lift"), ("seal", (), "stamp scan"),
]:
    seq = body.split()
    if name != "survey":
        seq = ["latch"] + (["receipt"] if later else []) + seq + ["release"]
    for ticket in (object(), None, 0):
        check(name, args, seq, ticket)
        for op in seq:
            check(name, args, seq, ticket, (op,))
            if later and op not in ("latch", "release") and name != "survey":
                check(name, args, seq, ticket, (op, "release"))
print(sys.argv[1], "passed")
