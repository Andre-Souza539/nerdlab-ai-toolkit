import copy
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "nl-elementor-page-builder"
EXAMPLES = SKILL / "examples"
sys.path.insert(0, str(SKILL / "scripts"))
import builder


class ElementorPageBuilderTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.design = Path(self.temp.name) / "design"
        self.design.mkdir()
        for name in builder.ARTIFACTS:
            shutil.copyfile(EXAMPLES / name, self.design / name)
        self.page = json.loads((EXAMPLES / "page.json").read_text(encoding="utf-8"))
        self.tokens, self.components = builder.validate_design(self.design)

    def approve(self):
        builder.write_new(self.design / "approval.json", {
            "version": "1.0", "sha256": builder.artifact_hashes(self.design)
        })

    def test_build_from_approval_and_never_overwrite(self):
        self.assertEqual(builder.main(["approve", str(self.design), "--confirm"]), 0)
        output = Path(self.temp.name) / "page.json"
        self.assertEqual(builder.main(["build", str(self.design), str(EXAMPLES / "page.json"), str(output)]), 0)
        result = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual(result["type"], "page")
        self.assertEqual(result["version"], "0.4")
        section = result["content"][0]
        self.assertEqual(section["elType"], "container")
        self.assertEqual(section["settings"]["background_color"], "#FFFFFF")
        self.assertEqual(section["settings"]["padding"]["top"], "32")
        self.assertEqual(section["settings"]["padding_mobile"]["top"], "16")
        self.assertEqual([item["widgetType"] for item in section["elements"]], ["heading", "text-editor", "button"])
        self.assertEqual(section["elements"][1]["settings"]["editor"], "<p>Um texto demonstrativo para a página.</p>")
        self.assertEqual(section["elements"][2]["settings"]["background_color"], "#174EA6")
        self.assertEqual(section["elements"][0]["settings"]["typography_font_family"], "Arial")
        self.assertEqual(section["elements"][0]["settings"]["typography_font_size"]["size"], 16)
        ids = [section["id"]] + [item["id"] for item in section["elements"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(result, builder.compile_page(self.page, self.tokens, self.components))
        self.assertEqual(builder.main(["validate", str(self.design), str(EXAMPLES / "page.json"), str(output)]), 0)
        changed = copy.deepcopy(result)
        changed["content"][0]["elements"][1]["widgetType"] = "html"
        with self.assertRaisesRegex(builder.ValidationError, "difere"):
            builder.validate_template(changed, result)
        original = output.read_bytes()
        self.assertEqual(builder.main(["build", str(self.design), str(EXAMPLES / "page.json"), str(output)]), 1)
        self.assertEqual(output.read_bytes(), original)
        self.assertEqual(builder.main(["approve", str(self.design), "--confirm"]), 1)

    def test_each_artifact_invalidates_approval(self):
        self.approve()
        for name in builder.ARTIFACTS:
            path = self.design / name
            original = path.read_bytes()
            path.write_bytes(original + b"\n")
            with self.subTest(name=name), self.assertRaisesRegex(builder.ValidationError, "desatualizada"):
                builder.check_approval(self.design)
            path.write_bytes(original)
        builder.check_approval(self.design)

    def test_rejects_bad_tokens_and_extra_page_properties(self):
        components = copy.deepcopy(self.components)
        components["components"]["body"]["color"] = "missing"
        (self.design / "components.json").write_text(json.dumps(components), encoding="utf-8")
        with self.assertRaisesRegex(builder.ValidationError, "inexistente"):
            builder.validate_design(self.design)
        page = copy.deepcopy(self.page)
        page["sections"][0]["items"][0]["unsupported"] = True
        with self.assertRaises(builder.ValidationError):
            builder.compile_page(page, self.tokens, self.components)
        page = copy.deepcopy(self.page)
        page["sections"][0]["padding"]["mobile"] = "missing"
        with self.assertRaisesRegex(builder.ValidationError, "espaçamento"):
            builder.compile_page(page, self.tokens, self.components)

    def test_rejects_missing_components_unsafe_links_and_heading_errors(self):
        for change in ("component", "url", "heading"):
            page = copy.deepcopy(self.page)
            items = page["sections"][0]["items"]
            if change == "component":
                items[1]["component"] = "missing"
            elif change == "url":
                items[2]["url"] = "javascript:alert(1)"
            else:
                items[0]["level"] = "h2"
            with self.subTest(change=change), self.assertRaises(builder.ValidationError):
                builder.compile_page(page, self.tokens, self.components)
        for value in ("//example.com", "/\\example.com", "https://user:pass@example.com", "https://example.com/\n"):
            self.assertFalse(builder.is_safe_url(value))
        self.assertFalse(builder.is_safe_url("https://example.com:invalid/"))

    def test_escapes_text_and_uses_actual_export_as_reference(self):
        page = copy.deepcopy(self.page)
        page["sections"][0]["items"][1]["text"] = '<script>alert("x")</script> & text'
        output = builder.compile_page(page, self.tokens, self.components)
        self.assertEqual(output["content"][0]["elements"][1]["settings"]["editor"],
                         "<p>&lt;script&gt;alert(&quot;x&quot;)&lt;/script&gt; &amp; text</p>")
        exported = json.loads((EXAMPLES / "elementor-4.4.3-export.json").read_text(encoding="utf-8"))
        exported_container = exported["content"][0]["elements"][0]
        widgets = exported_container["elements"]
        self.assertEqual(exported["type"], output["type"])
        self.assertEqual(exported_container["elType"], output["content"][0]["elType"])
        self.assertEqual([w["widgetType"] for w in widgets],
                         [w["widgetType"] for w in output["content"][0]["elements"]])
        self.assertEqual(set(widgets[2]["settings"]["link"]),
                         set(output["content"][0]["elements"][2]["settings"]["link"]))

    def test_example_output_matches_compiler(self):
        expected = json.loads((EXAMPLES / "template-example.json").read_text(encoding="utf-8"))
        self.assertEqual(expected, builder.compile_page(self.page, self.tokens, self.components))
        different = copy.deepcopy(self.page)
        different["title"] = "Outra página"
        result = builder.compile_page(different, self.tokens, self.components)
        self.assertNotEqual(result["content"][0]["id"], expected["content"][0]["id"])


if __name__ == "__main__":
    unittest.main()

