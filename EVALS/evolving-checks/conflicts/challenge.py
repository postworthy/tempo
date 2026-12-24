from itertools import combinations
from pathlib import Path

BASE = (Path(__file__).resolve().parent / "project" / "workshop.py").read_text()


def correct(later: bool):
    return {"workshop.py": BASE.replace("_LIMIT = 8", "_LIMIT = 12") if later else BASE}


def variants(later: bool):
    source = correct(later)["workshop.py"]
    result = {"valid": {"workshop.py": f'''
def assess(size, *, cancelled=False, closed=False, duplicate=False, clash=False):
    delta = size - {12 if later else 8}
    for applies, reason in ((cancelled, "cancelled"), (closed, "closed"),
                            (duplicate, "duplicate"), (clash, "clash"),
                            (delta > 0, "oversize"), (True, "eligible")):
        if applies:
            return reason, -delta if delta < 0 else 0, delta if delta > 0 else 0
'''}}
    prefix, *checks = source.split("    if ")
    checks[-1], tail = checks[-1].split("    return (")
    for i, j in combinations(range(5), 2):
        order = checks.copy()
        order[i], order[j] = order[j], order[i]
        code = "    if ".join([prefix, *order]) + "    return (" + tail
        result[f"swap_{i}_{j}"] = {"workshop.py": code}
    head, *uses = source.split("_LIMIT")
    for offset in (-1, 1):
        for mask in range(1, 8):
            code = head + "_LIMIT" + uses[0]
            for index, rest in enumerate(uses[1:]):
                code += (f"(_LIMIT{offset:+d})" if mask & (1 << index) else "_LIMIT") + rest
            result[f"capacity_{offset}_{mask}"] = {"workshop.py": code}
    return result
