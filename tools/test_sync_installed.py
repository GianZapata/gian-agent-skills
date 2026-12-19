from __future__ import annotations

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path


TOOL_PATH = Path(__file__).resolve().parent / "sync-installed.py"


def load_sync_module():
    spec = importlib.util.spec_from_file_location("sync_installed", TOOL_PATH)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class SyncInstalledTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.mod = load_sync_module()
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.src = self.root / "src-skills"
        self.dst = self.root / "dst-skills"
        (self.src / "demo" / "references").mkdir(parents=True)
        (self.src / "demo" / "SKILL.md").write_text("v2", encoding="utf-8")
        (self.src / "demo" / "references" / "contract.md").write_text("new", encoding="utf-8")

        (self.dst / "demo" / "references").mkdir(parents=True)
        (self.dst / "demo" / "SKILL.md").write_text("v1", encoding="utf-8")
        (self.dst / "demo" / "obsolete.md").write_text("remove me", encoding="utf-8")
        (self.dst / "demo" / "ahorus-state").mkdir()
        (self.dst / "demo" / "ahorus-state" / "2026-11-26.json").write_text("{}", encoding="utf-8")
        (self.dst / "demo" / "evidence").mkdir()
        (self.dst / "demo" / "evidence" / "2026-11-26-draft.txt").write_text("draft", encoding="utf-8")
        (self.dst / "demo" / ".playwright-cli").mkdir()
        (self.dst / "demo" / ".playwright-cli" / "trace.log").write_text("trace", encoding="utf-8")
        (self.dst / "demo" / "local.auth-state.json").write_text("secret", encoding="utf-8")
        (self.src / "demo" / "evals").mkdir()
        (self.src / "demo" / "evals" / "cases.json").write_text("[]", encoding="utf-8")
        (self.dst / "demo" / "evals-results").mkdir()
        (self.dst / "demo" / "evals-results" / "run.json").write_text("{}", encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_apply_syncs_tracked_files_and_preserves_runtime_state(self) -> None:
        plan = self.mod.build_sync_plan("demo", self.src, self.dst)
        self.assertFalse(plan.is_clean)
        self.assertEqual(plan.to_copy, (Path("SKILL.md"), Path("references/contract.md")))
        self.assertEqual(plan.to_delete, (Path("obsolete.md"),))

        self.mod.apply_sync_plan(plan, self.src, self.dst)

        self.assertEqual((self.dst / "demo" / "SKILL.md").read_text(encoding="utf-8"), "v2")
        self.assertEqual(
            (self.dst / "demo" / "references" / "contract.md").read_text(encoding="utf-8"),
            "new",
        )
        self.assertFalse((self.dst / "demo" / "obsolete.md").exists())
        self.assertTrue((self.dst / "demo" / "ahorus-state" / "2026-11-26.json").is_file())
        self.assertTrue((self.dst / "demo" / "evidence" / "2026-11-26-draft.txt").is_file())
        self.assertTrue((self.dst / "demo" / ".playwright-cli" / "trace.log").is_file())
        self.assertTrue((self.dst / "demo" / "local.auth-state.json").is_file())
        self.assertFalse((self.dst / "demo" / "evals").exists())
        self.assertTrue((self.dst / "demo" / "evals-results" / "run.json").is_file())

        after = self.mod.build_sync_plan("demo", self.src, self.dst)
        self.assertTrue(after.is_clean)


if __name__ == "__main__":
    unittest.main()
