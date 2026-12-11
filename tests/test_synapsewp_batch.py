import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "nl-elementor-site-design"
sys.path.insert(0, str(SKILL / "scripts"))
sys.path.insert(0, str(ROOT / "scripts"))

import install
from synapsewp_batch import combine_payloads
from synapsewp_page import create_payload


class SynapseWPBatchTests(unittest.TestCase):
    def setUp(self):
        template = json.loads((SKILL / "assets" / "hello-starter.json").read_text(encoding="utf-8"))
        self.first = create_payload(template, "Início", "inicio")
        self.second = create_payload(template, "Cursos", "cursos")

    def test_combines_pages_and_preserves_elementor_data(self):
        result = combine_payloads([self.first, self.second])
        self.assertEqual(result["pages"], self.first["pages"] + self.second["pages"])
        self.assertEqual(result["source"], {})

    def test_combines_and_preserves_explicit_layouts(self):
        self.first["pages"][0]["post"]["page_template"] = "elementor_canvas"
        self.second["pages"][0]["post"]["page_template"] = "elementor_header_footer"
        result = combine_payloads([self.first, self.second])
        self.assertEqual(
            [page["post"]["page_template"] for page in result["pages"]],
            ["elementor_canvas", "elementor_header_footer"],
        )

    def test_rejects_duplicate_slugs_and_different_origins(self):
        duplicate = copy.deepcopy(self.second)
        duplicate["pages"][0]["post"]["post_name"] = "inicio"
        with self.assertRaisesRegex(ValueError, "Slug duplicado"):
            combine_payloads([self.first, duplicate])
        different = copy.deepcopy(self.second)
        different["source"] = {"site_url": "https://example.com"}
        with self.assertRaisesRegex(ValueError, "origens diferentes"):
            combine_payloads([self.first, different])

    def test_rejects_non_draft_and_file_level_extensions(self):
        published = copy.deepcopy(self.first)
        published["pages"][0]["post"]["post_status"] = "publish"
        with self.assertRaisesRegex(ValueError, "rascunho"):
            combine_payloads([published])
        extended = copy.deepcopy(self.first)
        extended["extensions"] = {"extra": "data"}
        with self.assertRaisesRegex(ValueError, "Extensões"):
            combine_payloads([extended])

    def test_cli_writes_once_and_is_packaged(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            first = root / "first.json"
            second = root / "second.json"
            result = root / "batch.json"
            first.write_text(json.dumps(self.first), encoding="utf-8")
            second.write_text(json.dumps(self.second), encoding="utf-8")
            script = SKILL / "scripts" / "synapsewp_batch.py"
            command = [sys.executable, str(script), "--output", str(result), str(first), str(second)]
            run = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            expected = json.loads(result.read_text(encoding="utf-8"))
            self.assertEqual(len(expected["pages"]), 2)
            run = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(run.returncode, 0)
            self.assertEqual(json.loads(result.read_text(encoding="utf-8")), expected)

            install.install(ROOT / "skills", root, "copilot")
            copied = root / ".github" / "skills" / "nl-elementor-site-design" / "scripts" / script.name
            self.assertEqual(copied.read_bytes(), script.read_bytes())


if __name__ == "__main__":
    unittest.main()

