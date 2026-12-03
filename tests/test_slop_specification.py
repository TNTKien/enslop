"""Contract integrity and generated bundles must survive standalone distribution."""

from copy import deepcopy
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from sync_spec import SKILL_NAMES, SPEC_FILES, sync, validate_catalog
from validate_skills import check_references


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads((ROOT / "spec/slop-catalog.json").read_text(encoding="utf-8"))

    def test_existing_presets_are_valid_archetypes(self):
        self.assertEqual(validate_catalog(self.catalog), [])
        self.assertTrue({"generic-ai-saas", "glassy-startup", "violet-dashboard", "cosmic-ai", "enterprise-template"}
                        <= {a["id"] for a in self.catalog["archetypes"]})

    def test_rejects_broken_rule_contracts(self):
        mutations = [
            lambda c: c["rules"].append(deepcopy(c["rules"][0])),
            lambda c: c["archetypes"][0]["rules"].append("unknown-rule"),
            lambda c: c["rules"][0].update(module="backend"),
            lambda c: c["rules"][0].update(pageTypes=["invented-page"]),
            lambda c: c["rules"][0].update(acceptance=""),
            lambda c: c["archetypes"][0].update(rules=["hover-lift"]),
            lambda c: c.update(defaults={"archetype": "missing", "intensity": 2}),
            lambda c: c.update(specVersion="99"),
        ]
        for index, mutate in enumerate(mutations):
            with self.subTest(index=index):
                catalog = deepcopy(self.catalog)
                mutate(catalog)
                self.assertTrue(validate_catalog(catalog))

    def test_rejects_invalid_intensity_budgets(self):
        mutations = [
            lambda c: c["intensities"][0].update(level=True),
            lambda c: c["intensities"][1]["ui"].update(treatmentsPerScreen=[6, 4]),
            lambda c: c["intensities"][1]["copy"].update(maxBuzzwordsPerSection=-1),
            lambda c: c["intensities"][0]["motion"].update(maxVisibleLoops=1),
            lambda c: c["intensities"][2]["motion"].update(maxVisibleLoops=0),
            lambda c: c["intensities"][2]["motion"].update(maxHoverLiftPx="six"),
        ]
        for index, mutate in enumerate(mutations):
            with self.subTest(index=index):
                catalog = deepcopy(self.catalog)
                mutate(catalog)
                self.assertTrue(validate_catalog(catalog))

    def test_rejects_malformed_catalog_without_crashing(self):
        for value in (None, [], {}, {"rules": [None]}, {"archetypes": [{"id": []}]}, {"intensities": [{}]}):
            with self.subTest(value=value):
                self.assertTrue(validate_catalog(value))

    def test_example_config_uses_supported_values(self):
        config = json.loads((ROOT / "skills/enslop-max/assets/enslop.config.example.json").read_text(encoding="utf-8"))
        self.assertEqual(config["specVersion"], self.catalog["specVersion"])
        self.assertIn(config["archetype"], {a["id"] for a in self.catalog["archetypes"]})
        self.assertIn(config["intensity"], {i["level"] for i in self.catalog["intensities"]})
        self.assertTrue(set(config["scope"]) <= {"ui", "copy", "motion"})
        self.assertTrue(set(config["rules"]) <= {r["id"] for r in self.catalog["rules"]})
        self.assertTrue(set(config["rules"].values()) <= {"on", "off"})


class BundleTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        shutil.copytree(ROOT / "spec", self.root / "spec")
        shutil.copytree(ROOT / "presets", self.root / "presets")
        shutil.copytree(ROOT / "skills", self.root / "skills", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))

    def snapshot(self):
        return {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}

    def test_check_is_read_only_and_sync_is_idempotent(self):
        before = self.snapshot()
        self.assertEqual(sync(self.root, check_only=True), [])
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(sync(self.root), [])
        after = self.snapshot()
        self.assertEqual(sync(self.root), [])
        self.assertEqual(self.snapshot(), after)

    def test_detects_missing_and_stale_copies_then_repairs(self):
        missing = self.root / "skills/enslop-ui/references/slop-catalog.json"
        missing.unlink()
        stale = self.root / "skills/enslop-copy/references/slop-specification.md"
        stale.write_text("stale", encoding="utf-8")
        before = self.snapshot()
        errors = sync(self.root, check_only=True)
        self.assertEqual(len(errors), 2)
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(sync(self.root), [])
        self.assertEqual(sync(self.root, check_only=True), [])
        for skill in SKILL_NAMES:
            for name in SPEC_FILES:
                self.assertEqual((self.root / "skills" / skill / "references" / name).read_text(encoding="utf-8"),
                                 (self.root / "spec" / name).read_text(encoding="utf-8"))

    def test_invalid_source_cannot_replace_bundles(self):
        source = self.root / "spec/slop-catalog.json"
        source.write_text('{"specVersion": "broken"}', encoding="utf-8")
        before = self.snapshot()
        self.assertTrue(sync(self.root))
        self.assertEqual(self.snapshot(), before)

    def test_invalid_preset_example_cannot_replace_bundles(self):
        source = self.root / "presets/paperclip-productivity.json"
        source.write_text('{"preset_version": "broken"}', encoding="utf-8")
        before = self.snapshot()
        self.assertTrue(sync(self.root))
        self.assertEqual(self.snapshot(), before)

    def test_transitive_references_cannot_escape_a_skill(self):
        skill = self.root / "skills/enslop-copy"
        self.assertEqual(check_references(skill), [])
        # This target exists, but resolving it requires a sibling installation.
        (skill / "references/escape.md").write_text("[external](../../enslop-ui/SKILL.md)", encoding="utf-8")
        self.assertTrue(check_references(skill))

    def test_transitive_missing_reference_is_reported(self):
        skill = self.root / "skills/enslop-ui"
        (skill / "references/slop-catalog.json").unlink()
        self.assertTrue(check_references(skill))

    def test_packaging_refuses_a_stale_bundle(self):
        shutil.copytree(ROOT / "scripts", self.root / "scripts", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        shutil.copytree(ROOT / ".claude-plugin", self.root / ".claude-plugin")
        (self.root / "skills/enslop-motion/references/slop-catalog.json").write_text("{}", encoding="utf-8")
        result = subprocess.run([sys.executable, str(self.root / "scripts/package_skills.py")],
                                cwd=self.root, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("stale slop-catalog.json", result.stderr)
        self.assertFalse((self.root / "dist").exists())


if __name__ == "__main__":
    unittest.main()
