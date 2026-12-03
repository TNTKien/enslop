"""Community presets, attributed review results, badge output and compatibility."""

from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/enslop-max/scripts"))
import enslop as engine
import certification
import presets


class CertifiedSlopTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.app = self.root / "app"
        self.app.mkdir()
        (self.app / "index.html").write_text('<h1>My notes</h1>', encoding="utf-8")
        self.catalog = engine.meter.load_catalog()
        self.preset = json.loads((ROOT / "presets/paperclip-productivity.json").read_text(encoding="utf-8"))
        self.preset_path = self.root / "preset.json"
        self.preset_path.write_text(json.dumps(self.preset), encoding="utf-8")
        self.plan = engine.make_plan(self.app, self.catalog, {}, {"path": None, "sha256": None}, {})
        self.plan_path = self.root / "plan.json"
        self.plan_path.write_text(json.dumps(self.plan), encoding="utf-8")

    def cli(self, *args):
        return subprocess.run([sys.executable, str(ROOT / "skills/enslop-max/scripts/enslop.py"), *map(str, args)],
                              cwd=self.root, capture_output=True, text=True, encoding="utf-8")

    def result(self, report):
        return {"result_version": "1.0", "plan_id": self.plan["plan_id"],
                "source_snapshot": certification.source_snapshot(report), "reviewer": "Test reviewer",
                "rules": [{"rule_id": t["rule_id"], "status": "applied", "files": ["index.html"], "note": "Fixture assertion."} for t in self.plan["tasks"]],
                "checks": [{"id": key, "status": "pass", "evidence": "Synthetic test assertion, not a browser check."} for key in sorted(certification.CHECK_IDS)]}

    def test_preset_extends_without_mutating_or_replacing_catalog(self):
        original = deepcopy(self.catalog)
        extended = presets.extend_catalog(self.catalog, self.preset)
        self.assertEqual(self.catalog, original)
        self.assertEqual(extended["defaults"]["archetype"], self.preset["id"])
        self.assertEqual(extended["rules"], original["rules"])
        for patch in ({"id": "cosmic-ai"}, {"rules": ["unknown"]}, {"rules": ["hover-lift"]}, {"preset_version": "2"}, {"hook": "run me"}, {"ui": []}):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                presets.extend_catalog(self.catalog, self.preset | patch)

    def test_custom_config_roundtrip_and_changed_preset_rejected(self):
        config = self.app / "enslop.config.json"
        config.write_text(json.dumps({"presetFile": "../preset.json", "scope": ["copy"]}), encoding="utf-8")
        path = self.root / "custom-plan.json"
        self.assertEqual(self.cli("plan", self.app, "--output", path).returncode, 0)
        planned = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(planned["selection"]["archetype"], self.preset["id"])
        self.assertEqual(set(planned["direction"]), {"name", "copy"})
        self.assertEqual(self.cli("apply", self.app, "--plan", path).returncode, 0)
        self.assertEqual(self.cli("report", self.app, "--plan", path).returncode, 0)
        self.preset_path.write_text(json.dumps(self.preset, indent=2), encoding="utf-8")
        self.assertIn("preset file changed", self.cli("apply", self.app, "--plan", path).stderr)

    def test_explicit_preset_path_and_validation_command(self):
        self.assertEqual(self.cli("validate-preset", self.preset_path).returncode, 0)
        result = self.cli("audit", self.app, "--preset-file", self.preset_path, "--archetype", "cosmic-ai", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["selection"]["archetype"], "cosmic-ai")
        self.assertEqual(json.loads(result.stdout)["preset_source"]["author"], self.preset["author"])
        self.preset_path.write_text('{"id": "a", "id": "b"}', encoding="utf-8")
        self.assertIn("Duplicate JSON key", self.cli("validate-preset", self.preset_path).stderr)

    def test_v04_saved_plans_remain_reusable(self):
        self.plan["engine_version"] = "0.4.0"
        self.plan["plan_id"] = engine.meter.fingerprint({k: v for k, v in self.plan.items() if k != "plan_id"})
        self.plan_path.write_text(json.dumps(self.plan), encoding="utf-8")
        result = self.cli("apply", self.app, "--plan", self.plan_path, "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["plan_id"], self.plan["plan_id"])

    def test_static_report_does_not_invent_checks_and_svg_is_accessible(self):
        output = self.cli("report", self.app, "--json")
        report = json.loads(output.stdout)
        self.assertEqual(report["report_version"], "0.3")
        self.assertEqual(report["certification"]["quality_status"], "not-reviewed")
        self.assertEqual(report["certification"]["visual_analysis"], "not-run")
        svg = self.cli("report", self.app, "--format", "svg").stdout
        root = ET.fromstring(svg)
        self.assertEqual(root.attrib["role"], "img")
        self.assertIn("static", svg)
        self.assertIn(report["certification"]["source_snapshot"], svg)
        destination = self.root / "badge.svg"
        self.assertEqual(self.cli("report", self.app, "--format", "svg", "--output", destination).returncode, 0)
        first = destination.read_bytes()
        self.assertEqual(self.cli("report", self.app, "--format", "svg", "--output", destination).returncode, 2)
        self.assertEqual(destination.read_bytes(), first)

    def test_empty_and_partial_scan_badges_do_not_certify(self):
        (self.app / "index.html").unlink()
        self.assertIn("not certified", self.cli("report", self.app, "--format", "svg").stdout)
        (self.app / "bad.ts").write_bytes(b"\xff")
        self.assertIn("not certified", self.cli("report", self.app, "--format", "svg").stdout)

    def test_attributed_results_pending_failed_and_stale(self):
        report = engine.audit(self.app, self.plan["selection"])
        result = self.result(report)
        self.assertEqual(certification.summarize(report, self.plan, result)["quality_status"], "reported-pass")
        result["checks"][0]["status"] = "not-run"
        self.assertEqual(certification.summarize(report, self.plan, result)["quality_status"], "incomplete")
        result["checks"][0]["status"] = "fail"
        self.assertEqual(certification.summarize(report, self.plan, result)["quality_status"], "reported-fail")
        (self.app / "index.html").write_text('<h1>New text</h1>', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "snapshot"):
            certification.summarize(engine.audit(self.app, self.plan["selection"]), self.plan, result)

    def test_skipped_rules_and_missing_checks_cannot_report_a_pass(self):
        report = engine.audit(self.app, self.plan["selection"])
        result = self.result(report)
        for rule in result["rules"]:
            rule.update(status="skipped", files=[], note="Not applicable to this fixture.")
        self.assertEqual(certification.summarize(report, self.plan, result)["quality_status"], "incomplete")
        for check in result["checks"]:
            if check["id"] == "functionality":
                check["status"] = "not-applicable"
        with self.assertRaisesRegex(ValueError, "always apply"):
            certification.summarize(report, self.plan, result)

    def test_result_checks_scope_and_does_not_execute_evidence(self):
        (self.app / "api").mkdir()
        (self.app / "api/route.ts").write_text("export const data = []", encoding="utf-8")
        report = engine.audit(self.app, self.plan["selection"])
        result = self.result(report)
        result["checks"][0]["evidence"] = '<script>alert(1)</script> & never execute this'
        summary = certification.summarize(report, self.plan, result)
        self.assertEqual(summary["scope_violations"], ["api/route.ts"])
        self.assertEqual(summary["quality_status"], "reported-fail")
        report["certification"] = summary
        self.assertNotIn("<script>", certification.render_report(report, "markdown"))
        result["rules"][0]["files"] = ["api/route.ts"]
        with self.assertRaises(ValueError):
            certification.summarize(report, self.plan, result)

    def test_malformed_and_incomplete_results_fail_cleanly(self):
        report = engine.audit(self.app, self.plan["selection"])
        for field, value in (("reviewer", ""), ("rules", []), ("checks", []), ("result_version", "99")):
            result = self.result(report)
            result[field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                certification.summarize(report, self.plan, result)
        result_path = self.root / "result.json"
        result_path.write_text(json.dumps(self.result(report)), encoding="utf-8")
        self.assertEqual(self.cli("report", self.app, "--result", result_path).returncode, 2)
        reviewed = self.cli("report", self.app, "--plan", self.plan_path, "--result", result_path, "--json")
        self.assertEqual(reviewed.returncode, 0, reviewed.stderr)
        self.assertEqual(json.loads(reviewed.stdout)["certification"]["reviewer"], "Test reviewer")
        for section, field in (("rules", "status"), ("checks", "status"), ("rules", "files")):
            result = self.result(report)
            result[section][0][field] = {"invalid": True}
            result_path.write_text(json.dumps(result), encoding="utf-8")
            bad = self.cli("report", self.app, "--plan", self.plan_path, "--result", result_path)
            self.assertEqual(bad.returncode, 2)
            self.assertNotIn("Traceback", bad.stderr)

    def test_source_workflow_across_supported_component_formats(self):
        sources = {
            "page.html": ('<h1>Notes</h1>', '<h1 class="text-6xl">Seamless notes</h1>'),
            "page.tsx": ('export default () => <h1>Notes</h1>;', 'export default () => <h1 className="text-6xl">Seamless notes</h1>;'),
            "page.vue": ('<template><h1>Notes</h1></template>', '<template><h1 class="text-6xl">Seamless notes</h1></template>'),
            "page.svelte": ('<h1>Notes</h1>', '<h1 class="text-6xl">Seamless notes</h1>'),
            "page.astro": ('---\nconst title = "Notes";\n---\n<h1>{title}</h1>', '---\nconst title = "Seamless notes";\n---\n<h1 class="text-6xl">{title}</h1>'),
        }
        for name, (before, after) in sources.items():
            with self.subTest(name=name):
                target = self.root / name
                target.write_text(before, encoding="utf-8")
                plan = self.root / (name + ".json")
                self.assertEqual(self.cli("plan", target, "--output", plan).returncode, 0)
                self.assertEqual(self.cli("apply", target, "--plan", plan).returncode, 0)
                target.write_text(after, encoding="utf-8")
                result = self.cli("report", target, "--plan", plan, "--json")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertGreater(json.loads(result.stdout)["comparison"]["score_delta"], 0)


if __name__ == "__main__":
    unittest.main()
