"""Read-only scoring, actionable evidence, honest coverage and portable reports."""

from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "skills/enslop-max/scripts/slop_meter.py"

spec = importlib.util.spec_from_file_location("slop_meter", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class SlopMeterTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.app = self.root / "app"
        self.app.mkdir()
        self.code = self.app / "index.html"
        self.code.write_text('<h1>Browse notes</h1>\n<button>Open note</button>\n', encoding="utf-8")

    def cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), str(self.app), *map(str, args)],
                              cwd=self.root, capture_output=True, text=True, encoding="utf-8")

    def test_detects_slop_without_mutating_input(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            code = root / "index.html"
            original = "<h1>Unlock a seamless experience ✨</h1><style>.x{background:linear-gradient(red,blue);}</style>"
            code.write_text(original, encoding="utf-8")
            result = module.analyze(root)
            self.assertGreater(result["slop_score"], 0)
            self.assertEqual(result["scanned_files"], 1)
            self.assertEqual(code.read_text(encoding="utf-8"), original)

    def test_skips_dependencies_and_unknown_formats(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            dep = root / "node_modules"
            dep.mkdir()
            (dep / "fake.jsx").write_text("✨ linear-gradient()", encoding="utf-8")
            (root / "notes.txt").write_text("✨ linear-gradient()", encoding="utf-8")
            self.assertEqual(module.analyze(root)["scanned_files"], 0)

    def test_json_cli(self):
        with tempfile.TemporaryDirectory() as temp:
            (Path(temp) / "main.tsx").write_text("const c = '✨';", encoding="utf-8")
            output = subprocess.check_output([sys.executable, str(SCRIPT), temp, "--json"], text=True)
            report = json.loads(output)
            self.assertTrue(0 <= report["slop_score"] <= 100)
            self.assertEqual(report["scanned_files"], 1)

    def test_detailed_report_has_locations_and_bounded_dimensions(self):
        self.code.write_text('<h1>Browse notes</h1>\n<div class="rounded-3xl">Unlock a seamless experience ✨</div>\n', encoding="utf-8")
        before = self.code.read_bytes()
        report = module.analyze(self.app)
        self.assertEqual(report["report_version"], "0.3")
        self.assertEqual(report["spec_version"], "0.2")
        self.assertEqual(report["analysis_kind"], "static-source")
        self.assertEqual(report["visual_analysis"], "not-run")
        self.assertTrue(report["scan"]["complete"])
        self.assertEqual(report["scan"]["files"], ["index.html"])
        self.assertTrue(all(0 <= value <= 100 for value in report["dimension_scores"].values()))
        rules = {r["id"]: r for r in report["rules"]}
        self.assertEqual(set(rules), {r["id"] for r in module.load_catalog()["rules"]})
        evidence = rules["maximize-border-radius"]["evidence"][0]
        self.assertEqual((evidence["file"], evidence["line"], evidence["column"]), ("index.html", 2, 13))
        self.assertEqual(self.code.read_bytes(), before)
        self.assertEqual(module.analyze(self.app), report)

    def test_duplicate_files_cannot_keep_inflating_score(self):
        self.code.write_text('seamless seamless seamless', encoding="utf-8")
        first = module.analyze(self.app)
        for index in range(12):
            (self.app / f"duplicate-{index}.html").write_text(self.code.read_text(encoding="utf-8"), encoding="utf-8")
        repeated = module.analyze(self.app)
        self.assertEqual(first["slop_score"], repeated["slop_score"])
        self.assertEqual(first["dimension_scores"], repeated["dimension_scores"])
        rule = next(r for r in repeated["rules"] if r["id"] == "inject-ai-buzzwords")
        self.assertEqual(rule["matches"], 39)
        self.assertEqual(rule["matched_files"], 13)
        self.assertEqual(len(rule["evidence"]), module.MAX_EVIDENCE)
        self.assertTrue(rule["evidence_truncated"])

    def test_before_after_reports_rule_and_file_changes(self):
        baseline = module.analyze(self.app)
        self.code.write_text('<h1 class="text-6xl">Unlock your potential</h1>\n', encoding="utf-8")
        (self.app / "theme.css").write_text('.hero{background:linear-gradient(violet,cyan);border-radius:32px}', encoding="utf-8")
        after = module.analyze(self.app)
        diff = module.compare_reports(after, baseline)
        self.assertGreater(diff["score_delta"], 0)
        self.assertGreater(diff["dimension_deltas"]["visual"], 0)
        self.assertGreater(diff["dimension_deltas"]["copy"], 0)
        self.assertIn("prefer-purple-gradient", diff["new_signals"])
        self.assertEqual(diff["added_files"], ["theme.css"])
        (self.app / "theme.css").unlink()
        removed = module.compare_reports(module.analyze(self.app), after)
        self.assertEqual(removed["removed_files"], ["theme.css"])
        self.assertIn("prefer-purple-gradient", removed["lost_signals"])
        self.assertLess(removed["score_delta"], 0)

    def test_incompatible_and_malformed_baselines_are_rejected(self):
        report = module.analyze(self.app)
        variants = [None, [], {"slop_score": 12}]
        for key, value in (("scoring_version", "0.2"), ("catalog_sha256", "other"), ("slop_score", 99),
                           ("target", {}), ("scan", {}), ("rules", []), ("rules", [None] * 14)):
            variant = deepcopy(report)
            variant[key] = value
            variants.append(variant)
        invalid_count = deepcopy(report)
        invalid_count["rules"][0]["matches"] = True
        variants.append(invalid_count)
        different_target = deepcopy(report)
        different_target["target"]["path"] += "/other"
        variants.append(different_target)
        different_scope = module.analyze(self.app, scope=["copy"])
        variants.append(different_scope)
        for baseline in variants:
            with self.subTest(baseline=baseline):
                with self.assertRaises(ValueError):
                    module.compare_reports(report, baseline)

    def test_recommendations_respect_scope_rules_page_and_intensity(self):
        report = module.analyze(self.app, archetype="cosmic-ai", intensity=1, scope=["motion"],
                                page_type="marketing", overrides={"entrance-reveal": "off"})
        self.assertEqual([r["rule_id"] for r in report["recommendations"]], ["hover-lift"])
        self.assertEqual(report["recommendations"][0]["budget"]["maxVisibleLoops"], 0)
        self.assertEqual(report["slop_score"], module.analyze(self.app)["slop_score"])
        protected = module.analyze(self.app, page_type="transaction")
        self.assertEqual([r["rule_id"] for r in protected["recommendations"]], ["maximize-border-radius"])
        self.assertTrue(all(r["requires_review"] for r in protected["recommendations"]))
        self.assertEqual(module.analyze(self.app, scope=[])["recommendations"], [])
        alias = module.analyze(self.app, scope=["visual"])
        self.assertEqual(alias["selection"]["scope"], ["ui"])

    def test_override_can_enable_an_archetype_candidate(self):
        report = module.analyze(self.app, archetype="enterprise-template", scope=["motion"],
                                overrides={"hover-lift": "off", "entrance-reveal": "off", "ambient-float": "on"})
        self.assertEqual([r["rule_id"] for r in report["recommendations"]], ["ambient-float"])

    def test_no_source_scan_cannot_claim_comparison_or_recommendations(self):
        self.code.unlink()
        empty = module.analyze(self.app)
        self.assertEqual(empty["label"], "No source evidence")
        self.assertEqual(empty["recommendations"], [])
        self.assertTrue(all(r["status"] == "unscanned" for r in empty["rules"]))
        with self.assertRaises(ValueError):
            module.compare_reports(empty, empty)

    def test_partial_scans_explain_omissions_and_disable_comparison(self):
        full = module.analyze(self.app)
        with patch.object(module, "MAX_FILE_BYTES", 5):
            large = module.analyze(self.app)
        self.assertFalse(large["scan"]["complete"])
        self.assertEqual(large["scan"]["skipped_files"][0]["reason"], "too-large")
        (self.app / "broken.jsx").write_bytes(b"\xff")
        broken = module.analyze(self.app)
        self.assertFalse(broken["scan"]["complete"])
        self.assertEqual(broken["scan"]["skipped_files"][0]["reason"], "invalid-utf8")
        with patch.object(module, "MAX_FILES", 1):
            limited = module.analyze(self.app)
        self.assertTrue(limited["scan"]["truncated"])
        for partial in (large, broken, limited):
            self.assertEqual(partial["recommendations"], [])
            with self.assertRaises(ValueError):
                module.compare_reports(partial, full)

    def test_unreadable_file_is_reported(self):
        original_open = Path.open

        def denied(path, *args, **kwargs):
            if path.resolve() == self.code.resolve():
                raise PermissionError("test denied")
            return original_open(path, *args, **kwargs)

        with patch.object(Path, "open", denied):
            report = module.analyze(self.app)
        self.assertFalse(report["scan"]["complete"])
        self.assertEqual(report["scan"]["skipped_files"][0]["reason"], "unreadable-file")

    def test_linked_sources_are_not_followed(self):
        outside = self.root / "external.html"
        outside.write_text("seamless", encoding="utf-8")
        link = self.app / "linked.html"
        try:
            link.symlink_to(outside)
        except (OSError, NotImplementedError):
            self.skipTest("Symlink creation is unavailable on this system")
        report = module.analyze(self.app)
        self.assertEqual(report["scanned_files"], 1)
        self.assertFalse(report["scan"]["complete"])
        self.assertEqual(report["slop_score"], 0)

    def test_directory_links_and_nonregular_files_are_skipped(self):
        linked_folder = self.app / "linked"
        linked_folder.mkdir()
        (linked_folder / "ignored.html").write_text("seamless", encoding="utf-8")
        original_is_link = module.is_link

        def linked(path):
            return path.name == "linked" or original_is_link(path)

        with patch.object(module, "is_link", linked):
            report = module.analyze(self.app)
        self.assertEqual(report["scanned_files"], 1)
        self.assertEqual(report["scan"]["skipped_files"][0]["reason"], "linked-directory")
        original_is_file = Path.is_file

        def nonregular(path):
            return False if path.resolve() == self.code.resolve() else original_is_file(path)

        with patch.object(Path, "is_file", nonregular):
            report = module.analyze(self.app)
        self.assertTrue(any(item["reason"] == "non-regular-file" for item in report["scan"]["skipped_files"]))

    def test_missing_or_invalid_source_is_rejected(self):
        with self.assertRaises(ValueError):
            module.analyze(self.root / "missing")
        unsupported = self.root / "notes.txt"
        unsupported.write_text("seamless", encoding="utf-8")
        with self.assertRaises(ValueError):
            module.analyze(unsupported)
        single = module.analyze(self.code)
        self.assertEqual(single["target"]["kind"], "file")
        self.assertEqual(single["scanned_files"], 1)

    def test_output_formats_and_baseline_cli_round_trip(self):
        baseline = self.root / "before.json"
        saved = self.cli("--json", "--output", baseline)
        self.assertEqual(saved.returncode, 0, saved.stderr)
        self.assertEqual(saved.stdout, "")
        self.code.write_text('<h1>Unlock a seamless experience ✨</h1>', encoding="utf-8")
        compared = self.cli("--json", "--baseline", baseline)
        self.assertEqual(compared.returncode, 0, compared.stderr)
        self.assertGreater(json.loads(compared.stdout)["comparison"]["score_delta"], 0)
        markdown = self.root / "after.md"
        rendered = self.cli("--format", "markdown", "--baseline", baseline, "--output", markdown)
        self.assertEqual(rendered.returncode, 0, rendered.stderr)
        self.assertIn("## Before / after", markdown.read_text(encoding="utf-8"))
        self.assertIn("Visual analysis: not run", markdown.read_text(encoding="utf-8"))
        text = self.cli()
        self.assertEqual(text.returncode, 0, text.stderr)
        self.assertIn("Slop Score:", text.stdout)
        text_file = self.root / "after.txt"
        self.assertEqual(self.cli("--output", text_file).returncode, 0)
        self.assertTrue(text_file.is_file())

    def test_cli_never_overwrites_a_report_or_source(self):
        existing = self.root / "before.json"
        existing.write_text("preserve this", encoding="utf-8")
        before = self.code.read_bytes()
        self.assertNotEqual(self.cli("--json", "--output", existing).returncode, 0)
        self.assertEqual(existing.read_text(encoding="utf-8"), "preserve this")
        self.assertNotEqual(self.cli("--output", self.code).returncode, 0)
        self.assertEqual(self.code.read_bytes(), before)

    def test_cli_errors_are_actionable(self):
        invalid_json = self.root / "invalid.json"
        invalid_json.write_text("{bad json", encoding="utf-8")
        for args in (("--archetype", "unknown"), ("--rule", "unknown=off"),
                     ("--rule", "hover-lift=maybe"), ("--baseline", invalid_json), ("--intensity", "4")):
            result = self.cli(*args)
            self.assertEqual(result.returncode, 2)
            self.assertNotIn("Traceback", result.stderr)

    def test_markdown_escapes_source_markup(self):
        report = module.analyze(self.app)
        report["rules"][0]["evidence"] = [{"file": "[click](evil).html", "line": 1, "column": 1, "match": "<script>alert(1)</script>"}]
        output = module.render_report(report, "markdown")
        self.assertNotIn("<script>", output)
        self.assertNotIn("[click](evil)", output)


if __name__ == "__main__":
    unittest.main()
