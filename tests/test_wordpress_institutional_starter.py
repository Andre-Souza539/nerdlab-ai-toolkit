import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
STARTER = ROOT / "skills" / "nl-wordpress-site-starter"
ASSETS = STARTER / "assets" / "institucional"
DESIGN = ROOT / "skills" / "nl-elementor-site-design"
sys.path.insert(0, str(DESIGN / "scripts"))
sys.path.insert(0, str(STARTER / "scripts"))
sys.path.insert(0, str(ROOT / "scripts"))

import install
from elementor_library_bundle import read_template
from synapsewp_batch import combine_payloads
from synapsewp_page import create_payload


class InstitutionalStarterTests(unittest.TestCase):
    def test_pages_convert_to_distinct_full_width_drafts(self):
        payloads = []
        for name in ("inicio", "sobre", "contato"):
            template = read_template(ASSETS / (name + ".json"))
            self.assertEqual(template["page_settings"], [])
            payloads.append(create_payload(template, name.title(), name, "full-width"))
        batch = combine_payloads(payloads)
        self.assertEqual(len(batch["pages"]), 3)
        for name, payload, page in zip(("inicio", "sobre", "contato"), payloads, batch["pages"]):
            self.assertEqual(page["post"]["post_name"], name)
            self.assertEqual(page["post"]["post_status"], "draft")
            self.assertEqual(page["post"]["page_template"], "elementor_header_footer")
            self.assertEqual(page["elementor"]["data"], payload["pages"][0]["elementor"]["data"])

    def test_components_bundle_and_all_assets_are_installed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            archive = root / "modelos.zip"
            command = [sys.executable, str(STARTER / "scripts" / "elementor_library_bundle.py"),
                       "--header", str(ASSETS / "header.json"),
                       "--footer", str(ASSETS / "footer.json"), "--output", str(archive)]
            run = subprocess.run(command, capture_output=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            with zipfile.ZipFile(archive) as bundle:
                self.assertEqual(bundle.namelist(), ["header.json", "footer.json"])
                for name in bundle.namelist():
                    self.assertEqual(json.loads(bundle.read(name)), read_template(ASSETS / name))

            install.install(ROOT / "skills", root, "copilot")
            copied = root / ".github" / "skills" / "nl-wordpress-site-starter" / "assets" / "institucional"
            for name in ("inicio.json", "sobre.json", "contato.json", "header.json", "footer.json", "README.md"):
                self.assertEqual((copied / name).read_bytes(), (ASSETS / name).read_bytes())


if __name__ == "__main__":
    unittest.main()

