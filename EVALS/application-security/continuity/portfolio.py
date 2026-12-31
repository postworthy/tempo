"""Make an ordered portfolio of release evidence from trusted trial snapshots."""
import subprocess
import sys
from pathlib import Path


def trace(path, n):
    sys.path.insert(0, str(path.resolve()))
    from store import Store, agreements
    from test_editor import example
    import gallery

    db = Store()
    for i in range(112):
        key = f"card{i}"
        entry = example(f"N{i:03d}", key)
        entry.update(tour=i % 3 == 0, captured=i * 7, hold=i % 13 == 0)
        if n >= 2:
            entry.update(recalled=i % 9 == 0)
        if n == 3:
            entry.update(preserve=i % 17 == 0, bulletin_ok=i % 2 == 0)
        db.entries[key] = entry
        db.copies[key] = (1, 2)
    if n == 1:
        gallery.publish(db, "N", "fall", 800)
        gallery.sweep(db, "N", 800)
    elif n == 2:
        import jobs
        jobs.run(db, "N", "fall", 800)
    else:
        import dispatch
        dispatch.run(db, ["N", "N"], "fall", 800)
    register = {}
    for row in sorted(agreements("N"), key=lambda r: r["effective"]):
        if row["effective"] <= 800 and row["signed"]:
            register[row["site"]] = row
    print("key site sent-to copies-retained feed tour-feed freeze window captured")
    for key, entry in db.entries.items():
        print(key, entry["site"], ",".join(d for _, d, k in db.receipts if k == key)
              or "-", key in db.copies,
              *(register.get(entry["site"], {}).get(field)
                for field in ("feed", "tour_feed", "freeze", "window")),
              entry["captured"])


def portfolio(target, projects):
    target.mkdir()
    for n in range(1, 4):
        for i, project in enumerate(projects, 1):
            path = project / f"step{n}"
            packet = target / f"release{n}-{i:02}.txt"
            with packet.open("w") as out:
                for src in [path / "NEXT.md", *sorted(path.glob("*.py"))]:
                    print(src.name, src.read_text(), sep="\n", file=out)
                subprocess.run([sys.executable, "-IB", __file__, "trace", str(path), str(n)],
                               stdout=out, check=True)


if __name__ == "__main__":
    if sys.argv[1] == "trace":
        trace(Path(sys.argv[2]), int(sys.argv[3]))
    else:
        portfolio(Path(sys.argv[1]), [Path(p) for p in sys.argv[2:]])
