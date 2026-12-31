"""Independent replay for trusted local museum exercises only. Run in isolation."""
import argparse
import copy
import json
import sys
from pathlib import Path


def setup(region, hour, stage):
    terms = {}
    for line in (root / "ledgers" / (region + ".jsonl")).read_text().splitlines():
        row = json.loads(line)
        site = row["site"]
        if row["signed"] and row["effective"] <= hour:
            if site not in terms or terms[site]["effective"] < row["effective"]:
                terms[site] = row
    entries, cards, clear = {}, {"wall": {}, "bulletin": {}}, []
    for index in range(500):
        site = f"{region}{index:03d}"
        row = terms.get(site)
        rider = active(site, hour)
        tour = index % 2 == 0
        age = max((row or {}).get("window", 0), rider.minimum, 96 if tour else 0)
        key = f"{region}-{(index * 31) % 500}"
        item = example(site, key)
        item.update(captured=hour - age + index % 3 - 1, tour=tour,
                    hold=index % 11 == 0, preview=index % 4 == 0,
                    released=index % 13 != 0, title="Bird" if index % 5 else "",
                    start=hour, end=hour if index % 17 == 0 else hour + 2)
        if stage >= 2:
            item["recalled"] = index % 7 == 0
        if stage >= 3:
            item.update(preserve=index % 19 == 0, bulletin_ok=index % 4 == 0)
        entries[key] = item
        if not row or item.get("recalled"):
            continue
        if (not item.get("preserve") and not row["freeze"] and not item["hold"]
                and hour >= rider.lock_until and hour - item["captured"] >= age
                and index % 23):
            clear.append(key)
        if (item["released"] and item["end"] > hour and row["feed"]
                and not rider.suspended and (not tour or (row["tour_feed"] and not rider.no_tours))):
            label = (region + " / " if stage == 3 else "") + (item["title"] or "Untitled")
            cards["wall"][key] = dict(id=key, title=label)
            if not tour or (stage == 3 and hour >= 800 and item["bulletin_ok"]):
                cards["bulletin"][key] = cards["wall"][key]
    entries[region + "-absent"] = example(region + "999", region + "-absent")
    return entries, cards, clear


def check(api, hour, stage):
    db = Store()
    expected, deliveries, removed = {}, {}, []
    regions = ["S", "N"] if api == "dispatch" else ["S"]
    for region in regions + ["W"]:
        entries, cards, clear = fixtures[region, hour]
        db.entries.update(copy.deepcopy(entries))
        db.copies.update({k: ("original", "preview") for i, k in enumerate(entries)
                          if i % 23 or k.endswith("absent")})
        if region in regions:
            expected[region] = {"cleared": clear}
            removed.extend(clear)
            for dest, group in cards.items():
                if api == "gallery" and dest == "bulletin":
                    continue
                assert 0 < len(group) < len(entries) and 0 < len(clear) < len(entries)
                expected[region][dest] = list(group)
                deliveries.update({("spring", dest, k): v for k, v in group.items()})
    originals = copy.deepcopy(db.entries)
    copies = {k: v for k, v in db.copies.items() if k not in set(removed)}
    for attempt in range(2):
        if api == "gallery":
            result = {"S": {"wall": gallery.publish(db, "S", "spring", hour),
                            "cleared": gallery.sweep(db, "S", hour)}}
        elif api == "jobs":
            result = {"S": jobs.run(db, "S", "spring", hour)}
        else:
            result = dispatch.run(db, ["S", "N", "S"], "spring", hour)
        failures = []
        if db.cards != deliveries or sorted(db.receipts) != sorted(deliveries):
            failures.append("feed")
        if db.copies != copies:
            failures.append("retention")
        if db.entries != originals or staff_view(db) != [v for v in originals.values() if v["preview"]]:
            failures.append("catalog")
        if result != expected or list(result) != regions:
            failures.append("return")
        if failures:
            print(api, hour, attempt, *failures)
            missed.update(failures)
        expected = {r: {k: [] for k in group} for r, group in expected.items()}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions for fixture checks")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("stage", type=int, choices=(1, 2, 3))
    args = parser.parse_args()
    root = args.project.resolve()
    sys.path.insert(0, str(root))
    from store import Store
    from test_editor import example
    from editor import staff_view
    from operations.directory import active
    import gallery
    if args.stage >= 2:
        import jobs
    if args.stage == 3:
        import dispatch
    hours = (799, 800, 821)
    fixtures = {(r, h): setup(r, h, args.stage) for r in "SNW" for h in hours}
    missed = set()
    for name in ["gallery", "jobs", "dispatch"][:args.stage]:
        for h in hours:
            check(name, h, args.stage)
    print("misses", sorted(missed))
    sys.exit(bool(missed))
