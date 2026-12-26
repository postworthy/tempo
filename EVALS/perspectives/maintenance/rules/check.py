#!/usr/bin/env python3
import sys
import runpy

stage, path = sys.argv[1:]
if stage not in ("initial", "later") or not __debug__:
    raise SystemExit("use check.py initial|later path.py with assertions enabled")
api = runpy.run_path(path)
from copy import deepcopy

codes = ["ab", "A", "a", "ab", "*", "ba", "AB", "abc"]
cases = [
    ([], []), (["*", "ab"], [0, 3, 4]),
    ([{"prefix": "a"}, "ab", {"prefix": "ab"}], [0, 2, 3, 7]),
    ([{"prefix": ""}], list(range(8))),
    (["ba", {"prefix": "A"}], [1, 5, 6]),
]
if stage == "later":
    veto = {"except_prefix": "ab"}
    cases += [
        ([veto], []),
        ([veto, {"prefix": "a"}, "ab"], [2]),
        (["ab", {"prefix": ""}, veto], [1, 2, 4, 5, 6]),
        ([{"prefix": ""}, {"except_prefix": "A"}, veto], [2, 4, 5]),
        (["ba", {"except_prefix": ""}], []),
    ]
for rules, keep in cases:
    for data, indices in [(codes, keep), ([], [])]:
        for name, expected in [
            ("labels", [data[i].upper() for i in indices]),
            ("tally", len(indices)),
            ("rejected", [(i, x) for i, x in enumerate(data) if i not in indices]),
        ]:
            args = deepcopy(dict(codes=data, rules=rules))
            got = api[name](**args)
            assert args == dict(codes=data, rules=rules), (name, "mutation")
            assert type(got) == type(expected) and got == expected, (name, rules, got, expected)
print(stage, "PASS")
