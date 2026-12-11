"""Validate an approved design system and compile a local Elementor template."""

import argparse
import hashlib
import html
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit

try:
    from jsonschema import Draft202012Validator
except ImportError:
    sys.exit("Dependência ausente: instale jsonschema usando requirements.txt da skill.")


SKILL = Path(__file__).resolve().parent.parent
ARTIFACTS = (
    "design-system.md", "tokens.json", "components.json",
    "layout-rules.md", "responsive-rules.md", "preview.html",
)


class ValidationError(ValueError):
    pass


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValidationError(f"{path}: {exc}") from exc


def validate_schema(data, name):
    schema = read_json(SKILL / "schemas" / f"{name}-v1.schema.json")
    errors = sorted(Draft202012Validator(schema).iter_errors(data), key=lambda e: str(list(e.absolute_path)))
    if errors:
        error = errors[0]
        location = "/".join(str(part) for part in error.absolute_path) or "(raiz)"
        raise ValidationError(f"{name} {location}: {error.message}")


def artifact_hashes(directory):
    result = {}
    for name in ARTIFACTS:
        path = directory / name
        try:
            data = path.read_bytes()
        except OSError as exc:
            raise ValidationError(f"{path}: {exc}") from exc
        if not data.strip():
            raise ValidationError(f"{path}: arquivo vazio")
        result[name] = hashlib.sha256(data).hexdigest()
    return result


def validate_design(directory):
    tokens = read_json(directory / "tokens.json")
    components = read_json(directory / "components.json")
    validate_schema(tokens, "tokens")
    validate_schema(components, "components")
    if tokens["breakpoints"]["mobile_max_px"] >= tokens["breakpoints"]["tablet_max_px"]:
        raise ValidationError("O breakpoint mobile deve ser menor que o de tablet")
    colors = tokens["colors"]
    for name, component in components["components"].items():
        if "background" in component and component["type"] != "button":
            raise ValidationError(f"Componente {name}: background só é suportado em button")
        for field in ("color", "background"):
            if field in component and component[field] not in colors:
                raise ValidationError(f"Componente {name}: token {component[field]!r} inexistente")
        if component["typography"] not in tokens["typography"]:
            raise ValidationError(f"Componente {name}: token de tipografia {component['typography']!r} inexistente")
    return tokens, components


def check_approval(directory):
    record = read_json(directory / "approval.json")
    if not isinstance(record, dict) or set(record) != {"version", "sha256"} or record["version"] != "1.0":
        raise ValidationError("Registro de aprovação inválido")
    if record["sha256"] != artifact_hashes(directory):
        raise ValidationError("Aprovação desatualizada: revise e aprove novamente os seis artefatos")


def is_safe_url(url):
    if any(char.isspace() or ord(char) < 33 or ord(char) == 127 or char == "\\" for char in url):
        return False
    try:
        parts = urlsplit(url)
        if url.startswith("//") or parts.username is not None or parts.password is not None:
            return False
        if parts.scheme in ("http", "https"):
            return bool(parts.hostname) and (parts.port is None or 1 <= parts.port <= 65535)
        if parts.scheme in ("mailto", "tel"):
            return bool(parts.path) and not parts.netloc
        return not parts.scheme and (url.startswith("/") or url.startswith("#")) and len(url) > 1
    except ValueError:
        return False


def validate_page(page, tokens, components):
    validate_schema(page, "page")
    if not page["title"].strip():
        raise ValidationError("O título da página está vazio")
    headings = []
    for section in page["sections"]:
        if "background" in section and section["background"] not in tokens["colors"]:
            raise ValidationError(f"Token de fundo {section['background']!r} inexistente")
        for token in section.get("padding", {}).values():
            if token not in tokens["spacing"]:
                raise ValidationError(f"Token de espaçamento {token!r} inexistente")
        for item in section["items"]:
            name = item["component"]
            component = components["components"].get(name)
            if component is None:
                raise ValidationError(f"Componente {name!r} não definido")
            if not item["text"].strip():
                raise ValidationError(f"Componente {name}: texto vazio")
            kind = component["type"]
            if kind == "heading":
                if "level" not in item or "url" in item:
                    raise ValidationError(f"Componente {name}: heading exige level e não aceita url")
                headings.append(item["level"])
            elif kind == "button":
                if "url" not in item or "level" in item or not is_safe_url(item["url"]):
                    raise ValidationError(f"Componente {name}: button exige URL segura e não aceita level")
            elif "url" in item or "level" in item:
                raise ValidationError(f"Componente {name}: paragraph não aceita url nem level")
    if headings.count("h1") != 1:
        raise ValidationError("A página deve ter exatamente um heading h1")


def compile_page(page, tokens, components):
    validate_page(page, tokens, components)
    colors = tokens["colors"]
    seen = set()
    seed = json.dumps(page, ensure_ascii=False, sort_keys=True, separators=(",", ":"))

    def element_id(key):
        result = hashlib.sha256(f"{seed}/{key}".encode("utf-8")).hexdigest()[:8]
        if result in seen:
            raise ValidationError(f"Colisão de IDs na posição {key}")
        seen.add(result)
        return result

    content = []
    for index, section in enumerate(page["sections"]):
        elements = []
        for position, item in enumerate(section["items"]):
            component = components["components"][item["component"]]
            kind = component["type"]
            color = colors[component["color"]]
            if kind == "heading":
                widget = "heading"
                settings = {"title": html.escape(item["text"]), "header_size": item["level"], "title_color": color}
            elif kind == "paragraph":
                widget = "text-editor"
                settings = {"editor": f"<p>{html.escape(item['text'])}</p>", "text_color": color}
            else:
                widget = "button"
                settings = {
                    "text": html.escape(item["text"]),
                    "link": {"url": item["url"], "is_external": "", "nofollow": "", "custom_attributes": ""},
                    "button_text_color": color,
                }
                if "background" in component:
                    settings["background_color"] = colors[component["background"]]
            typography = tokens["typography"][component["typography"]]
            settings.update({
                "typography_typography": "custom",
                "typography_font_family": typography["family"],
                "typography_font_size": {"unit": "px", "size": typography["size_px"], "sizes": []},
                "typography_font_weight": str(typography["weight"]),
                "typography_line_height": {"unit": "em", "size": typography["line_height"], "sizes": []},
            })
            elements.append({
                "id": element_id(f"section/{index}/item/{position}"), "elType": "widget",
                "widgetType": widget, "isInner": False, "settings": settings, "elements": [],
            })
        section_settings = {}
        if "background" in section:
            section_settings.update({"background_background": "classic", "background_color": colors[section["background"]]})
        for device, token in section.get("padding", {}).items():
            size = str(tokens["spacing"][token])
            key = "padding" if device == "desktop" else f"padding_{device}"
            section_settings[key] = {"unit": "px", "top": size, "right": size, "bottom": size, "left": size, "isLinked": True}
        content.append({
            "id": element_id(f"section/{index}"), "elType": "container",
            "isInner": False, "settings": section_settings or [], "elements": elements,
        })
    return {"title": page["title"], "type": "page", "version": "0.4", "page_settings": [], "content": content}


def validate_template(template, expected):
    if template != expected:
        raise ValidationError("O template difere da especificação compilada: revise estrutura, widgets e estilos")


def write_new(path, data):
    try:
        with path.open("x", encoding="utf-8", newline="\n") as output:
            json.dump(data, output, ensure_ascii=False, indent=2)
            output.write("\n")
    except OSError as exc:
        raise ValidationError(f"Não foi possível criar {path}: {exc}") from exc


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    approve = sub.add_parser("approve", help="Registrar aprovação explícita do design system")
    approve.add_argument("design", type=Path)
    approve.add_argument("--confirm", action="store_true", required=True, help="Confirmar que os seis arquivos foram revisados")
    build = sub.add_parser("build", help="Gerar um template Elementor em arquivo novo")
    build.add_argument("design", type=Path)
    build.add_argument("page", type=Path)
    build.add_argument("output", type=Path)
    validate = sub.add_parser("validate", help="Conferir template contra design e especificação aprovados")
    validate.add_argument("design", type=Path)
    validate.add_argument("page", type=Path)
    validate.add_argument("template", type=Path)
    args = parser.parse_args(argv)
    try:
        tokens, components = validate_design(args.design)
        if args.command == "approve":
            write_new(args.design / "approval.json", {"version": "1.0", "sha256": artifact_hashes(args.design)})
            print("Aprovação registrada. Alterações posteriores invalidam o registro.")
        else:
            check_approval(args.design)
            template = compile_page(read_json(args.page), tokens, components)
            if args.command == "build":
                write_new(args.output, template)
                print(f"Template gerado: {args.output}. Importação e aparência ainda não verificadas.")
            else:
                validate_template(read_json(args.template), template)
                print("Template consistente com a especificação e o design aprovados.")
    except (ValidationError, OSError) as exc:
        print(f"Erro: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
