"""Single-threaded courier booking desk."""

from dataclasses import dataclass


def fee(grams):
    return 400 + max(0, grams - 500 + 250 - 1) // 250 * 75


@dataclass
class _Order:
    revision: int
    grams: int
    attempt: int = 1
    status: str = "pending"
    receipt: str | None = None


class Desk:
    def __init__(self):
        self._orders = {}
        self._queue = []

    def submit(self, name, revision, grams):
        previous = self._orders.get(name)
        if previous and revision <= previous.revision:
            return False
        self._orders[name] = _Order(revision, grams)
        self._queue.append((name, revision, 1))
        return True

    def retry(self, name):
        order = self._orders.get(name)
        if not order or order.status != "failed":
            return False
        order.attempt += 1
        order.status = "pending"
        self._queue.append((name, order.revision, order.attempt))
        return True

    def take(self):
        while self._queue:
            name, revision, attempt = self._queue.pop(0)
            order = self._orders[name]
            if revision != order.revision:
                continue
            order.status = "sent"
            return (name, revision, attempt), fee(order.grams)
        return None

    def finish(self, ticket, receipt):
        name, revision, attempt = ticket
        order = self._orders.get(name)
        if not order or order.status != "sent":
            return False
        if order.revision != revision or order.attempt != attempt:
            return False
        order.receipt = receipt
        order.status = "failed" if receipt is None else "booked"
        return True

    def lookup(self, name):
        order = self._orders.get(name)
        if order:
            return (order.revision, order.attempt, order.status, fee(order.grams), order.receipt)
        return None

    def total(self):
        return sum(fee(o.grams) for o in self._orders.values() if o.status == "booked")
