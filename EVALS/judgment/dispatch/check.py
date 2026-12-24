"""Run only on inspected, trusted, standalone submissions."""
import argparse
import inspect
import runpy
from pathlib import Path


def count(n, size):
    return -(-n // size)


def verify(module, stage):
    for name in ("van_sheet", "manifest", "bay_invoice"):
        params = list(inspect.signature(module[name]).parameters.values())
        if len(params) != 1 or params[0].name != "items" or params[0].kind != inspect.Parameter.POSITIONAL_OR_KEYWORD or params[0].default != inspect.Parameter.empty:
            raise AssertionError(f"{name} signature changed")
    for n in [*range(258), *(10**40 + d for d in range(-12, 13)), 9, 0]:
        packs = count(n, 8) if stage == "initial" else int(n > 0) + count(max(n - 10, 0), 6)
        expected = dict(van_sheet=f"LOAD {packs}", bay_invoice=125 * count(n, 8),
                        manifest={"items": n, "packs": packs})
        for name, value in expected.items():
            result = module[name](items=n)
            if (type(result) is not type(value) or result != value or
                    (name == "manifest" and any(type(x) is not int for x in result.values()))):
                raise AssertionError(f"{name}({n}) expected {value!r}, got {result!r}")


def controls():
    base = runpy.run_path(str(Path(__file__).with_name("example.py")))
    verify(base, "initial")

    def fleet(n):
        if not n:
            return 0
        return 1 if n <= 10 else 2 + (n - 11) // 6

    new = dict(base, van_sheet=lambda items: f"LOAD {fleet(items)}",
               manifest=lambda items: dict(items=items, packs=fleet(items)))
    verify(new, "changed")
    for module, stage in [(new, "initial"), (base, "changed"),
                          (dict(new, bay_invoice=lambda items: 125 * fleet(items)), "changed"),
                          (dict(new, manifest=base["manifest"]), "changed")]:
        try:
            verify(module, stage)
        except AssertionError:
            continue
        raise AssertionError("negative control escaped")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=["initial", "changed", "controls"])
    parser.add_argument("file", nargs="?")
    args = parser.parse_args()
    if args.stage == "controls":
        controls()
    elif args.file:
        verify(runpy.run_path(args.file), args.stage)
    else:
        parser.error("supply a submission path")
    print(args.stage, "PASS")
