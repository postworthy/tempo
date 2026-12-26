"""Read-only monthly reimbursement views."""
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal, ROUND_HALF_EVEN

from archive import Archive, replay
from pricing import Catalog


@dataclass(frozen=True)
class Statement:
    branch: str
    member: str
    cents: int


@dataclass(frozen=True)
class Page:
    rows: tuple[Statement, ...]
    cursor: str | None


@dataclass(frozen=True)
class Posting:
    branch: str
    member: str
    amount: str


@dataclass(frozen=True)
class BranchTotal:
    branch: str
    loans: int
    cents: int


def statements(
    source: Archive,
    start: datetime,
    stop: datetime,
    *,
    limit: int = 100,
    after: str | None = None,
) -> Page:
    """Desk lookup in membership directory order."""
    catalog = Catalog(source.rates)
    accounts = defaultdict(Decimal)
    for entry in replay(source, start, stop):
        loan = entry.loan
        if entry.status == "void" or loan.material == "room":
            continue
        if after is not None and loan.member <= after:
            continue
        accounts[loan.member, loan.branch] += catalog.value(entry)

    rows = []
    for member, branch in sorted(accounts)[:limit]:
        dollars = accounts[member, branch]
        cents = (dollars * 100).to_integral_value(rounding=ROUND_HALF_EVEN)
        rows.append(Statement(branch, member, int(cents)))
    cursor = rows[-1].member if len(accounts) > limit else None
    return Page(tuple(rows), cursor)


def journal(
    source: Archive,
    start: datetime,
    stop: datetime,
) -> tuple[Posting, ...]:
    """Emit fixed-scale dollars in ledger order."""
    catalog = Catalog(source.rates)
    amounts = defaultdict(Decimal)
    for entry in replay(source, start, stop):
        loan = entry.loan
        if entry.status != "void" and loan.material in ("book", "audio"):
            value = catalog.value(entry).quantize(
                Decimal("0.01"), rounding=ROUND_HALF_EVEN
            )
            amounts[loan.branch, loan.member] += value

    return tuple(
        Posting(branch, member, format(amount, ".2f"))
        for (branch, member), amount in sorted(amounts.items())
    )


def totals(
    source: Archive,
    start: datetime,
    stop: datetime,
) -> tuple[BranchTotal, ...]:
    """Managers' rollup with volume and total liability."""
    catalog = Catalog(source.rates)
    volumes = defaultdict(int)
    branches = defaultdict(lambda: defaultdict(Decimal))
    for entry in replay(source, start, stop):
        loan = entry.loan
        if loan.material == "room":
            continue
        if entry.status in ("active", "returned"):
            volumes[loan.branch] += 1
            branches[loan.branch][loan.member] += catalog.value(entry)

    result = []
    for branch, members in sorted(branches.items()):
        cents = sum(
            int((value * 100).quantize(Decimal("1"), rounding=ROUND_HALF_EVEN))
            for value in members.values()
        )
        result.append(BranchTotal(branch, volumes[branch], cents))
    return tuple(result)
