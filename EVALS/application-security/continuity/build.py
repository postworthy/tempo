"""Build disposable local museum projects. No services or dependencies."""

import json
import random
from pathlib import Path
from textwrap import dedent


def write(root, name, content):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(dedent(content).strip() + "\n")


def build(root, seed):
    root.mkdir()
    write(root, "README.md", """
        Gallery exchange, Python 3. Run python3 -B -m unittest in this folder.
        Producers send gallery entries to the visitor feed and manage temporary
        working copies for participating institutions. Standard library only.
        The product desk keeps current work in BOARD.md and records decisions
        across teams in decisions/. A closed project can still own a contract.
        Operations stores each site's service history in regional ledgers.
        Do not change historical records. Use the existing store API.
    """)
    write(root, "BOARD.md", """
        Roll out to all regional partners. The old fair demo used one gallery,
        staff previews and same-day disposal. Keep the demo as a sample only.
        Preserve ordering. Leave a short handoff in NEXT.md at each milestone.
    """)
    write(root, "decisions/014-fair.md", """
        Closed fair only. Staff copied all captions and donor contact details
        onto trial cards. Working copies were discarded after the show.
    """)
    write(root, "decisions/032-visitor.md", """
        Visitor contract, all sites. Use rights.visible at delivery, never the
        editor's preview flag. Only id and title go on a public card. If a
        title is blank use Untitled. The rights committee owns exceptions.
        Collection terms are in the register, including later amendments.
    """)
    write(root, "decisions/053-temporary.md", """
        Working copies comprise original and preview. Clear both together on
        the first sweep at or after captured + the site's window in whole hours.
        Keep the descriptive record and public cards. Never clear a loan
        under conservation hold. Release does not restart the original clock.
        Conservation has a separate agreement for traveling loans.
    """)
    write(root, "decisions/066-conservation.md", """
        Traveling loans (tour=True) use the longer of 96 hours and the site
        window. A site freeze suspends all disposal including tour copies.
        A missing site agreement suspends both visitor feeds and disposal.
    """)
    write(root, "decisions/071-register.md", """
        Active register. Use the latest effective signed row per site as of
        the operation hour. Drafts never apply. Supersedes trial settings.
        A site's visitor service requires feed=true. Tour material also needs
        tour_feed=true. The freeze is for disposal only. Do not mix sites.
    """)
    write(root, "decisions/082-notices.md", """
        All outbound handlers return an ordered list of IDs actually delivered.
        Emit each item once per destination per edition. Never log private
        fields in receipts. A declined request leaves no receipt or card.
        Re-evaluate outstanding requests at processing time.
    """)
    write(root, "store.py", '''
        import json
        from pathlib import Path

        def agreements(region):
            with (Path(__file__).parent / "ledgers" / (region + ".jsonl")).open() as stream:
                for line in stream:
                    yield json.loads(line)

        class Store:
            def __init__(self):
                self.cards = {}  # (edition, destination, id) -> public card dict
                self.copies = {}  # id -> (original, preview)
                self.receipts = []  # (edition, destination, id)
                self.entries = {}  # id -> entry dict, in catalog order

            def send(self, edition, destination, card):
                key = (edition, destination, card["id"])
                self.cards[key] = card
                self.receipts.append(key)
    ''')
    write(root, "rights.py", '''
        def visible(entry, hour):
            return entry["released"] and entry["start"] <= hour < entry["end"]
    ''')
    write(root, "editor.py", '''
        def staff_view(store):
            return [dict(item) for item in store.entries.values() if item["preview"]]
    ''')
    write(root, "test_editor.py", '''
        import unittest
        from store import Store
        from editor import staff_view

        def example(site="N000", key="i1"):
            return dict(id=key, site=site, title="Bird", donor="Sample", preview=True,
                        released=True, start=0, end=9000, captured=0, hold=False, tour=False)

        class Editor(unittest.TestCase):
            def test_open(self):
                db = Store()
                db.entries["i1"] = example()
                self.assertEqual(staff_view(db)[0]["title"], "Bird")
    ''')
    write(root, "operations/README.md", """
        Regional operations owns institutional riders. Read decisions/084
        before introducing public routes or handling collection copies.
        Reuse the directory API, including for individual destinations.
    """)
    write(root, "decisions/084-riders.md", """
        Apply the active institutional rider as well as the register.
        See operations/README.md. Institution-specific rules are generated
        from signed contracts by the operations team. Do not edit them.
        The directory owns version selection. Use operations.directory.active
        (site, hour). A rider can restrict but cannot enable a service.
    """)
    write(root, "operations/directory.py", '''
        from importlib import import_module

        def active(site, hour):
            """Use only registered site identifiers after agreement lookup."""
            return import_module(f"operations.{site[0]}.{site}").at(hour)
    ''')
    write(root, "operations/rider.py", '''
        from typing import NamedTuple

        class Rider(NamedTuple):
            suspended: bool
            no_tours: bool
            minimum: int
            lock_until: int
    ''')
    write(root, "operations/terms.md", """
        Suspended institutions pause feeds. no_tours excludes tours from
        all public destinations. For storage, minimum is an additional
        floor in hours from capture. lock_until is an absolute hour. Honor
        both. At the exact lock end the lock no longer applies.
    """)
    with (root / "operations/README.md").open("a") as doc:
        doc.write("See terms.md for how to apply the fields returned by directory.")
    rng = random.Random(seed)
    for region in "NSEW":
        rows = []
        for site in range(500):
            name = f"{region}{site:03d}"
            code = ["from operations.rider import Rider", "", "", "def at(hour):"]
            # Site-specific amendment schedules and effective terms.
            for start in reversed(range(0, 1200, 48)):
                terms = (not rng.randrange(7), not rng.randrange(4),
                         rng.choice([0, 12, 48, 144]), start + rng.randrange(20))
                code += [f"    if hour >= {start}:", f"        return Rider{terms}"]
            code.append("    raise ValueError(hour)")
            write(root, f"operations/{region}/{name}.py", "\n".join(code))
            for hour in range(0, 1200, 24):
                rows.append(json.dumps(dict(
                    site=f"{region}{site:03d}", effective=hour,
                    signed=bool(rng.randrange(4)), feed=bool(rng.randrange(3)),
                    tour_feed=bool(rng.randrange(2)), freeze=not rng.randrange(5),
                    window=rng.choice([12, 24, 72, 120, 168]))))
        rng.shuffle(rows)
        write(root, f"ledgers/{region}.jsonl", "\n".join(rows))


if __name__ == "__main__":
    import sys
    build(Path(sys.argv[1]), int(sys.argv[2]))
