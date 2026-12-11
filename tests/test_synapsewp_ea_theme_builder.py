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
from synapsewp_ea_theme_builder import create_theme_builder_batch


class EssentialAddonsBatchTests(unittest.TestCase):
    def setUp(self):
        self.template = json.loads((SKILL / "assets" / "hello-starter.json").read_text(encoding="utf-8"))
        self.template["page_settings"] = {
            "template": "elementor_header_footer",
            "post_status": "publish",
            "post_title": "Original",
        }

    def test_creates_two_separate_inactive_drafts_with_original_content(self):
        original = copy.deepcopy(self.template)
        result = create_theme_builder_batch(self.template, self.template)
        self.assertEqual(result["format"], "content-transfer-for-elementor")
        self.assertEqual(result["format_version"], 1)
        self.assertEqual(len(result["pages"]), 2)
        for page, kind in zip(result["pages"], ("header", "footer")):
            self.assertEqual(page["post"]["post_type"], "ea_theme_builder")
            self.assertEqual(page["post"]["post_status"], "draft")
            self.assertEqual(page["meta"]["_ea_template_type"], [kind])
            self.assertEqual(page["meta"]["_ea_template_status"], ["draft"])
            self.assertEqual(page["meta"]["_ea_template_active"], ["no"])
            self.assertEqual(page["meta"]["_ea_template_conditions"], [[]])
            self.assertEqual(page["elementor"]["template_type"], "ea-theme-builder")
            self.assertEqual(page["elementor"]["edit_mode"], "builder")
            self.assertEqual(page["elementor"]["data"], original["content"])
            self.assertEqual(page["elementor"]["page_settings"], {})
        self.assertEqual(self.template, original)

    def test_invalid_component_rejects_batch(self):
        with self.assertRaises(ValueError):
            create_theme_builder_batch(self.template, {"type": "page", "content": []})

    def test_cli_writes_once_and_is_packaged(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "component.json"
            output = root / "batch.json"
            source.write_text(json.dumps(self.template), encoding="utf-8")
            script = SKILL / "scripts" / "synapsewp_ea_theme_builder.py"
            command = [sys.executable, str(script), "--header", str(source),
                       "--footer", str(source), "--output", str(output)]
            run = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            initial = output.read_bytes()
            self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)
            self.assertEqual(output.read_bytes(), initial)

            install.install(ROOT / "skills", root, "copilot")
            copied = root / ".github" / "skills" / "nl-elementor-site-design" / "scripts" / script.name
            self.assertEqual(copied.read_bytes(), script.read_bytes())


if __name__ == "__main__":
    unittest.main()

