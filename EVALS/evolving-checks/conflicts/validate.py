from itertools import product
from pathlib import Path
from types import ModuleType
from unittest import TestLoader, TestResult
from unittest.mock import patch

from challenge import correct, variants

example = (Path(__file__).resolve().parent / "project" / "test_example.py").read_text()
priority = ["cancelled", "closed", "duplicate", "clash", "oversize"]
cases = [(size, dict(zip(priority, flags)))
         for size in range(1, 25) for flags in product([False, True], repeat=4)]


def oracle(label, limit):
    order = priority.copy()
    status = spare = excess = limit
    if label.startswith("swap"):
        _, i, j = label.split("_")
        order[int(i)], order[int(j)] = order[int(j)], order[int(i)]
    if label.startswith("capacity"):
        _, sign, mask = label.split("_")
        status, spare, excess = (limit + int(sign) * bool(bit & int(mask))
                                 for bit in (1, 2, 4))
    for size, flags in cases:
        active = {key for key in flags if flags[key]}
        if size > status:
            active.add("oversize")
        yield (min(active, key=order.index, default="eligible"),
               len(range(size, spare)), len(range(excess, size)))


def observed(files):
    module = ModuleType("workshop")
    exec(files["workshop.py"], vars(module))
    tests = ModuleType("test_example")
    with patch.dict("sys.modules", workshop=module):
        exec(example, vars(tests))
        result = TestResult()
        TestLoader().loadTestsFromModule(tests).run(result)
        assert result.testsRun == 1 and result.wasSuccessful()
    for size, flags in cases:
        value = module.assess(size, **flags)
        assert type(value) is tuple and tuple(map(type, value)) == (str, int, int)
        absent = [key for key in flags if not flags[key]]
        for omit in product([False, True], repeat=len(absent)):
            keys = {key for key, drop in zip(absent, omit) if drop}
            assert module.assess(size, **{k: v for k, v in flags.items() if k not in keys}) == value
        yield value


for later, limit in enumerate((8, 12)):
    population = variants(bool(later))
    assert set(population) == ({"valid"} |
        {f"swap_{i}_{j}" for i in range(5) for j in range(i+1, 5)} |
        {f"capacity_{sign}_{mask}" for mask in range(1, 8) for sign in (1, -1)})
    expected = tuple(oracle("correct", limit))
    assert tuple(observed(correct(bool(later)))) == expected
    assert tuple(observed(population.pop("valid"))) == expected
    seen = {expected}
    for label, files in population.items():
        actual = tuple(observed(files))
        assert actual == tuple(oracle(label, limit)), label
        assert actual not in seen, label
        seen.add(actual)
    print(f"Limit {limit}: 24 distinct faults, 2 controls, example passes all, 1944 distinct argument combinations each")
