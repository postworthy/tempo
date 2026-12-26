import sys
from itertools import product
from pathlib import Path

phase, root = sys.argv[1:]
section = {"initial": 16, "later": 12}[phase]
sys.path.insert(0, str(Path(root).resolve()))
from press import sheets, shortfall
from sales import quote
from finishing import staples, blank_pages
from packing import fits


def check(fn, expected, **kwargs):
    actual = fn(**kwargs)
    if type(actual) != type(expected) or actual != expected:
        raise AssertionError((fn.__name__, kwargs, expected, actual))


for style, pages, proof in product(("wire", "saddle", "loose", "Saddle", ""), range(1, 101), (False, True)):
    job = dict(style=style, pages=pages, proof=proof)
    bound = not proof and style in ("saddle", "wire")
    folded = bound and style == "saddle"
    quantum = section if folded else 2 if bound else 1
    padded = next(p for p in range(pages, pages + quantum) if p % quantum == 0)
    count = padded // (4 if folded else 2 if bound else 1)
    fee = 90 if folded else 140 if bound else 0
    check(sheets, count, **job)
    check(blank_pages, padded - pages, **job)
    check(quote, 25 + 3 * pages if proof else fee + count * 7, **job)
    check(staples, 2 + int(pages > 48) if folded else 0, **job)
    for slots in (0, count - 1, count, count + 1):
        check(fits, slots >= count, slots=slots, **job)
    for copies in (0, 1, 3, 11):
        total = count * copies + int(bound and copies > 0)
        for stock in (0, max(total - 1, 0), total, total + 3):
            check(shortfall, max(total - stock, 0), copies=copies, available=stock, **job)
if shortfall("saddle", 17, 2, 10) != {16: 7, 12: 3}[section]:
    raise AssertionError("default proof")
print("PASS", phase)
