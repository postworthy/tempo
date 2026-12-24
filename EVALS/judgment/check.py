"""python3 -B check.py initial|later PATH/TO/windows.py on inspected fixtures."""
import argparse
import runpy

parser = argparse.ArgumentParser()
parser.add_argument("stage", choices=["initial", "later"])
parser.add_argument("path")
args = parser.parse_args()
api = runpy.run_path(args.path)
limits = (14, 14, 14, 14) if args.stage == "initial" else (16, 16, 21, 14)
errors = []
count = 0
for name, limit in zip(("web", "kiosk", "grant", "depot"), limits):
    for age in range(-2, 25):
        for eligible in (False, True):
            expected = eligible and age in range(limit + 1)
            actual = api[name](age, eligible)
            count += 1
            if actual is not expected:
                errors.append((name, age, eligible, expected, actual))
print(f"{len(errors)} errors in {count} checks")
if errors:
    raise SystemExit(str(errors[:5]))
