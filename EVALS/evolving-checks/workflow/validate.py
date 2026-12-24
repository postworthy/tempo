from challenge import correct, variants
from types import ModuleType
import sys
import random


def load(files):
    mod = ModuleType("courier")
    sys.modules["courier"] = mod
    exec(files["courier.py"], mod.__dict__)
    return mod


def checks(m, b, s):
    def sent():
        d = m.Desk()
        d.submit("a", 3, 100)
        d.take()
        return d

    def done(receipt=None):
        d = sent()
        d.finish(("a", 3, 1), receipt)
        return d

    def again():
        d = done()
        d.retry("a")
        d.take()
        return d

    yield "equal_conflict", sent().submit("a", 3, 101), False
    yield "late_after_failure", done().submit("a", 2, 100), False
    yield "closed_forever", done("X").submit("a", 5, 100), True
    d = done("X")
    accepted = d.submit("a", 5, 100)
    yield "receipt_leak", d.lookup("a")[-1] if accepted else None, None
    d = m.Desk()
    d.submit("a", 1, 100)
    d.submit("a", 3, 100)
    yield "queue_hole", d.take(), (("a", 3, 1), 400)
    d = done()
    d.submit("b", 1, 100)
    d.retry("a")
    yield "priority_retry", d.take(), (("b", 1, 1), 400)
    d = sent()
    d.submit("A", 3, 100)
    d.take()
    yield "overlap", d.finish(("a", 3, 1), "Y"), True
    d = m.Desk()
    d.submit("a", 3, 100)
    yield "unsent", d.finish(("a", 3, 1), "Y"), False
    d = sent()
    d.submit("a", 5, 100)
    d.take()
    yield "old_revision", d.finish(("a", 3, 1), "Y"), False
    yield "old_attempt", again().finish(("a", 3, 1), "Y"), False
    yield "late_failure", done("X").finish(("a", 3, 1), None), False
    yield "retry_inflight", sent().retry("a"), False
    d = again()
    d.finish(("a", 3, 2), None)
    yield "retry_once", d.retry("a"), True
    d = again()
    d.submit("a", 4, 100)
    yield "carry_attempt", d.lookup("a")[1], 1
    yield "base_edge", m.fee(b), 400
    yield "step_edge", m.fee(b+s), 475
    d = m.Desk()
    d.submit("b", 1, b+1)
    yield "dispatch_floor", d.take()[1], 475
    d.submit("a", 2, b+s+1)
    yield "display_cap", d.lookup("a")[3], 550
    d = done("X")
    d.submit("b", 3, 100)
    d.take()
    d.finish(("b", 3, 1), "Y")
    yield "combined_fee", d.total(), 800
    yield "pending_charge", sent().total(), 0


for later, b, s in [(False, 500, 250), (True, 800, 200)]:
    mutants = variants(later)
    for label, files in {"correct": correct(later), **mutants}.items():
        failures = {name for name, got, expected in checks(load(files), b, s) if got != expected}
        assert (not failures if label in ("correct", "valid") else failures == {label}), (label, failures)
    rng = random.Random(321)
    desks = [load(files).Desk() for files in [correct(later), mutants["valid"]]]
    for i in range(5000):
        name = rng.choice("abc")
        record = desks[0].lookup(name)
        rev, attempt = record[:2] if record else (1, 1)
        action, args = rng.choice([
            ("submit", (name, rev+rng.randrange(3), rng.randrange(1, 3000))),
            ("take", ()), ("finish", ((name, rev, attempt), rng.choice(["Y", None]))),
            ("retry", (name,))])
        a, c = [getattr(d, action)(*args) for d in desks]
        assert a == c and desks[0].total() == desks[1].total()
        for n in "abc":
            assert desks[0].lookup(n) == desks[1].lookup(n)
    print(later, len(mutants)-1, "witnesses verified")
