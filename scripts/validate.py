"""Validate the toolkit's portable skill metadata and basic structure."""

import re
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parent.parent
NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def validate_skill(skill: Path) -> list:
    path = skill / "SKILL.md"
    if not path.is_file():
        return [f"{path}: arquivo ausente"]
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return [f"{path}: {exc}"]
    parts = text.splitlines()
    if not parts or parts[0] != "---":
        return [f"{path}: frontmatter deve começar com ---"]
    try:
        end = parts.index("---", 1)
    except ValueError:
        return [f"{path}: frontmatter sem fechamento ---"]
    try:
        metadata = yaml.safe_load("\n".join(parts[1:end]))
    except yaml.YAMLError as exc:
        return [f"{path}: YAML inválido: {exc}"]
    if not isinstance(metadata, dict):
        return [f"{path}: frontmatter deve ser um mapeamento YAML"]
    errors = []
    name = metadata.get("name")
    if not isinstance(name, str) or len(name) > 64 or not NAME.fullmatch(name) or name != skill.name:
        errors.append(f"{path}: name inválido ou diferente do diretório")
    description = metadata.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        errors.append(f"{path}: description deve ter de 1 a 1024 caracteres")
    if not "\n".join(parts[end + 1:]).strip():
        errors.append(f"{path}: instruções ausentes")
    return errors


def main() -> int:
    source = ROOT / "skills"
    if not source.is_dir():
        print(f"Diretório de skills não encontrado: {source}", file=sys.stderr)
        return 1
    skills = sorted(path for path in source.iterdir() if path.is_dir())
    if not skills:
        print(f"Nenhuma skill encontrada em: {source}", file=sys.stderr)
        return 1
    errors = [error for skill in skills for error in validate_skill(skill)]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"{len(skills)} skills válidas nas verificações locais.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
