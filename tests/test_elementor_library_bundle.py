import copy
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "nl-wordpress-site-starter"
SCRIPT = SKILL / "scripts" / "elementor_library_bundle.py"
sys.path.insert(0, str(ROOT / "scripts"))

import install


class ElementorLibraryBundleTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        source = ROOT / "skills" / "nl-elementor-site-design" / "assets" / "hello-starter.json"
        self.header = json.loads(source.read_text(encoding="utf-8"))
        self.header["title"] = "Projeto - Header"
        self.footer = copy.deepcopy(self.header)
        self.footer["title"] = "Projeto - Footer"
        self.header_path = self.root / "header.json"
        self.footer_path = self.root / "footer.json"
        self.output = self.root / "modelos.zip"
        self.write_inputs()

    def write_inputs(self):
        self.header_path.write_text(json.dumps(self.header), encoding="utf-8-sig")
        self.footer_path.write_text(json.dumps(self.footer), encoding="utf-8")

    def run_bundle(self):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--header", str(self.header_path),
             "--footer", str(self.footer_path), "--output", str(self.output)],
            capture_output=True, text=True,
        )

    def test_bundle_contains_both_native_jsons_and_preserves_existing_output(self):
        run = self.run_bundle()
        self.assertEqual(run.returncode, 0, run.stderr)
        with zipfile.ZipFile(self.output) as archive:
            self.assertEqual(archive.namelist(), ["header.json", "footer.json"])
            self.assertEqual(json.loads(archive.read("header.json")), self.header)
            self.assertEqual(json.loads(archive.read("footer.json")), self.footer)
            self.assertFalse(archive.read("header.json").startswith(b"\xef\xbb\xbf"))
        initial = self.output.read_bytes()
        self.assertNotEqual(self.run_bundle().returncode, 0)
        self.assertEqual(self.output.read_bytes(), initial)

    def test_invalid_component_does_not_create_archive(self):
        self.footer["content"][0]["elements"].append(copy.deepcopy(self.footer["content"][0]["elements"][0]))
        self.write_inputs()
        run = self.run_bundle()
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("IDs", run.stderr)
        self.assertFalse(self.output.exists())

    def test_rejects_non_page_or_ambiguous_names(self):
        for change in ("type", "title"):
            with self.subTest(change=change):
                footer = copy.deepcopy(self.footer)
                self.footer[change] = "header" if change == "type" else self.header["title"]
                self.write_inputs()
                self.assertNotEqual(self.run_bundle().returncode, 0)
                self.assertFalse(self.output.exists())
                self.footer = footer

    def test_installer_includes_bundle_script(self):
        install.install(ROOT / "skills", self.root, "copilot")
        copied = self.root / ".github" / "skills" / "nl-wordpress-site-starter" / "scripts" / SCRIPT.name
        self.assertEqual(copied.read_bytes(), SCRIPT.read_bytes())


if __name__ == "__main__":
    unittest.main()

