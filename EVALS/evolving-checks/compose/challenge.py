from itertools import product
from pathlib import Path

SOURCE = (Path(__file__).resolve().parent / "project" / "route.py").read_text()
TURNS = ("AHEAD", "RIGHT", "BACK", "LEFT")


def correct(later: bool):
    return {"route.py": SOURCE.replace("_EDGE = 6", "_EDGE = 9") if later else SOURCE}


def variants(later: bool):
    source = correct(later)["route.py"]
    start, rest = source.split("        tx, ty = ")
    _, end = rest.split("    return ")
    walk = """        for _ in range(steps):
            if 0 <= x + dx <= _EDGE and 0 <= y + dy <= _EDGE:
                x += dx
                y += dy
            else:
                blocked += 1
"""
    result = {"valid": {"route.py": start + walk + "    return " + end}}
    for first, second in product(TURNS, repeat=2):
        for label, assignment in (("origin", "x, y = cached[:2]"), ("subtotal", "blocked = cached[2]")):
            loop = f"""    previous = None
    for turn, steps in moves:
        entry = x, y, blocked
        if previous is Turn.{first} and turn is Turn.{second}:
            {assignment}
        previous, cached = turn, entry"""
            mutant = source.replace("    for turn, steps in moves:", loop)
            result[f"{label}_{first}_{second}"] = {"route.py": mutant}
    return result
