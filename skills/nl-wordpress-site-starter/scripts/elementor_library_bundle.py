import argparse
import io
import json
import sys
import zipfile
from pathlib import Path


def reject_constant(value):
    raise ValueError(f"Valor JSON inválido: {value}.")


def read_template(path):
    template = json.loads(path.read_text(encoding="utf-8-sig"), parse_constant=reject_constant)
    if not isinstance(template, dict) or template.get("type") != "page":
        raise ValueError(f"{path}: esperado template Elementor do tipo page.")
    for field in ("title", "version"):
        if not isinstance(template.get(field), str) or not template[field].strip():
            raise ValueError(f"{path}: {field} deve ser texto não vazio.")
    if not isinstance(template.get("page_settings"), (dict, list)):
        raise ValueError(f"{path}: page_settings deve ser objeto ou lista.")
    content = template.get("content")
    if not isinstance(content, list) or not content:
        raise ValueError(f"{path}: content deve ser uma lista não vazia.")

    seen = set()

    def check(elements):
        for element in elements:
            if not isinstance(element, dict):
                raise ValueError(f"{path}: elemento inválido.")
            element_id = element.get("id")
            if not isinstance(element_id, str) or not element_id.strip() or element_id in seen:
                raise ValueError(f"{path}: IDs de elementos devem ser textos únicos e não vazios.")
            seen.add(element_id)
            if not isinstance(element.get("elType"), str) or not element["elType"].strip():
                raise ValueError(f"{path}: elType ausente.")
            if not isinstance(element.get("settings"), (dict, list)):
                raise ValueError(f"{path}: settings deve ser objeto ou lista.")
            children = element.get("elements")
            if not isinstance(children, list):
                raise ValueError(f"{path}: elements deve ser lista.")
            if element["elType"] == "widget" and (
                not isinstance(element.get("widgetType"), str) or not element["widgetType"].strip()
            ):
                raise ValueError(f"{path}: widgetType deve ser texto não vazio.")
            check(children)

    check(content)
    return template


def main():
    parser = argparse.ArgumentParser(description="Empacota dois templates Elementor para a biblioteca.")
    parser.add_argument("--header", required=True, type=Path)
    parser.add_argument("--footer", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    try:
        if args.header.resolve() == args.footer.resolve():
            raise ValueError("Header e footer devem ser arquivos diferentes.")
        if args.output.suffix != ".zip":
            raise ValueError("A saída deve ter extensão .zip.")
        templates = [read_template(args.header), read_template(args.footer)]
        if templates[0]["title"] == templates[1]["title"]:
            raise ValueError("Header e footer devem ter títulos distintos.")
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for name, template in zip(("header.json", "footer.json"), templates):
                archive.writestr(name, json.dumps(template, ensure_ascii=False, indent=2) + "\n")
        with args.output.open("xb") as output:
            output.write(buffer.getvalue())
    except (OSError, UnicodeError, ValueError, RecursionError) as error:
        print(f"Não foi possível gerar o ZIP: {error}", file=sys.stderr)
        return 1

    print(f"ZIP da biblioteca criado: {args.output}")
    print("A importação e a edição no destino ainda precisam ser verificadas.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
