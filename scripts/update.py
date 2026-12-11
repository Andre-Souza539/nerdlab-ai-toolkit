"""Preview and update an existing workspace installation, preserving backups."""

import argparse
import hashlib
import os
import shutil
import sys
import tempfile
from pathlib import Path

from install import DESTINATIONS, ROOT


def snapshot(directory: Path) -> dict:
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError(f"Esperado diretório sem link simbólico: {directory}")
    entries = {}

    def fail(error):
        raise error

    for current, directories, files in os.walk(directory, followlinks=False, onerror=fail):
        for name in sorted(directories + files):
            path = Path(current) / name
            relative = path.relative_to(directory).as_posix()
            if path.is_symlink():
                raise ValueError(f"Links simbólicos não são suportados: {path}")
            if path.is_dir():
                entries[relative] = None
            elif path.is_file():
                digest = hashlib.sha256()
                with path.open("rb") as file:
                    for chunk in iter(lambda: file.read(65536), b""):
                        digest.update(chunk)
                entries[relative] = digest.hexdigest()
            else:
                raise ValueError(f"Tipo de arquivo não suportado: {path}")
    return entries


def plan_update(source: Path, workspace: Path, platform: str) -> list:
    if not workspace.is_dir() or not source.is_dir():
        raise ValueError("O workspace e o diretório de skills devem existir.")
    destination = workspace / DESTINATIONS[platform]
    if not destination.is_dir():
        raise ValueError(f"Instalação não encontrada: {destination}")
    if not destination.resolve().is_relative_to(workspace.resolve()):
        raise ValueError(f"O destino deve estar dentro do workspace: {destination}")
    if destination.resolve().is_relative_to(source.resolve()):
        raise ValueError(f"O destino não pode estar dentro do diretório de skills: {destination}")
    skills = sorted(path for path in source.iterdir() if path.is_dir() or path.is_symlink())
    if not skills:
        raise ValueError(f"Nenhuma skill encontrada em: {source}")
    plan = []
    for skill in skills:
        if not (skill / "SKILL.md").is_file():
            raise ValueError(f"Skill sem SKILL.md: {skill}")
        source_snapshot = snapshot(skill)
        target = destination / skill.name
        if target.is_symlink():
            raise ValueError(f"Destino é um link simbólico: {target}")
        if target.exists():
            state = "inalterada" if snapshot(target) == source_snapshot else "alterada"
        else:
            state = "nova"
        plan.append((skill, target, state))
    if not any(state != "nova" for _, _, state in plan):
        raise ValueError("Nenhuma skill do toolkit encontrada no destino; confira o workspace e a plataforma.")
    return plan


def apply_update(plan: list, workspace: Path) -> None:
    changed = [item for item in plan if item[2] == "alterada"]
    backup = None
    if changed:
        backup_root = workspace / ".nerdlab-ai-toolkit-backups"
        if backup_root.is_symlink():
            raise ValueError(f"O diretório de backup não pode ser um link simbólico: {backup_root}")
        backup_root.mkdir(exist_ok=True)
        backup = Path(tempfile.mkdtemp(prefix="update-", dir=str(backup_root)))
        print(f"Backup das pastas substituídas: {backup}", flush=True)
    for source, target, state in plan:
        if state == "inalterada":
            continue
        if state == "alterada":
            target.rename(backup / source.name)
        shutil.copytree(source, target)
        print(f"Atualizada: {target}", flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Mostra ou aplica atualizações das skills instaladas.")
    parser.add_argument("--platform", required=True, choices=DESTINATIONS)
    parser.add_argument("--workspace", required=True, type=Path)
    parser.add_argument("--apply", action="store_true", help="Aplica o plano, com backup das skills alteradas")
    args = parser.parse_args()
    try:
        plan = plan_update(ROOT / "skills", args.workspace, args.platform)
        for source, _, state in plan:
            print(f"{state}: {source.name}")
        if args.apply:
            apply_update(plan, args.workspace)
            print("Atualização concluída. Inicie uma nova sessão para descobrir as skills.")
        else:
            print("Prévia apenas; nenhuma alteração feita. Revise as pastas antes de usar --apply.")
    except (OSError, ValueError, shutil.Error) as exc:
        print(f"Erro: {exc}. Se a aplicação começou, inspecione o destino e os backups antes de tentar novamente.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
