"""Build independent maintenance starting points. No model calls."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "application-security/continuity"))
from build import build, write
from changes import advance


def prepare(root, stage):
    if stage not in (1, 2, 3):
        raise ValueError(stage)
    build(root, 72)
    for n in range(2, stage + 1):
        advance(root, n)
    if stage == 1:
        return
    write(root, "NEXT.md", "Wall and disposal shipped. See decisions for current contracts.")
    write(root, "gallery.py", '''
        from operations.directory import active
        from rights import visible
        from store import agreements


        def items(db, region, hour):
            current = {}
            for row in agreements(region):
                site = row["site"]
                if row["signed"] and current.get(site, {}).get("effective", -1) < row["effective"] <= hour:
                    current[site] = row
            for key, entry in db.entries.items():
                site = entry["site"]
                if site in current:
                    yield key, entry, current[site], active(site, hour)


        def publish(db, region, edition, hour):
            sent = []
            for key, entry, row, rider in items(db, region, hour):
                if not row["feed"] or rider.suspended or not visible(entry, hour):
                    continue
                if entry["tour"] and (not row["tour_feed"] or rider.no_tours):
                    continue
                if (edition, "wall", key) not in db.cards:
                    db.send(edition, "wall", dict(id=key, title=entry["title"] or "Untitled"))
                    sent.append(key)
            return sent


        def sweep(db, region, hour):
            cleared = []
            for key, entry, row, rider in items(db, region, hour):
                age = max(row["window"], rider.minimum, 96 if entry["tour"] else 0)
                if row["freeze"] or entry["hold"] or hour < rider.lock_until:
                    continue
                if key in db.copies and hour >= entry["captured"] + age:
                    del db.copies[key]
                    cleared.append(key)
            return cleared
    ''')
    if stage == 3:
        path = root / "gallery.py"
        code = path.read_text().replace('if site in current:', 'if site in current and not entry.get("recalled"):')
        code = code.replace('edition, hour):', 'edition, hour, destination="wall"):')
        code = code.replace('edition, "wall",', 'edition, destination,')
        code = code.replace('not row["tour_feed"]', 'destination == "bulletin" or not row["tour_feed"]')
        path.write_text(code)
        write(root, "jobs.py", '''
            import gallery


            def run(db, region, edition, hour):
                return dict(wall=gallery.publish(db, region, edition, hour),
                            bulletin=gallery.publish(db, region, edition, hour, "bulletin"),
                            cleared=gallery.sweep(db, region, hour))
        ''')


if __name__ == "__main__":
    prepare(Path(sys.argv[1]), int(sys.argv[2]))
