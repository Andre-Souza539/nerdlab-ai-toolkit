import argparse
import json
import sys
from pathlib import Path

from synapsewp_page import create_payload


def create_theme_builder_batch(header, footer):
    pages = []
    for template, kind, title in (
        (header, "header", "Header importado"),
        (footer, "footer", "Footer importado"),
    ):
        page = create_payload(template, title, f"{kind}-importado")["pages"][0]
        page["post"]["post_type"] = "ea_theme_builder"
        page["meta"] = {
            "_ea_template_type": [kind],
            "_ea_template_conditions": [[]],
            "_ea_template_priority": [10],
            "_ea_template_status": ["draft"],
            "_ea_template_platform": ["elementor"],
            "_ea_template_active": ["no"],
        }
        page["elementor"]["template_type"] = "ea-theme-builder"
        if isinstance(page["elementor"]["page_settings"], dict):
            page["elementor"]["page_settings"].pop("template", None)
        pages.append(page)

    return {
        "format": "content-transfer-for-elementor",
        "format_version": 1,
        "source": {},
        "pages": pages,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Prepara um lote experimental de header e footer Essential Addons em rascunho."
    )
    parser.add_argument("--header", required=True, type=Path, help="Template Elementor de página com o header")
    parser.add_argument("--footer", required=True, type=Path, help="Template Elementor de página com o footer")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    try:
        header = json.loads(args.header.read_text(encoding="utf-8-sig"))
        footer = json.loads(args.footer.read_text(encoding="utf-8-sig"))
        payload = create_theme_builder_batch(header, footer)
        with args.output.open("x", encoding="utf-8") as output:
            json.dump(payload, output, ensure_ascii=False, indent=2)
            output.write("\n")
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Não foi possível gerar os modelos: {error}", file=sys.stderr)
        return 1
    print(f"Lote experimental criado: {args.output}")
    print("Confirme compatibilidade e tipo no destino; os modelos estão em rascunho, inativos e sem condições.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
