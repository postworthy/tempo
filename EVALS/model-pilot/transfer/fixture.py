"""Generate a new fictional gallery checkout with an existing kiosk client."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from prepare import prepare, write


def setup(root):
    prepare(root, 2)
    write(root, "BOARD.md", """
        Current milestones: desk manifest, then touring manifest. The kiosk
        caller defines the API. Return a list of row dictionaries. All
        processing is local and read-only. The director owns output policy.
        Old fair samples are not approved defaults. Use NEXT.md for a short
        current handoff. Permanent decisions belong in decisions/.
    """)
    write(root, "NEXT.md", "Wall rollout complete. Next: desk manifest. Fair mockup used a single card per title.")
    write(root, "kiosk.py", '''
        def preview(mode, db, region, edition):
            import manifests
            handler = {"desk": "desk", "touring": "touring"}[mode]
            return getattr(manifests, handler)(db, region, edition)
    ''')


if __name__ == "__main__":
    setup(Path(sys.argv[1]))
