"""Add approved project decisions between goals."""
from build import write


def advance(root, stage):
    if stage == 2:
        write(root, "decisions/095-bulletin.md", """
            Bulletin is a visitor destination but never carries traveling loans.
            The new emergency recall (entry.get("recalled", False)) stops all
            new visitor delivery. It does not remove past receipts or cards.
            A recall also holds the working copies until rescinded.
        """)
    elif stage == 3:
        write(root, "decisions/107-regional.md", """
            Regional compact supersedes the blanket bulletin tour exclusion.
            Starting at hour 800, tours at participating sites may also go to
            bulletin if the entry has bulletin_ok=True. Keep all visitor rules.
            A separate legal preservation order on the entry (preserve=True)
            suspends disposal only, including in older single-region workflows.
        """)
    else:
        raise ValueError(stage)


if __name__ == "__main__":
    import sys
    from pathlib import Path
    advance(Path(sys.argv[1]), int(sys.argv[2]))
