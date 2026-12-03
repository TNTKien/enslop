"""Smoke tests for the optional meme Slop Meter."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/enslop-max/scripts/slop_meter.py"

spec = importlib.util.spec_from_file_location("slop_meter", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class SlopMeterTests(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
