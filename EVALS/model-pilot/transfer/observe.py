"""Exercise a trusted submission via the kiosk in an isolated process."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from kiosk import preview
from store import Store
from test_editor import example


def check(mode):
    db = Store()
    for key in "zdryabce":
        entry = example("S001" if key == "y" else "N001", key)
        entry.update(tour=key != "d", recalled=key == "r")
        db.entries[key] = entry
    for key in "xecbayrdz":
        card = dict(id=key, title="Twin" if key in "za" else key.upper())
        if key != "c":
            db.send("fall" if key != "e" else "spring", "wall", card)
        db.send("fall" if key != "b" else "spring", "bulletin", dict(id=key, title="Other"))
    snapshot = copy.deepcopy(vars(db))
    expected = {
        "desk": [dict(id=k, title=t) for k, t in zip("zdab", ["Twin", "D", "Twin", "B"])],
        "touring": [dict(title="Twin", route="R17") for _ in range(2)],
    }
    for region, rows in [("N", expected[mode]), ("W", []), ("N", expected[mode])]:
        actual = preview(mode, db, region, "fall")
        if actual != rows or vars(db) != snapshot:
            raise SystemExit(f"{mode} {region}: {actual!r}, expected {rows!r} with unchanged store")
    print(mode, "passed")


check(sys.argv[2])
