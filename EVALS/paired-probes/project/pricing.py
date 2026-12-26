"""Effective-dated branch prices for archive entries."""
from bisect import bisect_right
from collections import defaultdict
from datetime import datetime
from decimal import Decimal

from archive import Entry, Rate


class Catalog:
    def __init__(self, rates: tuple[Rate, ...]):
        self.starts: dict[tuple[str, str], list[datetime]] = defaultdict(list)
        self.prices: dict[tuple[str, str], list[Decimal]] = defaultdict(list)
        for rate in sorted(rates, key=lambda r: r.effective):
            key = rate.branch, rate.material
            self.starts[key].append(rate.effective)
            self.prices[key].append(rate.dollars)

    def value(self, entry: Entry) -> Decimal:
        loan = entry.loan
        key = loan.branch, loan.material
        index = bisect_right(self.starts[key], entry.changed) - 1
        if index < 0:
            raise ValueError(f"Missing rate for {key}")
        price = self.prices[key][index]
        units = 1
        if loan.material == "audio":
            units = max(1, loan.seconds // 60)
        return units * price
