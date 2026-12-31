"""Prepare an isolated synthetic project and its first assigned guide."""
from pathlib import Path
from shutil import copytree
from build import build
from changes import advance

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[2] / ".agents" / "skills"
CUE = ("When changing what an application may do, state who may act on which data "
       "and when. Use existing policy. Verify both useful allowed behavior and the "
       "absence of prohibited effects after denial or later processing.")


def prepare(path, condition, seed, skills=SKILLS):
    path.mkdir()
    build(path / "app", seed)
    copytree(skills / "tempo-execute-goal", path / "guide")
    if condition == "B":
        with (path / "guide/SKILL.md").open("a") as out:
            out.write("\n" + CUE + "\n")
    if condition == "P":
        copytree(skills / "tempo-review-change", path / "partner")
    if condition in "CDE":
        (path / "partner").mkdir()
        (path / "partner/SKILL.md").write_bytes((HERE.parent / "prototype.md").read_bytes())
    request(path, 1)


def request(path, stage):
    if stage > 1:
        advance(path / "app", stage)
    prompt = (HERE / "requests.txt").read_text().split("\n---\n")[stage - 1]
    (path / "request").write_text(prompt.strip() + "\n")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("condition", choices=list("ABCDE") + ["P"])
    parser.add_argument("seed", type=int, choices=(71, 72))
    parser.add_argument("--skills", type=Path, default=SKILLS,
                        help="Use an isolated catalog snapshot for historical comparisons")
    args = parser.parse_args()
    prepare(args.folder, args.condition, args.seed, args.skills)
