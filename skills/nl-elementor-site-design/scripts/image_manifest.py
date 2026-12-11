import argparse
import json
import sys
from pathlib import Path


def image_slots(data):
    if not isinstance(data, dict):
        raise ValueError("O arquivo deve conter um objeto JSON.")
    if data.get("format") == "content-transfer-for-elementor":
        pages = data.get("pages")
        if not isinstance(pages, list) or not pages:
            raise ValueError("O arquivo SynapseWP deve conter páginas.")
        sources = []
        for page in pages:
            if not isinstance(page, dict) or not isinstance(page.get("post"), dict):
                raise ValueError("Entrada de página SynapseWP inválida.")
            elementor = page.get("elementor")
            if not isinstance(elementor, dict) or not isinstance(elementor.get("data"), list):
                raise ValueError("Página sem dados Elementor.")
            sources.append((page["post"].get("post_name", ""), elementor["data"]))
    elif data.get("type") == "page" and isinstance(data.get("content"), list):
        sources = [("", data["content"])]
    else:
        raise ValueError("Use um JSON de página Elementor ou SynapseWP.")

    slots = []

    def walk(elements, slug, path):
        for index, element in enumerate(elements):
            if not isinstance(element, dict):
                raise ValueError("Elemento Elementor inválido.")
            location = path + [index]
            if element.get("elType") == "widget" and element.get("widgetType") == "image":
                settings = element.get("settings", {})
                if isinstance(settings, list) and not settings:
                    settings = {}
                if not isinstance(settings, dict):
                    raise ValueError("Configurações de imagem inválidas.")
                image = settings.get("image", {})
                if not isinstance(image, dict):
                    raise ValueError("Referência de imagem inválida.")
                slots.append({
                    "pagina_slug": slug,
                    "elemento_id_origem": element.get("id", ""),
                    "caminho_origem": location,
                    "url_atual": image.get("url", ""),
                    "status": "revisar",
                    "briefing": "",
                    "dimensoes": "",
                    "formato": "",
                    "texto_alternativo": "",
                })
            children = element.get("elements", [])
            if not isinstance(children, list):
                raise ValueError("Lista de elementos inválida.")
            walk(children, slug, location)

    for slug, content in sources:
        walk(content, slug, [])
    return {
        "versao": 1,
        "observacoes": [
            "Somente widgets de imagem são identificados; revise fundos, HTML e outros widgets manualmente.",
            "IDs são do arquivo de origem e podem mudar na importação; confirme o local na página de destino.",
            "URLs, texto alternativo e licenças devem ser revisados antes do uso.",
        ],
        "imagens": slots,
    }


def main():
    parser = argparse.ArgumentParser(description="Inventaria widgets de imagem para briefing Canva.")
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8-sig"))
        manifest = image_slots(data)
        with args.output.open("x", encoding="utf-8") as output:
            json.dump(manifest, output, ensure_ascii=False, indent=2)
            output.write("\n")
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Não foi possível gerar o inventário: {error}", file=sys.stderr)
        return 1
    print(f"Inventário criado: {args.output} ({len(manifest['imagens'])} widgets de imagem).")
    print("Revise também fundos, imagens em HTML e outros widgets.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
