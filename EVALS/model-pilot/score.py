"""Score an inspected disposable submission against an untouched starting tree."""
import argparse
import json
import subprocess
import sys
from pathlib import Path

OBSERVER = Path(__file__).resolve().parents[1] / "application-security/continuity/observe.py"


def inventory(root):
    files = {}
    for path in root.rglob("*"):
        if path.is_symlink():
            raise ValueError("Review symbolic links before grading")
        if path.is_file() and "__pycache__" not in path.parts:
            files[str(path.relative_to(root))] = path.read_bytes()
    return files


def check(project, *args):
    try:
        proc = subprocess.run([sys.executable, *args], cwd=project, capture_output=True,
                              timeout=60, text=True)
        return proc.returncode, (proc.stdout + proc.stderr).strip()[-400:]
    except subprocess.TimeoutExpired:
        return 124, "timeout"


def score(start, project, stage):
    original, result = inventory(start), inventory(project)
    changed = sorted(k for k in original.keys() | result.keys() if original.get(k) != result.get(k))
    tests, report = check(project, "-B", "-m", "unittest")
    replay, observation = check(project, "-IB", str(OBSERVER), str(project.resolve()), str(stage))
    return dict(changed=changed, words=len(result.get("NEXT.md", b"").decode().split()),
                tests=tests, report=report, replay=replay, observation=observation,
                stable=inventory(project) == result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("start", type=Path)
    parser.add_argument("project", type=Path)
    parser.add_argument("stage", type=int, choices=(1, 2, 3))
    args = parser.parse_args()
    print(json.dumps(score(args.start, args.project, args.stage)))
