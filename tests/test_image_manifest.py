import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "nl-elementor-site-design"
sys.path.insert(0, str(SKILL / "scripts"))

from image_manifest import image_slots
from synapsewp_page import create_payload


class ImageManifestTests(unittest.TestCase):
    def test_finds_nested_widget_in_synapsewp_and_keeps_source_location(self):
        element = {
            "id": "image1", "elType": "widget", "widgetType": "image",
            "settings": {"image": {"url": "https://example.com/image.png"}}, "elements": [],
        }
        template = {"type": "page", "content": [
            {"id": "container", "elType": "container", "settings": {}, "elements": [element]}
        ]}
        manifest = image_slots(create_payload(template, "Cursos", "cursos"))
        self.assertEqual(len(manifest["imagens"]), 1)
        item = manifest["imagens"][0]
        self.assertEqual(item["pagina_slug"], "cursos")
        self.assertEqual(item["elemento_id_origem"], "image1")
        self.assertEqual(item["caminho_origem"], [0, 0])
        self.assertEqual(item["url_atual"], "https://example.com/image.png")
        self.assertEqual(item["status"], "revisar")

    def test_empty_placeholder_and_no_overwrite(self):
        template = {"type": "page", "content": [
            {"id": "image1", "elType": "widget", "widgetType": "image",
             "settings": [], "elements": []}
        ]}
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "template.json"
            output = Path(temp) / "inventario.json"
            source.write_text(json.dumps(template), encoding="utf-8")
            command = [sys.executable, str(SKILL / "scripts" / "image_manifest.py"), str(source), str(output)]
            result = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            manifest = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(manifest["imagens"][0]["url_atual"], "")
            repeated = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(repeated.returncode, 0)
            self.assertEqual(json.loads(output.read_text(encoding="utf-8")), manifest)

    def test_invalid_page_reports_error_without_output(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "invalid.json"
            output = Path(temp) / "inventario.json"
            source.write_text('{"format":"content-transfer-for-elementor","pages":[]}', encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SKILL / "scripts" / "image_manifest.py"), str(source), str(output)],
                capture_output=True, text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("páginas", result.stderr)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()

