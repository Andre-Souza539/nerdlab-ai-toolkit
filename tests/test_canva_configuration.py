import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import install


class CanvaConfigurationTests(unittest.TestCase):
    def test_sample_server_configuration_is_packaged_with_skill(self):
        source = ROOT / "skills" / "nl-canva-site-creatives" / "assets" / "copilot-mcp.json"
        config = json.loads(source.read_text(encoding="utf-8"))
        server = config["mcpServers"]["canva"]
        self.assertEqual(server["type"], "http")
        self.assertEqual(server["url"], "https://api.canva.com/connect/v1/mcp")
        self.assertNotIn("headers", server)
        with tempfile.TemporaryDirectory() as temp:
            workspace = Path(temp)
            install.install(ROOT / "skills", workspace, "copilot")
            copied = workspace / ".github" / "skills" / "nl-canva-site-creatives" / "assets" / source.name
            self.assertEqual(copied.read_bytes(), source.read_bytes())


if __name__ == "__main__":
    unittest.main()

