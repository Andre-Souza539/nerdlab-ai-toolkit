import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import install

SKILL = ROOT / "skills" / "nl-elementor-site-design"
SCRIPT = SKILL / "scripts" / "synapsewp_page.py"
TEMPLATE = SKILL / "assets" / "hello-starter.json"


class SynapseWPPageTests(unittest.TestCase):
    def test_creates_draft_page_without_losing_elementor_content(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "page.json"
            command = [sys.executable, str(SCRIPT), str(TEMPLATE), str(output),
                       "--title", "Meu site", "--slug", "meu-site"]
            result = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(output.read_text(encoding="utf-8"))
            template = json.loads(TEMPLATE.read_text(encoding="utf-8"))
            self.assertEqual(payload["format"], "content-transfer-for-elementor")
            self.assertEqual(payload["format_version"], 1)
            page = payload["pages"][0]
            self.assertEqual(page["post"]["post_status"], "draft")
            self.assertEqual(page["post"]["post_type"], "page")
            self.assertEqual(page["post"]["post_name"], "meu-site")
            self.assertEqual(page["post"]["page_template"], "")
            self.assertEqual(page["elementor"]["data"], template["content"])
            self.assertEqual(page["elementor"]["edit_mode"], "builder")
            self.assertEqual(page["media"], [])

            repeated = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(repeated.returncode, 0)
            self.assertEqual(json.loads(output.read_text(encoding="utf-8")), payload)

    def test_invalid_template_does_not_create_output(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "invalid.json"
            source.write_text('{"type":"page","content":[]}', encoding="utf-8")
            output = Path(temp) / "page.json"
            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(source), str(output),
                 "--title", "Página", "--slug", "pagina"],
                capture_output=True, text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(output.exists())

    def test_explicit_layout_is_stored_in_page_template(self):
        with tempfile.TemporaryDirectory() as temp:
            for layout, expected in (("canvas", "elementor_canvas"),
                                     ("full-width", "elementor_header_footer")):
                output = Path(temp) / (layout + ".json")
                result = subprocess.run(
                    [sys.executable, str(SCRIPT), str(TEMPLATE), str(output),
                     "--title", "Página", "--slug", "pagina", "--layout", layout],
                    capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                payload = json.loads(output.read_text(encoding="utf-8"))
                self.assertEqual(payload["pages"][0]["post"]["page_template"], expected)

    def test_explicit_layout_overrides_conflicting_page_setting(self):
        sys.path.insert(0, str(SKILL / "scripts"))
        from synapsewp_page import create_payload

        template = json.loads(TEMPLATE.read_text(encoding="utf-8"))
        template["page_settings"] = {"template": "elementor_header_footer", "hide_title": "yes"}
        page = create_payload(template, "Página", "pagina", "canvas")["pages"][0]
        self.assertEqual(page["post"]["page_template"], "elementor_canvas")
        self.assertEqual(page["elementor"]["page_settings"], {"hide_title": "yes"})
        self.assertEqual(template["page_settings"]["template"], "elementor_header_footer")

    def test_page_settings_cannot_override_draft_or_requested_title(self):
        sys.path.insert(0, str(SKILL / "scripts"))
        from synapsewp_page import create_payload

        template = json.loads(TEMPLATE.read_text(encoding="utf-8"))
        template["page_settings"] = {
            "post_status": "publish", "post_title": "Antigo", "hide_title": "yes"
        }
        page = create_payload(template, "Título escolhido", "pagina")["pages"][0]
        self.assertEqual(page["post"]["post_status"], "draft")
        self.assertEqual(page["post"]["post_title"], "Título escolhido")
        self.assertEqual(page["elementor"]["page_settings"], {"hide_title": "yes"})
        self.assertEqual(template["page_settings"]["post_status"], "publish")

    def test_installer_includes_converter(self):
        with tempfile.TemporaryDirectory() as temp:
            install.install(ROOT / "skills", Path(temp), "copilot")
            copied = Path(temp) / ".github" / "skills" / "nl-elementor-site-design" / "scripts" / SCRIPT.name
            self.assertEqual(copied.read_bytes(), SCRIPT.read_bytes())
            inventory = copied.parent / "image_manifest.py"
            self.assertEqual(inventory.read_bytes(), (SKILL / "scripts" / inventory.name).read_bytes())


if __name__ == "__main__":
    unittest.main()

