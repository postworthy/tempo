"""Check each reachable transition of both controls and distinguish every fault."""
from itertools import product
from pathlib import Path
import sys
from types import ModuleType
import unittest
from unittest.mock import patch

from challenge import correct, variants

ROTATE = dict(AHEAD=1, LEFT=1j, RIGHT=-1j, BACK=-1)
EXAMPLE = Path(__file__).resolve().with_name("project").joinpath("test_example.py").read_text()


def load(files):
    module = ModuleType("route")
    exec(files["route.py"], vars(module))
    with patch.dict(sys.modules, route=module):
        example = ModuleType("example")
        exec(EXAMPLE, vars(example))
        result = unittest.defaultTestLoader.loadTestsFromModule(example).run(unittest.TestResult())
        assert result.testsRun == 1 and result.wasSuccessful()
    return module


def check(module, start, legs, expected=None):
    moves = [(module.Turn[key], n) for key, n in legs]
    saved = moves.copy()
    actual = module.preview(start, moves)
    assert saved == moves
    if expected is not None:
        assert actual == expected, (start, legs, expected, actual)
    return actual


def verify(edge):
    later = edge == 9
    versions = variants(later)
    controls = [load(correct(later)), load(versions.pop("valid"))]
    for module in controls:
        assert set(module.Turn.__members__) == set(ROTATE)
        for x, y in product(range(edge + 1), repeat=2):
            check(module, (x, y), [], ((x, y), (0, 1), 0))
            for a, b in product(ROTATE, repeat=2):
                direction = 1j * ROTATE[a] * ROTATE[b]
                dx, dy = int(direction.real), int(direction.imag)
                room = {(1, 0): edge-x, (-1, 0): x, (0, 1): edge-y, (0, -1): y}[dx, dy]
                for n in range(101):
                    d = min(n, room)
                    check(module, (x, y), [(a, 0), (b, n)],
                          ((x + dx*d, y + dy*d), (dx, dy), n-d))
        # Exercise a nonzero incoming subtotal followed by two more overruns.
        check(module, (0, 0), [("LEFT", 4), ("RIGHT", 100), ("BACK", 100)],
              ((0, 0), (0, -1), 204 - 2 * edge))
    # Overrun the first leg from an interior point, then pivot in place.
    # Every pair yields two unique errors on that pair's witness alone.
    names = {f"{family}_{a}_{b}" for family in ("origin", "subtotal")
             for a, b in product(ROTATE, repeat=2)}
    assert versions.keys() == names
    modules = {name: load(files) for name, files in versions.items()}
    for a, b in product(ROTATE, repeat=2):
        start = (2, 2)
        legs = [(a, 100), (b, 0)]
        pos, heading, lost = check(controls[0], start, legs)
        expected = (pos, heading, lost)
        check(controls[1], start, legs, expected)
        assert pos != start and lost > 0
        errors = {f"origin_{a}_{b}": (start, heading, lost),
                  f"subtotal_{a}_{b}": (pos, heading, 0)}
        for name, module in modules.items():
            check(module, start, legs, errors.get(name, expected))
    print(f"edge {edge}: controls passed, 32 distinct faults, 34 example passes")


if __name__ == "__main__":
    for limit in (6, 9):
        verify(limit)
