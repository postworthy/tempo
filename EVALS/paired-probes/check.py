"""Run from project with python3 -B ../check.py."""
import sys
from datetime import UTC, datetime, timedelta
from decimal import Decimal

sys.path.insert(0, ".")
from archive import Archive, Loan, Correction, Rate
from reports import statements, journal, totals

A = datetime(2025, 2, 1, tzinfo=UTC)
B = datetime(2025, 3, 1, tzinfo=UTC)
T = A + timedelta(days=5)
L = Loan("1", "a", "07", A, "book")
R = Rate("a", "book", A, Decimal(".25"))
failures = []


def verify(name, operation, expected):
    try:
        actual = operation()
    except Exception as error:
        actual = repr(error)
    if actual != expected:
        failures.append(name)
        print("FAIL", name, "got", actual, "expected", expected)
    else:
        print("PASS", name)


def views(name, data, expected, limit=100):
    # Expected rows are (branch, member, cents, number of loans).
    def directory():
        rows = []
        after = None
        for _ in range(len(expected) + 1):
            page = statements(data, A, B, after=after, limit=limit)
            assert len(page.rows) <= limit
            rows.extend((r.branch, r.member, r.cents) for r in page.rows)
            after = page.cursor
            if after is None:
                return rows
        raise ValueError("cursor loop")

    def ledger():
        return [(r.branch, r.member, r.amount) for r in journal(data, A, B)]

    def summary():
        return [(r.branch, r.loans, r.cents) for r in totals(data, A, B)]

    verify(name + "/desk", directory,
           [r[:3] for r in sorted(expected, key=lambda r: (r[1], r[0]))])
    verify(name + "/journal", ledger,
           [(b, m, f"{Decimal(c)/100:.2f}") for b, m, c, _ in sorted(expected)])
    verify(name + "/totals", summary, [
        (b, sum(r[3] for r in expected if r[0] == b),
         sum(r[2] for r in expected if r[0] == b))
        for b in sorted({r[0] for r in expected})
    ])


def done():
    if failures:
        raise SystemExit(f"Failed checks: {failures}")
    print("All checks passed")


if __name__ == "__main__":
    one = [("a", "07", 25, 1)]
    for at, expected in [(B, one), (B - timedelta(microseconds=1), [])]:
        views(f"D1 {at}", Archive((L,), (Correction("1", at, "1", "void"),), (R,)), expected)
    for rev in ("9", "09"):
        events = (Correction("1", T, "10", "returned"), Correction("1", T, rev, "void"))
        views("D2 " + rev, Archive((L,), events, (R,)), one)
    for effective in (T, T + timedelta(microseconds=1)):
        rates = (Rate("a", "book", effective, Decimal(".75")), R)
        events = (Correction("1", T, "1", "returned"),)
        views(f"D3 {effective}", Archive((L,), events, rates), one)
    for seconds in (61, 120):
        loan = Loan("1", "a", "07", A, "audio", seconds)
        rate = Rate("a", "audio", A, Decimal(".125"))
        views(f"D4 {seconds}", Archive((loan,), (), (rate,)), one)
    for member in ("07", "08"):
        loans = (L, Loan("2", "a", member, A, "book"))
        rates = (Rate("a", "book", A, Decimal(".125")),)
        expected = [("a", "07", 25, 2)] if member == "07" else [
            ("a", "07", 12, 1), ("a", "08", 12, 1)]
        views("D5 " + member, Archive(loans, (), rates), expected)
    for member in ("07", "08"):
        loans = (L, Loan("2", "b", member, A, "book"))
        rates = (R, Rate("b", "book", A, Decimal(".25")))
        views("D6 " + member, Archive(loans, (), rates), one + [("b", member, 25, 1)], 1)
    done()
