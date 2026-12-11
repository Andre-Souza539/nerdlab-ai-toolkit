import argparse
import json
import sys
from pathlib import Path


def combine_payloads(payloads):
    if not payloads:
        raise ValueError("Informe pelo menos um arquivo.")

    source = None
    pages = []
    slugs = set()
    for payload in payloads:
        if not isinstance(payload, dict) or payload.get("format") != "content-transfer-for-elementor":
            raise ValueError("O arquivo não é do formato SynapseWP esperado.")
        if type(payload.get("format_version")) is not int or payload["format_version"] != 1:
            raise ValueError("Apenas o formato SynapseWP versão 1 é suportado.")
        current_source = payload.get("source", {})
        if not isinstance(current_source, dict):
            raise ValueError("A origem deve ser um objeto.")
        if source is None:
            source = current_source
        elif current_source != source:
            raise ValueError("Os arquivos possuem origens diferentes; não podem ser combinados.")
        if payload.get("extensions"):
            raise ValueError("Extensões no nível do arquivo não são suportadas no lote.")

        entries = payload.get("pages")
        if not isinstance(entries, list) or not entries:
            raise ValueError("Cada arquivo deve conter pelo menos uma página.")
        for page in entries:
            if not isinstance(page, dict) or not isinstance(page.get("post"), dict):
                raise ValueError("Entrada de página inválida.")
            post = page["post"]
            if post.get("post_type") != "page" or post.get("post_status") != "draft":
                raise ValueError("O lote aceita somente páginas em rascunho.")
            slug = post.get("post_name")
            if not isinstance(slug, str) or not slug.strip():
                raise ValueError("Cada página deve ter um slug não vazio.")
            if slug in slugs:
                raise ValueError(f"Slug duplicado no lote: {slug}")
            slugs.add(slug)
            elementor = page.get("elementor")
            if not isinstance(elementor, dict) or elementor.get("edit_mode") != "builder":
                raise ValueError("Cada página deve estar configurada para edição no Elementor.")
            if not isinstance(elementor.get("data"), list) or not elementor["data"]:
                raise ValueError("Cada página deve conter elementos do Elementor.")
            pages.append(page)

    return {
        "format": "content-transfer-for-elementor",
        "format_version": 1,
        "source": source,
        "pages": pages,
    }


def main():
    parser = argparse.ArgumentParser(description="Combina páginas SynapseWP em um lote de rascunhos.")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("inputs", nargs="+", type=Path)
    args = parser.parse_args()

    try:
        payloads = [json.loads(path.read_text(encoding="utf-8-sig")) for path in args.inputs]
        batch = combine_payloads(payloads)
        with args.output.open("x", encoding="utf-8") as output:
            json.dump(batch, output, ensure_ascii=False, indent=2)
            output.write("\n")
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Não foi possível gerar o lote: {error}", file=sys.stderr)
        return 1

    print(f"Lote gerado com {len(batch['pages'])} página(s): {args.output}")
    print("Revise conteúdo e mídia; somente uma importação real confirma a compatibilidade.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
