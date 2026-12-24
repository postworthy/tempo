from pathlib import Path

SOURCE = Path(__file__).with_name("project").joinpath("courier.py").read_text()


def correct(later: bool):
    return {"courier.py": SOURCE.replace("500", "800").replace("250", "200") if later else SOURCE}


def variants(later: bool):
    base, step = (800, 200) if later else (500, 250)
    src = correct(later)["courier.py"]
    result = {}

    def make(label, before, after):
        assert src.count(before) == 1, before
        code = src.replace(before, after)
        compile(code, "courier.py", "exec")
        result[label] = {"courier.py": code}

    make("valid", "self._queue.pop(0)", "self._queue.pop()")
    result["valid"]["courier.py"] = result["valid"]["courier.py"].replace("self._queue.append(", "self._queue.insert(0, ")
    make("equal_conflict", "revision <= previous.revision", "(revision < previous.revision or (revision == previous.revision and grams == previous.grams))")
    make("late_after_failure", "if previous and", 'if previous and previous.status != "failed" and')
    make("closed_forever", "revision <= previous.revision", '(previous.status == "booked" or revision <= previous.revision)')
    make("receipt_leak", "_Order(revision, grams)", "_Order(revision, grams, receipt=previous.receipt if previous else None)")
    make("queue_hole", "continue", "return None")
    make("priority_retry", "self._queue.append((name, order.revision", "self._queue.insert(0, (name, order.revision")
    make("overlap", 'order.status = "sent"', 'for active in self._orders.values():\n                if active.status == "sent":\n                    active.status = "failed"\n            order.status = "sent"')
    make("unsent", 'order.status != "sent"', 'order.status not in ("pending", "sent")')
    make("old_revision", "order.revision != revision or order.attempt != attempt", "order.attempt != attempt")
    make("old_attempt", "order.revision != revision or order.attempt != attempt", "order.revision != revision")
    make("late_failure", 'order.status != "sent"', '(order.status != "sent" and not (order.status == "booked" and receipt is None))')
    make("retry_inflight", 'order.status != "failed"', 'order.status not in ("failed", "sent")')
    make("retry_once", 'order.status != "failed"', '(order.status != "failed" or order.attempt > 1)')
    make("carry_attempt", "_Order(revision, grams)", "_Order(revision, grams, previous.attempt if previous else 1)")
    make("base_edge", "return 400 +", f"if grams == {base}:\n        return 475\n    return 400 +")
    make("step_edge", f"+ {step} - 1", f"+ {step} - int(grams <= {base})")
    make("dispatch_floor", "attempt), fee(order.grams)", f"attempt), fee(max(1, order.grams // {step} * {step}))")
    make("display_cap", "order.status, fee(order.grams)", f"order.status, fee(min({base+step}, order.grams))")
    make("combined_fee", 'return sum(fee(o.grams) for o in self._orders.values() if o.status == "booked")', 'weights = [o.grams for o in self._orders.values() if o.status == "booked"]\n        return fee(sum(weights)) if weights else 0')
    make("pending_charge", 'if o.status == "booked"', 'if o.status in ("booked", "sent")')
    return result
