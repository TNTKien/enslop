"""Prepared examples must preserve behavior and publish scores for the actual source."""

from html.parser import HTMLParser
import json
from pathlib import Path
import sys
import tempfile
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_showcase as showcase


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])


class ShowcaseTests(unittest.TestCase):
    def test_archived_examples_are_fresh(self):
        showcase.sync_examples(check=True)

    def test_all_variants_preserve_behavior_and_honor_module_scope(self):
        for case in showcase.CASES:
            for archetype in showcase.PALETTES:
                for level in (1, 2, 3):
                    with self.subTest(case=case["id"], archetype=archetype, level=level):
                        before, after, implemented = showcase.transform(case, archetype, level)
                        showcase.assert_preserved(before, after, case)
                        files, report = showcase.artifacts(case, archetype, level, before, after, implemented)
                        result = json.loads(files["result.json"])
                        self.assertEqual(report["certification"]["quality_status"], "incomplete")
                        self.assertEqual(report["certification"]["scope_violations"], [])
                        self.assertEqual(report["certification"]["visual_analysis"], "not-run")
                        self.assertEqual(result["source_snapshot"], report["certification"]["source_snapshot"])
                        self.assertNotIn(str(ROOT), files["report.json"])
                        if level == 1:
                            self.assertNotIn("animation:", after["style.css"])
                        if case["scope"] == ["copy"]:
                            self.assertEqual(before["style.css"], after["style.css"])
                            self.assertNotIn("on this device", after["index.html"])
                        if case["id"] == "landing":
                            self.assertNotIn("three sample tasks", after["index.html"])

    def test_built_gallery_scores_and_links_match_published_files(self):
        with tempfile.TemporaryDirectory() as folder:
            site = Path(folder).resolve()
            showcase.build(site)
            metadata = json.loads((site / "gallery.json").read_text(encoding="utf-8"))
            self.assertEqual(sum(len(c["variants"]) for c in metadata["cases"]), 45)
            for case in metadata["cases"]:
                for key, measurement in case["variants"].items():
                    base = site / "gallery" / case["id"] / key
                    report = json.loads((base / "report.json").read_text(encoding="utf-8"))
                    scan = showcase.engine.meter.analyze(base / "after")
                    self.assertEqual(scan["slop_score"], measurement["after"])
                    self.assertEqual(scan["scan"]["hashes"], report["scan"]["hashes"])
                    self.assertEqual(report["comparison"]["before_score"], measurement["before"])
                    self.assertTrue((base / "badge.svg").is_file())
                    self.assertTrue((base / "enslop.config.json").is_file())
            for page in site.rglob("*.html"):
                parser = Links()
                parser.feed(page.read_text(encoding="utf-8"))
                self.assertEqual(len(parser.ids), len(set(parser.ids)), page)
                for link in parser.links:
                    url = urlsplit(link)
                    if url.scheme or url.netloc:
                        continue
                    target = (page.parent / unquote(url.path)).resolve() if url.path else page
                    self.assertTrue(target.is_relative_to(site.resolve()), link)
                    self.assertTrue(target.is_file(), f"Broken local link: {page} -> {link}")
                    if url.fragment and not url.path:
                        self.assertIn(url.fragment, parser.ids, page)


if __name__ == "__main__":
    unittest.main()
