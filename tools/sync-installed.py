#!/usr/bin/env python3
"""Sync public skills from this repository into ~/.agents/skills/ without touching runtime state."""

from __future__ import annotations

import argparse
import fnmatch
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_SOURCE_ROOT = REPO_ROOT / "skills"
DEFAULT_TARGET_ROOT = Path.home() / ".agents" / "skills"

EXCLUDED_NAMES = frozenset(
    {
        ".git",
        ".DS_Store",
        "__pycache__",
        "ahorus-state",
        "evidence",
        ".playwright-cli",
        ".playwright-mcp",
        ".serena",
        ".codegraph",
        ".engram",
        ".atl",
        "profiles",
        "evals",
        "evals-results",
    }
)
EXCLUDED_GLOBS = (
    "*.pyc",
    "*.pyo",
    "*.auth-state.json",
    "storage-state*.json",
    "*.env",
)


@dataclass(frozen=True)
class SyncPlan:
    skill_name: str
    to_copy: tuple[Path, ...]
    to_delete: tuple[Path, ...]

    @property
    def is_clean(self) -> bool:
        return not self.to_copy and not self.to_delete


def is_excluded(relative_path: Path) -> bool:
    for part in relative_path.parts:
        if part in EXCLUDED_NAMES:
            return True
        if any(fnmatch.fnmatch(part, pattern) for pattern in EXCLUDED_GLOBS):
            return True
    return False


def collect_files(root: Path) -> dict[Path, Path]:
    if not root.exists():
        return {}
    files: dict[Path, Path] = {}
    for item in root.rglob("*"):
        if not item.is_file() or item.is_symlink():
            continue
        rel = item.relative_to(root)
        if is_excluded(rel):
            continue
        files[rel] = item
    return files


def files_equal(left: Path, right: Path) -> bool:
    if left.stat().st_size != right.stat().st_size:
        return False
    return left.read_bytes() == right.read_bytes()


def build_sync_plan(skill_name: str, source_root: Path, target_root: Path) -> SyncPlan:
    src_dir = source_root / skill_name
    dst_dir = target_root / skill_name
    src_files = collect_files(src_dir)
    dst_files = collect_files(dst_dir)

    to_copy: list[Path] = []
    for rel, src_path in sorted(src_files.items()):
        dst_path = dst_files.get(rel)
        if dst_path is None or not files_equal(src_path, dst_path):
            to_copy.append(rel)

    to_delete = sorted(rel for rel in dst_files if rel not in src_files)
    return SyncPlan(
        skill_name=skill_name,
        to_copy=tuple(to_copy),
        to_delete=tuple(to_delete),
    )


def apply_sync_plan(plan: SyncPlan, source_root: Path, target_root: Path) -> None:
    src_dir = source_root / plan.skill_name
    dst_dir = target_root / plan.skill_name
    dst_dir.mkdir(parents=True, exist_ok=True)

    for rel in plan.to_copy:
        src_path = src_dir / rel
        dst_path = dst_dir / rel
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_path, dst_path)

    for rel in plan.to_delete:
        dst_path = dst_dir / rel
        dst_path.unlink(missing_ok=True)
        parent = dst_path.parent
        while parent != dst_dir and parent.exists():
            try:
                parent.rmdir()
            except OSError:
                break
            parent = parent.parent


def discover_skills(source_root: Path, requested: list[str] | None) -> list[str]:
    available = sorted(
        entry.name
        for entry in source_root.iterdir()
        if entry.is_dir() and (entry / "SKILL.md").is_file()
    )
    if not requested:
        return available
    unknown = sorted(set(requested) - set(available))
    if unknown:
        raise ValueError(f"Unknown skill(s): {', '.join(unknown)}")
    return sorted(dict.fromkeys(requested))


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Sync public skills from skills/ into ~/.agents/skills/."
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--check",
        action="store_true",
        help="Check whether installed copies match skills/ without modifying files.",
    )
    mode.add_argument(
        "--apply",
        action="store_true",
        help="Sync skills/ into the installed skills directory.",
    )
    parser.add_argument(
        "--skill",
        action="append",
        dest="skills",
        help="Specific skill name to check or sync (repeatable).",
    )
    parser.add_argument(
        "--target-root",
        type=Path,
        default=DEFAULT_TARGET_ROOT,
        help=f"Installed skills directory (default: {DEFAULT_TARGET_ROOT}).",
    )
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    target_root = args.target_root.expanduser().resolve()

    if not SKILLS_SOURCE_ROOT.is_dir():
        print(f"ERROR: skills directory not found: {SKILLS_SOURCE_ROOT}", file=sys.stderr)
        return 2

    try:
        skill_names = discover_skills(SKILLS_SOURCE_ROOT, args.skills)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if not skill_names:
        print("No skills found under skills/.")
        return 0

    plans = [build_sync_plan(name, SKILLS_SOURCE_ROOT, target_root) for name in skill_names]
    out_of_sync = False

    for plan in plans:
        if plan.is_clean:
            print(f"OK {plan.skill_name}: in sync")
            continue
        out_of_sync = True
        if args.check:
            print(
                f"DRIFT {plan.skill_name}: {len(plan.to_copy)} to copy, {len(plan.to_delete)} to delete"
            )
            for rel in plan.to_copy:
                print(f"  + {rel}")
            for rel in plan.to_delete:
                print(f"  - {rel}")
        else:
            apply_sync_plan(plan, SKILLS_SOURCE_ROOT, target_root)
            print(
                f"SYNCED {plan.skill_name}: {len(plan.to_copy)} copied, {len(plan.to_delete)} deleted"
            )

    if args.check and out_of_sync:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
