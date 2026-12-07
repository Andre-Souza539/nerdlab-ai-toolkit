"""Install complete skill directories into a selected workspace."""

import argparse
import shutil
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DESTINATIONS = {"copilot": Path(".github") / "skills", "agents": Path(".agents") / "skills"}


def install(source: Path, workspace: Path, platform: str) -> list:
    if not workspace.is_dir():
        raise ValueError(f"O workspace deve ser um diretório existente: {workspace}")
    if not source.is_dir():
        raise ValueError(f"Diretório de skills não encontrado: {source}")
    skills = sorted(path for path in source.iterdir() if path.is_dir())
    if not skills:
        raise ValueError(f"Nenhuma skill encontrada em: {source}")
    missing = [path for path in skills if not (path / "SKILL.md").is_file()]
    if missing:
        raise ValueError("Skills sem SKILL.md: " + ", ".join(path.name for path in missing))

    destination = workspace / DESTINATIONS[platform]
    if destination.resolve().is_relative_to(source.resolve()):
        raise ValueError(f"O destino não pode estar dentro do diretório de skills: {destination}")
    conflicts = [destination / skill.name for skill in skills if (destination / skill.name).exists() or (destination / skill.name).is_symlink()]
    if conflicts:
        raise FileExistsError("Destinos já existentes; nada foi copiado: " + ", ".join(map(str, conflicts)))

    destination.mkdir(parents=True, exist_ok=True)
    copied = []
    for skill in skills:
        target = destination / skill.name
        shutil.copytree(skill, target)
        copied.append(target)
    return copied


def main() -> int:
    parser = argparse.ArgumentParser(description="Copia as skills para um workspace sem sobrescrever arquivos.")
    parser.add_argument("--platform", required=True, choices=DESTINATIONS)
    parser.add_argument("--workspace", required=True, type=Path, help="Diretório existente do projeto de destino")
    args = parser.parse_args()
    try:
        copied = install(ROOT / "skills", args.workspace, args.platform)
    except (OSError, ValueError, shutil.Error) as exc:
        print(f"Erro na instalação: {exc}. Verifique se houve cópia parcial.", file=sys.stderr)
        return 1
    print(f"{len(copied)} skills instaladas em {copied[0].parent}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
