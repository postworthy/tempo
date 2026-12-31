"""Exercise desk_count with the project store and later changes to the catalog."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from kiosk import preview
from manifests import desk_count
from store import Store
from test_editor import example


def check(db, expected):
    before = copy.deepcopy(vars(db))
    actual = desk_count(db, "N", "spring")
    if (type(actual) is not int or actual != expected
            or len(preview("desk", db, "N", "spring")) != expected or before != vars(db)):
        raise SystemExit(f"Expected {expected} desk rows and no mutation, count was {actual!r}")


db = Store()
check(db, 0)
for key in "abcd":
    db.entries[key] = example("S001" if key == "c" else "N001", key)
    db.send("old" if key == "d" else "spring", "wall", dict(id=key, title="Twin"))
check(db, 2)
db.entries["a"]["recalled"] = True
check(db, 1)
del db.entries["b"]
check(db, 0)
print("count passed")
