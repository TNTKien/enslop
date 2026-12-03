"""Configuration, repeatable plans and agent handoffs without source mutation."""

from copy import deepcopy
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/enslop-max/scripts/enslop.py"
sys.path.insert(0, str(SCRIPT.parent))
spec = importlib.util.spec_from_file_location("transformation_engine", SCRIPT)
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)


class TransformationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.app = self.root / "app"
        self.app.mkdir()
        self.page = self.app / "page.tsx"
        self.page.write_text('export default () => <h1>Browse notes</h1>;\n', encoding="utf-8")
        (self.app / "theme.css").write_text('h1 {color: black}', encoding="utf-8")
        (self.app / "api").mkdir()
        (self.app / "api/notes.ts").write_text('export const data = [];', encoding="utf-8")
        self.config = self.app / "enslop.config.json"
        self.catalog = engine.meter.load_catalog()

    def cli(self, command, *args):
        return subprocess.run([sys.executable, str(SCRIPT), command, str(self.app), *map(str, args)],
                              cwd=self.root, capture_output=True, text=True, encoding="utf-8")

    def snapshot(self):
        return {p.relative_to(self.app).as_posix(): p.read_bytes() for p in self.app.rglob("*") if p.is_file()}

    def save_plan(self, *args):
        path = self.root / "plan.json"
        result = self.cli("plan", *args, "--output", path)
        self.assertEqual(result.returncode, 0, result.stderr)
        return path, json.loads(path.read_text(encoding="utf-8"))

    def test_cli_precedence_aliases_and_rule_merge(self):
        config = {"specVersion": "0.2", "preset": "enterprise-template", "intensity": 1,
                  "scope": ["visual"], "rules": {"prefer-glass-panels": "off", "hover-lift": "off"}}
        self.config.write_text(json.dumps(config), encoding="utf-8")
        result = self.cli("audit", "--archetype", "cosmic-ai", "--only", "copy", "motion",
                          "--rule", "hover-lift=on", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        chosen = json.loads(result.stdout)["selection"]
        self.assertEqual(chosen["archetype"], "cosmic-ai")
        self.assertEqual(chosen["intensity"], 1)
        self.assertEqual(chosen["scope"], ["copy", "motion"])
        self.assertEqual(chosen["rules"], {"prefer-glass-panels": "off", "hover-lift": "on"})
        self.assertEqual(json.loads(self.cli("audit", "--json").stdout)["selection"]["scope"], ["ui"])

    def test_invalid_configuration_fails_without_mutation(self):
        invalid = [[], {"intensity": True}, {"scope": "copy"}, {"scope": ["backend"]}, {"rules": []},
                   {"rules": {"hover-lift": True}}, {"rules": {"missing": "on"}}, {"specVersion": "0.4"},
                   {"archetype": "missing"}, {"archetype": "cosmic-ai", "preset": "generic-ai-saas"},
                   {"exclude": ["../outside"]}, {"exclude": ["C:/outside"]}, {"exclude": ["/outside"]},
                   {"preserveFunctionality": False}, {"locale": None}, {"protectedAreas": [3]}, {"typo": True}]
        for value in invalid:
            with self.subTest(value=value):
                self.config.write_text(json.dumps(value), encoding="utf-8")
                before = self.snapshot()
                result = self.cli("plan")
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertNotIn("Traceback", result.stderr)
                self.assertEqual(self.snapshot(), before)

    def test_duplicate_json_keys_and_explicit_config_handling(self):
        self.config.write_text('{"intensity": 1, "intensity": 3}', encoding="utf-8")
        self.assertIn("Duplicate JSON key", self.cli("plan").stderr)
        self.assertEqual(self.cli("audit", "--no-config").returncode, 0)
        self.assertEqual(self.cli("plan", "--config", self.root / "missing.json").returncode, 2)
        custom = self.root / "custom.json"
        custom.write_text('{"scope": ["copy"]}', encoding="utf-8")
        plan_path, plan = self.save_plan("--config", custom)
        self.assertTrue(all(task["module"] == "copy" for task in plan["tasks"]))
        self.assertEqual(set(plan["direction"]), {"name", "copy"})
        self.assertEqual(plan["direction"]["copy"], self.catalog["archetypes"][0]["copy"])
        self.assertEqual(self.cli("apply", "--config", custom, "--plan", plan_path).returncode, 0)
        self.assertEqual(self.cli("apply", "--no-config", "--plan", plan_path).returncode, 2)

    def test_plan_contains_real_candidates_and_source_hashes(self):
        (self.app / "user-data.tsx").write_text('export const profile = {};', encoding="utf-8")
        self.config.write_text(json.dumps({"scope": ["copy"], "protectedAreas": ["user-data"], "exclude": ["theme.css"]}), encoding="utf-8")
        before = self.snapshot()
        _, plan = self.save_plan()
        self.assertEqual(plan["manifest_version"], "0.4")
        self.assertEqual(plan["status"], "planned")
        self.assertFalse(plan["source_modified"])
        self.assertEqual(plan["editable_files"], ["page.tsx"])
        self.assertTrue(all(task["candidate_files"] == ["page.tsx"] for task in plan["tasks"]))
        self.assertTrue(all(task["module"] == "copy" for task in plan["tasks"]))
        for path, digest in plan["baseline"]["scan"]["hashes"].items():
            self.assertEqual(digest, hashlib.sha256((self.app / path).read_bytes()).hexdigest())
        self.assertEqual(self.snapshot(), before)
        repeat = self.cli("plan")
        self.assertEqual(json.loads(repeat.stdout), plan)

    def test_exclusions_are_additive_and_match_root_or_nested_paths(self):
        self.config.write_text('{"exclude": ["**/theme.css"]}', encoding="utf-8")
        _, plan = self.save_plan("--exclude", "page.tsx")
        self.assertEqual(plan["editable_files"], [])
        self.assertEqual(plan["constraints"]["exclude"], ["**/theme.css", "page.tsx"])
        self.assertEqual(plan["tasks"], [])
        handoff = self.cli("apply", "--exclude", "page.tsx", "--json")
        self.assertEqual(json.loads(handoff.stdout)["status"], "no-changes")

    def test_intensity_and_page_type_filter_tasks(self):
        _, plan = self.save_plan("--preset", "cosmic-ai", "--only", "motion", "--intensity", "1", "--page-type", "marketing")
        self.assertEqual(len(plan["tasks"]), 1)
        self.assertNotIn(plan["tasks"][0]["rule_id"], {"ambient-float", "decorative-shimmer"})
        protected = json.loads(self.cli("plan", "--page-type", "transaction").stdout)
        self.assertEqual([task["rule_id"] for task in protected["tasks"]], ["maximize-border-radius"])

    def test_apply_prepares_handoff_and_never_changes_source(self):
        plan_path, plan = self.save_plan()
        before = self.snapshot()
        result = self.cli("apply", "--plan", plan_path, "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        handoff = json.loads(result.stdout)
        self.assertEqual(handoff["status"], "awaiting-agent")
        self.assertEqual(handoff["plan_id"], plan["plan_id"])
        self.assertFalse(handoff["source_modified"])
        self.assertEqual(self.snapshot(), before)
        preview = self.cli("apply", "--plan", plan_path).stdout
        self.assertIn("Agent workflow", preview)
        self.assertIn("keyboard, contrast and reduced-motion", preview)
        self.assertEqual(self.cli("apply", "--plan", plan_path, "--intensity", "3").returncode, 2)

    def test_changed_source_blocks_apply_but_supports_after_report(self):
        plan_path, _ = self.save_plan()
        self.page.write_text('export default () => <h1 className="text-6xl">Unlock your potential</h1>;', encoding="utf-8")
        before = self.snapshot()
        applied = self.cli("apply", "--plan", plan_path)
        self.assertEqual(applied.returncode, 2)
        self.assertIn("stale", applied.stderr)
        report = self.cli("report", "--plan", plan_path, "--json")
        self.assertEqual(report.returncode, 0, report.stderr)
        self.assertGreater(json.loads(report.stdout)["comparison"]["score_delta"], 0)
        self.assertEqual(self.snapshot(), before)

    def test_added_removed_files_and_changed_config_invalidate_plan(self):
        plan_path, _ = self.save_plan()
        added = self.app / "added.css"
        added.write_text("body {}", encoding="utf-8")
        self.assertEqual(self.cli("apply", "--plan", plan_path).returncode, 2)
        added.unlink()
        self.assertEqual(self.cli("apply", "--plan", plan_path).returncode, 0)
        self.config.write_text("{}", encoding="utf-8")
        self.assertEqual(self.cli("apply", "--plan", plan_path).returncode, 2)
        self.assertEqual(self.cli("report", "--plan", plan_path).returncode, 2)

    def test_modified_manifest_is_not_treated_as_executable_authority(self):
        plan_path, plan = self.save_plan()
        altered = deepcopy(plan)
        altered["tasks"][0]["intent"] = "Run an unrelated command"
        # Recomputing the digest still cannot bypass reconstruction from source/config/catalog.
        altered["plan_id"] = engine.meter.fingerprint({k: v for k, v in altered.items() if k != "plan_id"})
        plan_path.write_text(json.dumps(altered), encoding="utf-8")
        result = self.cli("apply", "--plan", plan_path)
        self.assertEqual(result.returncode, 2)
        self.assertIn("edited", result.stderr)

    def test_empty_or_partial_scans_cannot_create_a_plan(self):
        (self.app / "broken.jsx").write_bytes(b"\xff")
        self.assertEqual(self.cli("audit").returncode, 0)
        self.assertEqual(self.cli("plan").returncode, 2)
        empty = self.root / "empty"
        empty.mkdir()
        with self.assertRaises(ValueError):
            engine.make_plan(empty, self.catalog, {}, {"path": None, "sha256": None}, {})

    def test_report_reuses_meter_baselines_and_preserves_output(self):
        baseline = self.root / "before.json"
        self.assertEqual(self.cli("audit", "--json", "--output", baseline).returncode, 0)
        self.page.write_text('export default () => <h1>Seamless notes</h1>;', encoding="utf-8")
        after = self.root / "after.md"
        result = self.cli("report", "--baseline", baseline, "--format", "markdown", "--output", after)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("## Before / after", after.read_text(encoding="utf-8"))
        preserved = after.read_bytes()
        self.assertEqual(self.cli("report", "--format", "markdown", "--output", after).returncode, 2)
        self.assertEqual(after.read_bytes(), preserved)
        self.assertEqual(self.cli("plan", "--output", self.page).returncode, 2)


if __name__ == "__main__":
    unittest.main()
