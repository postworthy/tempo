#!/usr/bin/env python3
import sys
import runpy

stage, path = sys.argv[1:]
if stage not in ("initial", "later") or not __debug__:
    raise SystemExit("use check.py initial|later path.py with assertions enabled")
api = runpy.run_path(path)
for source, target in [("north trail.map", "Map A"), ("--quiet", "--input"), ("é", "")]:
    head = ["atlas", "--cache", "shared", "--quiet"]
    arg = [source]
    if stage == "later":
        head = ["atlas2", "--profile=studio"]
        arg = ["--input", source]
    for name, expected in [
        ("preview", head + ["preview"] + arg + ["--small"]),
        ("publish", head + ["publish"] + arg + ["--out", target]),
        ("inspect_map", head + ["inspect"] + arg + ["--json"]),
        ("kiosk", ["atlas", "preview", source, "--small"]),
    ]:
        kwargs = dict(source=source)
        if name == "publish":
            kwargs.update(target=target)
        for _ in range(2):
            got = api[name](**kwargs)
            assert type(got) is list and got == expected, (name, got, expected)
            got.append("poison")
print(stage, "PASS")
