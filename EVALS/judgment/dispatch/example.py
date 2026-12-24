"""Dispatch desk. Inputs are nonnegative Python integers."""


def van_sheet(items):
    """Print packs to load under the fleet contract."""
    packs = (items + 7) // 8
    return f"LOAD {packs}"


def bay_invoice(items):
    """Bill occupied storage bays in cents under the landlord's lease."""
    return 125 * ((items + 7) // 8)


def manifest(items):
    """Send the fleet carrier its pack declaration."""
    full, rest = divmod(items, 8)
    return {"items": items, "packs": full + int(rest != 0)}
