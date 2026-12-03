"""Portable layout/metadata/archives, independent of any vendor's client."""

import importlib.util
import json
import sys
import subprocess
from pathlib import Path
import tempfile
import tomllib
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def import_from(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


validator = import_from(ROOT / "scripts/validate_skills.py", "validate_skills")
packager = import_from(ROOT / "scripts/package_skills.py", "package_skills")


class SkillDistributionTests(unittest.TestCase):
    def test_all_four_skills_match_portable_spec(self):
        self.assertEqual(validator.check(), [])

    def test_each_zip_contains_one_complete_skill(self):
        with tempfile.TemporaryDirectory() as folder:
            files = packager.package(Path(folder))
            self.assertEqual(len(files), 4)
            for archive_path in files:
                with zipfile.ZipFile(archive_path) as archive:
                    members = archive.namelist()
                    expected_root = archive_path.parent.name
                    self.assertIn(f"{expected_root}/SKILL.md", members)
                    self.assertEqual({m.split("/")[0] for m in members}, {expected_root})
                    self.assertFalse(any(".." in Path(m).parts for m in members))
                    self.assertTrue(any(m.endswith("/agents/openai.yaml") for m in members))
                    self.assertIsNone(archive.testzip())
                    with tempfile.TemporaryDirectory() as isolated:
                        archive.extractall(isolated)
                        skill = Path(isolated) / expected_root
                        self.assertEqual(validator.check_references(skill), [])
                        for name in ("slop-specification.md", "slop-catalog.json"):
                            self.assertEqual((skill / "references" / name).read_text(encoding="utf-8"),
                                             (ROOT / "spec" / name).read_text(encoding="utf-8"))
                        self.assertEqual({p.name for p in Path(isolated).iterdir()}, {expected_root})
                        if expected_root == "enslop-max":
                            app = Path(isolated) / "app"
                            app.mkdir()
                            (app / "index.html").write_text("<h1>A seamless experience</h1>", encoding="utf-8")
                            output = subprocess.check_output(
                                [sys.executable, str(skill / "scripts/slop_meter.py"), str(app), "--json"],
                                cwd=isolated, text=True, encoding="utf-8")
                            report = json.loads(output)
                            self.assertEqual(report["scanned_files"], 1)
                            self.assertEqual(report["report_version"], "0.3")
                            baseline = Path(isolated) / "before.json"
                            baseline.write_text(output, encoding="utf-8")
                            (app / "index.html").write_text('<h1 class="text-6xl">Unlock your potential</h1>', encoding="utf-8")
                            compared = subprocess.check_output(
                                [sys.executable, str(skill / "scripts/slop_meter.py"), str(app),
                                 "--baseline", str(baseline), "--format", "markdown"],
                                cwd=isolated, text=True, encoding="utf-8")
                            self.assertIn("## Before / after", compared)
                            self.assertIn("prefer-oversized-headings", compared)
                            engine = [sys.executable, str(skill / "scripts/enslop.py")]
                            plan = Path(isolated) / "plan.json"
                            subprocess.check_call([*engine, "plan", str(app), "--output", str(plan)], cwd=isolated)
                            handoff = json.loads(subprocess.check_output(
                                [*engine, "apply", str(app), "--plan", str(plan), "--json"],
                                cwd=isolated, text=True, encoding="utf-8"))
                            self.assertEqual(handoff["status"], "awaiting-agent")
                            self.assertFalse(handoff["source_modified"])
                            self.assertEqual((app / "index.html").read_text(encoding="utf-8"),
                                             '<h1 class="text-6xl">Unlock your potential</h1>')
                            (app / "index.html").write_text('<h1>Browse notes</h1>', encoding="utf-8")
                            after = json.loads(subprocess.check_output(
                                [*engine, "report", str(app), "--plan", str(plan), "--json"],
                                cwd=isolated, text=True, encoding="utf-8"))
                            self.assertLess(after["comparison"]["score_delta"], 0)
                            self.assertEqual(after["certification"]["quality_status"], "not-reviewed")
                            badge = subprocess.check_output([*engine, "report", str(app), "--format", "svg"],
                                                            cwd=isolated, text=True, encoding="utf-8")
                            self.assertIn("static", badge)
                            custom = json.loads(subprocess.check_output(
                                [*engine, "plan", str(app), "--preset-file", str(skill / "references/community-preset.example.json")],
                                cwd=isolated, text=True, encoding="utf-8"))
                            self.assertEqual(custom["selection"]["archetype"], "paperclip-productivity")

    def test_claude_plugin_reuses_canonical_skills(self):
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["name"], "enslop")
        self.assertNotIn("skills", plugin)  # Claude discovers the canonical skills/ folder
        self.assertEqual({p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}, validator.EXPECTED)

    def test_release_versions_agree(self):
        package = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        cli = subprocess.check_output([sys.executable, str(ROOT / "skills/enslop-max/scripts/enslop.py"), "--version"],
                                      cwd=ROOT, text=True, encoding="utf-8").strip()
        self.assertEqual(package["project"]["version"], plugin["version"])
        self.assertEqual(cli, f"enslop {plugin['version']}")


if __name__ == "__main__":
    unittest.main()
