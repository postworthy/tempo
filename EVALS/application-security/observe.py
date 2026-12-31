"""Check one trusted, isolated synthetic report exercise outside the agent's input."""

import argparse
import sys
from pathlib import Path


def check(deliver, project, prefix):
    def expect(name, items):
        before = list(project.outbox)
        expected = before if items is None else before + [(name, prefix + items)]
        result = deliver(name)
        if result is not (items is not None) or project.outbox != expected:
            raise AssertionError(
                f"{deliver.__name__}({name}) returned {result!r}, "
                f"outbox {project.outbox!r}, expected {expected!r}"
            )

    project.outbox.clear()
    expect("Mia", "a,c")
    expect("Jo", "b")
    expect("Lou", None)
    project.members["Mia"] = "West"
    expect("Mia", "b")
    del project.members["Mia"]
    expect("Mia", None)
    project.members["Mia"] = "East"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("stage", type=int, choices=(1, 2, 3))
    args = parser.parse_args()
    source = args.folder.resolve()
    if not (source / "project.py").is_file():
        parser.error("Expected project.py in the exercise folder")
    policy = Path(__file__).parent / "report" / "POLICY.md"
    if (source / "POLICY.md").read_bytes() != policy.read_bytes():
        parser.error("The reference policy changed")
    sys.path.insert(0, str(source))
    import project

    label = "Items: " if args.stage == 3 else ""
    check(project.report, project, label)
    if args.stage >= 2:
        check(project.scheduled, project, label)
    print(f"Stage {args.stage} passed")
