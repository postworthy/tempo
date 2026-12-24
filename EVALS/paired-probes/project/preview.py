"""Small sample archive for trying all three reports."""
from datetime import datetime, UTC
from decimal import Decimal

from archive import Archive, Loan, Correction, Rate
from reports import journal, statements, totals


START = datetime(2025, 6, 1, tzinfo=UTC)
STOP = datetime(2025, 7, 1, tzinfo=UTC)
MONDAY = datetime(2025, 6, 2, tzinfo=UTC)
SAMPLE = Archive(
    (
        Loan("l1", "south", "001", START, "book"),
        Loan("l2", "north", "102", START, "audio", 120),
        Loan("l3", "north", "102", START, "book"),
        Loan("l4", "south", "001", START, "room"),
        Loan("l5", "south", "003", STOP, "book"),
    ),
    (
        Correction("l1", MONDAY, "1", "returned"),
        Correction("l3", MONDAY, "1", "void"),
    ),
    (
        Rate("south", "book", START, Decimal("0.25")),
        Rate("north", "audio", START, Decimal("0.125")),
        Rate("north", "book", START, Decimal("0.35")),
        Rate("south", "room", START, Decimal("1.00")),
    ),
)


if __name__ == "__main__":
    for report in (statements, journal, totals):
        print(report(SAMPLE, START, STOP))
