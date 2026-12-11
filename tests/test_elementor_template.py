import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import install


class ElementorTemplateTests(unittest.TestCase):
    def test_template_has_import_structure_and_unique_element_ids(self):
        template = ROOT / "skills" / "nl-elementor-site-design" / "assets" / "hello-starter.json"
        data = json.loads(template.read_text(encoding="utf-8"))
        self.assertEqual(data["type"], "page")
        self.assertIsInstance(data["title"], str)
        self.assertIsInstance(data["version"], str)
        self.assertIsInstance(data["page_settings"], (list, dict))
        self.assertTrue(data["content"])

        seen = set()
        widget_types = set()
        anchors = set()
        links = set()

        def check(element):
            self.assertNotIn(element["id"], seen)
            seen.add(element["id"])
            self.assertIsInstance(element["isInner"], bool)
            self.assertIsInstance(element["settings"], (dict, list))
            self.assertIsInstance(element["elements"], list)
            settings = element["settings"]
            if isinstance(settings, dict):
                if "_element_id" in settings:
                    anchors.add(settings["_element_id"])
                if element.get("widgetType") == "button":
                    links.add(settings["link"]["url"])
            if element["elType"] == "widget":
                widget_types.add(element["widgetType"])
            else:
                self.assertEqual(element["elType"], "container")
            for child in element["elements"]:
                check(child)

        for element in data["content"]:
            check(element)
        self.assertTrue({"heading", "text-editor", "image"}.issubset(widget_types))
        self.assertIn("#cursos", links)
        self.assertIn("cursos", anchors)

    def test_installer_copies_template_with_skill(self):
        source = ROOT / "skills" / "nl-elementor-site-design" / "assets" / "hello-starter.json"
        with tempfile.TemporaryDirectory() as temp:
            workspace = Path(temp)
            install.install(ROOT / "skills", workspace, "copilot")
            copied = workspace / ".github" / "skills" / "nl-elementor-site-design" / "assets" / source.name
            self.assertEqual(copied.read_bytes(), source.read_bytes())

    def test_installer_includes_conversion_reference_and_import_skill(self):
        with tempfile.TemporaryDirectory() as temp:
            workspace = Path(temp)
            install.install(ROOT / "skills", workspace, "copilot")
            skills = workspace / ".github" / "skills"
            for relative in (
                Path("nl-elementor-site-design") / "references" / "stitch-conversion.md",
                Path("nl-wordpress-elementor-import") / "SKILL.md",
            ):
                self.assertEqual((skills / relative).read_bytes(),
                                 (ROOT / "skills" / relative).read_bytes())


if __name__ == "__main__":
    unittest.main()

