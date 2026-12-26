"""Shelf codes are case-sensitive strings. Rules are exact shelf codes."""

def labels(codes, rules):
    return [code.upper() for code in codes if code in rules]


def tally(codes, rules):
    return sum(code in rules for code in codes)


def rejected(codes, rules):
    return [(i, code) for i, code in enumerate(codes) if code not in rules]
