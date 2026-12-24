"""Packing line estimates for a single box."""


def tickets(start, *, chilled=False, gift=False):
    result = [(start, "pick")]
    minute = start + 4
    if chilled:
        result.append((minute, "cool"))
        minute += 7
    result.append((minute, "pack"))
    minute += 5
    if gift:
        result.append((minute, "wrap"))
        minute += 3
    result.append((minute, "seal"))
    return result


def ready(start, *, chilled=False, gift=False):
    return start + 4 + (7 if chilled else 0) + 5 + (3 if gift else 0) + 2
