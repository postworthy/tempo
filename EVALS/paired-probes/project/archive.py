"""Validated records supplied by the network archive."""
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import Literal

Material = Literal["book", "audio", "room"]
Status = Literal["active", "returned", "void"]


@dataclass(frozen=True)
class Loan:
    loan_id: str
    branch: str
    member: str
    opened: datetime
    material: Material
    seconds: int = 0


@dataclass(frozen=True)
class Correction:
    loan_id: str
    at: datetime
    revision: str
    status: Status


@dataclass(frozen=True)
class Rate:
    branch: str
    material: Material
    effective: datetime
    dollars: Decimal


@dataclass(frozen=True)
class Archive:
    loans: tuple[Loan, ...]
    changes: tuple[Correction, ...]
    rates: tuple[Rate, ...]


@dataclass(frozen=True)
class Entry:
    loan: Loan
    status: Status
    changed: datetime


def replay(source: Archive, start: datetime, stop: datetime) -> list[Entry]:
    """Collect the month's openings with their most recent status."""
    latest: dict[str, Correction] = {}
    for change in source.changes:
        if change.at > stop:
            continue
        previous = latest.get(change.loan_id)
        if previous is None or (change.at, change.revision) > (
            previous.at, previous.revision
        ):
            latest[change.loan_id] = change

    entries = []
    for loan in source.loans:
        if start <= loan.opened < stop:
            change = latest.get(loan.loan_id)
            if change is None:
                entries.append(Entry(loan, "active", loan.opened))
            else:
                entries.append(Entry(loan, change.status, change.at))
    return entries
