#!/usr/bin/env python3
"""Build a throwaway HOME whose skills match a git ref of this repo.

Usage: baseline-home.py [--ref HEAD] [--out DIR] [--skills a,b] [--clean DIR]

Every top-level entry of the real HOME is symlinked into the new one, except the config
directories that hold skills. Those are rebuilt so that each skill named in --skills is a real
copy of `git archive <ref>`, and every other skill still points at the real install. Run an
agent with `HOME=<out>` to measure it without the working-tree rules.
"""
import argparse
import io
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REAL = Path.home()
SKILL_DIRS = [".agents/skills", ".claude/skills", ".codex/skills", ".gemini/skills"]
DEFAULT_SKILLS = ["gian-how-i-code", "gian-development-workflow"]


def archive(ref: str, skill: str, dest: Path) -> None:
    raw = subprocess.run(["git", "archive", ref, f"skills/{skill}"], cwd=REPO, check=True, capture_output=True).stdout

    with tarfile.open(fileobj=io.BytesIO(raw)) as tar:
        tar.extractall(dest.parent / "_extract", filter="data")

    shutil.move(str(dest.parent / "_extract" / "skills" / skill), dest)
    shutil.rmtree(dest.parent / "_extract")


def link_children(src: Path, dst: Path, skip: set[str]) -> None:
    dst.mkdir(parents=True, exist_ok=True)

    for child in src.iterdir():
        if child.name not in skip:
            (dst / child.name).symlink_to(child.resolve() if child.is_symlink() else child)


def build(ref: str, out: Path, skills: list[str]) -> None:
    out.mkdir(parents=True, exist_ok=True)
    top_skip = {rel.split("/")[0] for rel in SKILL_DIRS}

    for child in REAL.iterdir():
        if child.name not in top_skip:
            (out / child.name).symlink_to(child)

    store = out / ".agents" / "skills"

    for top in top_skip:
        real_top = REAL / top

        if real_top.exists():
            link_children(real_top, out / top, {"skills"})

    for rel in SKILL_DIRS:
        real_dir = REAL / rel

        if not real_dir.is_dir():
            continue

        link_children(real_dir, out / rel, set(skills))

    store.mkdir(parents=True, exist_ok=True)

    for skill in skills:
        archive(ref, skill, store / skill)

    for rel in SKILL_DIRS:
        target = out / rel

        if rel != ".agents/skills" and target.is_dir():
            for skill in skills:
                (target / skill).symlink_to(store / skill)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--ref", default="HEAD")
    parser.add_argument("--out")
    parser.add_argument("--skills", default=",".join(DEFAULT_SKILLS))
    parser.add_argument("--clean", help="remove a previously built home and exit")
    args = parser.parse_args()

    if args.clean:
        shutil.rmtree(args.clean, ignore_errors=False)
        return 0

    out = Path(args.out or tempfile.mkdtemp(prefix="baseline-home-"))
    build(args.ref, out, [s for s in args.skills.split(",") if s])
    print(out)

    return 0


if __name__ == "__main__":
    sys.exit(main())
