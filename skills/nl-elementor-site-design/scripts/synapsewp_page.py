import argparse
import json
import sys
from pathlib import Path


def create_payload(template, title, slug, layout="default"):
    if not isinstance(template, dict) or template.get("type") != "page":
        raise ValueError("O arquivo deve ser um template Elementor de página.")
    content = template.get("content")
    if not isinstance(content, list) or not content:
        raise ValueError("O template deve conter uma lista 'content' não vazia.")
    settings = template.get("page_settings", {})
    if not isinstance(settings, (dict, list)):
        raise ValueError("'page_settings' deve ser objeto ou lista.")
    if not title.strip() or not slug.strip():
        raise ValueError("Título e slug são obrigatórios.")
    layouts = {
        "default": "",
        "canvas": "elementor_canvas",
        "full-width": "elementor_header_footer",
    }
    if layout not in layouts:
        raise ValueError("Layout deve ser default, canvas ou full-width.")
    if isinstance(settings, dict):
        settings = {key: value for key, value in settings.items()
                    if key not in {"post_title", "post_status"}}
        if layout != "default":
            settings.pop("template", None)

    return {
        "format": "content-transfer-for-elementor",
        "format_version": 1,
        "source": {},
        "pages": [{
            "id": 0,
            "post": {
                "post_title": title,
                "post_name": slug,
                "post_content": "",
                "post_excerpt": "",
                "post_status": "draft",
                "post_type": "page",
                "menu_order": 0,
                "comment_status": "closed",
                "page_template": layouts[layout],
            },
            "meta": {},
            "elementor": {
                "data": content,
                "page_settings": settings,
                "edit_mode": "builder",
                "template_type": "wp-page",
                "version": "",
            },
            "featured_image": None,
            "terms": {},
            "media": [],
        }],
    }


def main():
    parser = argparse.ArgumentParser(description="Cria um JSON de página para SynapseWP.")
    parser.add_argument("template", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--title", required=True)
    parser.add_argument("--slug", required=True)
    parser.add_argument("--layout", choices=("default", "canvas", "full-width"), default="default")
    args = parser.parse_args()

    try:
        template = json.loads(args.template.read_text(encoding="utf-8"))
        payload = create_payload(template, args.title, args.slug, args.layout)
        with args.output.open("x", encoding="utf-8") as output:
            json.dump(payload, output, ensure_ascii=False, indent=2)
            output.write("\n")
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Não foi possível gerar a página: {error}", file=sys.stderr)
        return 1

    print(f"Página SynapseWP criada: {args.output}")
    print("Imagens não são empacotadas; verifique mídia e URLs após importar.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
