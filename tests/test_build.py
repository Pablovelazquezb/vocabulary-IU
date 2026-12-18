"""Exercise the shipped CLIs and the offline document as a user would."""

import base64
import json
import re
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from unittest.mock import patch

from scripts import build_board
from scripts.validate_board import ROOT

SAMPLE = ROOT / "examples/sample-board.json"
IMAGE = SAMPLE.with_name("sample-ui.png")


class Document(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.scripts = {}
        self.resources = []
        self.script_id = None
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag == "script":
            self.script_id = dict(attrs).get("id", "main")
            self.scripts[self.script_id] = ""
        for key, value in attrs:
            if key in ("src", "srcset", "href", "poster", "action") and not value.startswith("#"):
                self.resources.append(value)

    def handle_endtag(self, tag):
        if tag == "script":
            self.script_id = None

    def handle_data(self, data):
        if self.script_id:
            self.scripts[self.script_id] += data


class BuildTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.cwd = Path(folder.name)
        self.manifest = self.cwd / "review board.json"
        self.board = json.loads(SAMPLE.read_text(encoding="utf-8"))
        self.board["image"]["path"] = str(IMAGE)

    def save(self):
        self.manifest.write_text(json.dumps(self.board), encoding="utf-8")

    def cli(self, tool, *args, status=0):
        result = subprocess.run(
            [sys.executable, ROOT / "scripts" / f"{tool}_board.py", *args, "--json"],
            cwd=self.cwd, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, status, result.stderr + result.stdout)
        report = json.loads(result.stdout)
        self.assertEqual(report["ok"], status == 0)
        return report

    def test_sample_is_reproducible_and_self_contained(self):
        summary = self.cli("validate", SAMPLE)
        self.assertEqual(summary["warnings"], [])
        self.assertEqual(summary["elements"], len(self.board["elements"]))
        out = self.cwd / "nested directory" / "demo.html"
        self.assertEqual(self.cli("build", "--board", SAMPLE, "--out", out)["output"], str(out))
        html = out.read_text(encoding="utf-8")
        self.assertEqual(html, SAMPLE.with_suffix(".html").read_text(encoding="utf-8"),
                         "Rebuild examples/sample-board.html before publishing")
        doc = Document(html)
        self.assertEqual(doc.resources, [])
        self.assertNotRegex(html, r"(?i)https?:|@import\b|\burl\s*\(|__UVB_\w+__")
        self.assertEqual(set(doc.scripts), {"board-data", "image-data", "main"})
        self.board["image"].pop("path")
        self.assertEqual(json.loads(doc.scripts["board-data"]), self.board)
        prefix, payload = doc.scripts["image-data"].split(",", 1)
        self.assertEqual(prefix, "data:image/png;base64")
        self.assertEqual(base64.b64decode(payload, validate=True), IMAGE.read_bytes())

    def test_text_is_inert_and_template_tokens_survive_in_content(self):
        self.board["title"] = '</sCRipt><script src="attack"></script><!-- & Café\u2028Review'
        self.board["elements"][0]["notes"] = ["__UVB_IMAGE_DATA__ and __UVB_BOARD_JSON__"]
        self.save()
        self.cli("build", "--board", self.manifest)
        html = self.manifest.with_suffix(".html").read_text(encoding="utf-8")
        doc = Document(html)
        self.assertEqual(doc.resources, [])
        self.assertEqual(html.count("<script"), 3)
        self.assertNotIn("<", doc.scripts["board-data"])
        self.assertNotIn(str(IMAGE), html)
        self.board["image"].pop("path")
        self.assertEqual(json.loads(doc.scripts["board-data"]), self.board)

    def test_image_override_and_missing_path(self):
        self.board["image"].pop("path")
        self.save()
        self.assertTrue(self.cli("validate", self.manifest)["warnings"])
        self.cli("build", "--board", self.manifest, status=1)
        (self.cwd / "source.png").write_bytes(IMAGE.read_bytes())
        result = self.cli("build", "--board", self.manifest.name, "--image", "source.png")
        self.assertEqual(result["output"], self.manifest.with_suffix(".html").name)

    def test_reject_invalid_inputs_and_keep_previous_output(self):
        out = self.manifest.with_suffix(".html")
        out.write_text("last good build", encoding="utf-8")
        self.board["image"]["width"] += 1
        self.save()
        report = self.cli("build", "--board", self.manifest, status=1)
        self.assertIn("dimensions mismatch", report["errors"][0])
        self.board["elements"][0]["parentId"] = "missing"
        self.save()
        report = self.cli("build", "--board", self.manifest, status=1)
        self.assertIn("unknown parent", " ".join(report["errors"]))
        self.assertEqual(out.read_text(encoding="utf-8"), "last good build")

    def test_refuse_overwrite_and_cleanup_interrupted_write(self):
        self.save()
        before = self.manifest.read_bytes()
        self.cli("build", "--board", self.manifest, "--out", self.manifest, status=1)
        self.assertEqual(self.manifest.read_bytes(), before)
        with patch.object(Path, "replace", side_effect=OSError("locked")), self.assertRaises(OSError):
            build_board.write_html(self.cwd / "result.html", "draft", ())
        self.assertEqual(list(self.cwd.iterdir()), [self.manifest])

    def test_malformed_json_is_a_diagnostic(self):
        for raw in ('{"title":', '{"x":1,"x":2}', '{"x":NaN}', '{"x":Infinity}'):
            with self.subTest(raw=raw):
                self.manifest.write_text(raw, encoding="utf-8")
                self.assertTrue(self.cli("validate", self.manifest, status=1)["errors"])

    def test_template_marker_drift_fails_closed(self):
        template = self.cwd / "template.html"
        with patch.object(build_board, "TEMPLATE", template):
            for count in (0, 2):
                template.write_text("__UVB_BOARD_JSON__" * count + "__UVB_IMAGE_DATA__", encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "marker"):
                    build_board.render_html(self.board, b"", "image/png")


class ReferenceTests(unittest.TestCase):
    def test_sample_uses_canonical_terms_and_categories(self):
        text = (ROOT / "references/ui-vocabulary-taxonomy.md").read_text(encoding="utf-8")
        terms = {}
        for line in text.splitlines():
            if not re.match(r"^\| [A-Za-z]", line) or line.startswith("| Canonical Term"):
                continue
            name, category, definition, aliases, distinction = map(str.strip, line.strip("|").split("|"))
            self.assertNotIn(name, terms)
            self.assertTrue(all([name, category, definition, aliases, distinction]))
            terms[name] = category
        self.assertGreaterEqual(len(terms), 160)
        sample = json.loads(SAMPLE.read_text(encoding="utf-8"))
        groups = {c["id"]: c["name"] for c in sample["categories"]}
        for region in sample["elements"]:
            self.assertEqual(terms[region["name"]], groups[region["category"]])
