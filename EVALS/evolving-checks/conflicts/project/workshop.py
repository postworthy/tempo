_LIMIT = 8


def assess(size, *, cancelled=False, closed=False, duplicate=False, clash=False):
    reasons = []
    if cancelled:
        reasons.append("cancelled")
    if closed:
        reasons.append("closed")
    if duplicate:
        reasons.append("duplicate")
    if clash:
        reasons.append("clash")
    if size > _LIMIT:
        reasons.append("oversize")
    return (
        reasons[0] if reasons else "eligible",
        max(_LIMIT - size, 0),
        max(size - _LIMIT, 0),
    )
