from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "skills/gian-development-workflow/scripts/workspace-bootstrap.py"


def load_bootstrap():
    spec = importlib.util.spec_from_file_location("workspace_bootstrap", SCRIPT)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class FakeEngram:
    """Stands in for the engram CLI: cwd aliases keyed by directory."""

    def __init__(self, aliases: dict[str, str] | None = None):
        self.aliases = dict(aliases or {})
        self.calls: list[list[str]] = []

    def __call__(self, cmd: list[str], cwd: Path | None = None) -> tuple[int, str]:
        self.calls.append(cmd)
        directory = cmd[cmd.index("--cwd") + 1]
        if cmd[:4] == ["engram", "projects", "alias", "resolve"]:
            project = self.aliases.get(directory)
            cwd_alias = {"kind": "cwd", "key": directory, "project": project} if project else None
            return 0, json.dumps({"aliases": {"project": project, "cwd_alias": cwd_alias}})
        if cmd[:4] == ["engram", "projects", "alias", "set"]:
            self.aliases[directory] = cmd[cmd.index("--project") + 1]
            return 0, ""
        return 1, "unexpected"


def write_config(folder: Path, name: str, **extra) -> None:
    (folder / ".engram").mkdir(parents=True, exist_ok=True)
    (folder / ".engram/config.json").write_text(json.dumps({"project_name": name, **extra}))


def read_config(folder: Path) -> dict:
    return json.loads((folder / ".engram/config.json").read_text())


class StepEngramTest(unittest.TestCase):
    def setUp(self):
        self.bootstrap = load_bootstrap()
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "shop"
        self.api = self.root / "shop-api"
        self.web = self.root / "shop-web"
        for repo in (self.api, self.web):
            (repo / ".git").mkdir(parents=True)

    def tearDown(self):
        self.tmp.cleanup()

    def run_step(self, fake: FakeEngram, apply: bool = True):
        self.bootstrap.run = fake
        rep = self.bootstrap.Report(self.root, apply)
        self.bootstrap.step_engram(self.root, [self.api, self.web], rep)
        return rep

    def test_missing_root_config_is_created_with_folder_name(self):
        fake = FakeEngram()
        self.run_step(fake)
        self.assertEqual(read_config(self.root), {"project_name": "shop"})
        self.assertEqual(fake.aliases[str(self.api)], "shop")
        self.assertEqual(fake.aliases[str(self.web)], "shop")

    def test_existing_root_project_name_is_kept(self):
        write_config(self.root, "ironlift")
        fake = FakeEngram()
        rep = self.run_step(fake)
        self.assertEqual(read_config(self.root), {"project_name": "ironlift"})
        self.assertEqual(fake.aliases[str(self.api)], "ironlift")
        self.assertIn("ok - ironlift", "\n".join(rep.lines))

    def test_sub_repo_config_that_contradicts_root_is_rewritten(self):
        write_config(self.root, "shop")
        write_config(self.api, "shop-api", org="acme")
        fake = FakeEngram({str(self.api): "shop", str(self.web): "shop"})
        rep = self.run_step(fake)
        self.assertEqual(read_config(self.api), {"project_name": "shop", "org": "acme"})
        self.assertIn("shop-api config shop-api -> shop", "\n".join(rep.lines))

    def test_sub_repo_config_is_only_reported_without_apply(self):
        write_config(self.root, "shop")
        write_config(self.api, "shop-api")
        fake = FakeEngram({str(self.api): "shop", str(self.web): "shop"})
        rep = self.run_step(fake, apply=False)
        self.assertEqual(read_config(self.api), {"project_name": "shop-api"})
        self.assertIn("conflict - shop-api config shop-api -> shop", "\n".join(rep.lines))

    def test_sub_repo_alias_to_another_project_is_repointed(self):
        write_config(self.root, "shop")
        fake = FakeEngram({str(self.api): "shop-launcher", str(self.web): "shop"})
        self.run_step(fake)
        self.assertEqual(fake.aliases[str(self.api)], "shop")

    def test_stale_root_alias_is_repointed(self):
        write_config(self.root, "shop")
        fake = FakeEngram({str(self.root): "shop-old", str(self.api): "shop", str(self.web): "shop"})
        self.run_step(fake)
        self.assertEqual(fake.aliases[str(self.root)], "shop")

    def test_repo_nested_inside_a_sub_repo_follows_root(self):
        write_config(self.root, "shop")
        nested = self.api / "shop-core"
        (nested / ".git").mkdir(parents=True)
        write_config(nested, "shop-api")
        fake = FakeEngram({str(self.api): "shop", str(self.web): "shop", str(nested): "shop-api"})
        self.run_step(fake)
        self.assertEqual(read_config(nested), {"project_name": "shop"})
        self.assertEqual(fake.aliases[str(nested)], "shop")

    def test_consistent_workspace_changes_nothing(self):
        write_config(self.root, "shop")
        fake = FakeEngram({str(self.api): "shop", str(self.web): "shop"})
        rep = self.run_step(fake)
        self.assertFalse([call for call in fake.calls if call[3] == "set"])
        self.assertEqual(rep.lines, ["  engram     ok - shop"])


if __name__ == "__main__":
    unittest.main()
