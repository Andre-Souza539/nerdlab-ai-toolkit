import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import install
import update
import validate


class InstallationTests(unittest.TestCase):
    def test_copies_whole_skills_to_platform_destinations(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "source" / "sample"
            (source / "references").mkdir(parents=True)
            (source / "SKILL.md").write_text("instructions", encoding="utf-8")
            (source / "references" / "guide.md").write_text("resource", encoding="utf-8")
            for platform, relative in install.DESTINATIONS.items():
                workspace = root / platform
                workspace.mkdir()
                copied = install.install(source.parent, workspace, platform)
                self.assertEqual(copied, [workspace / relative / "sample"])
                self.assertEqual((copied[0] / "references" / "guide.md").read_text(encoding="utf-8"), "resource")

    def test_conflict_prevents_any_copy_and_preserves_existing_data(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "source"
            for name in ("first", "second"):
                (source / name).mkdir(parents=True)
                (source / name / "SKILL.md").write_text(name, encoding="utf-8")
            existing = root / "workspace" / ".agents" / "skills" / "second"
            existing.mkdir(parents=True)
            (existing / "SKILL.md").write_text("keep", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                install.install(source, root / "workspace", "agents")
            self.assertFalse((existing.parent / "first").exists())
            self.assertEqual((existing / "SKILL.md").read_text(encoding="utf-8"), "keep")

    def test_missing_workspace_and_invalid_source_are_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "source"
            (source / "broken").mkdir(parents=True)
            with self.assertRaises(ValueError):
                install.install(source, root / "missing", "copilot")
            with self.assertRaises(ValueError):
                install.install(source, root, "copilot")

    def test_destination_inside_source_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "skills"
            skill = source / "sample"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text("instructions", encoding="utf-8")
            with self.assertRaises(ValueError):
                install.install(source, skill, "agents")
            self.assertFalse((skill / ".agents").exists())

    def test_cli_installs_catalog_in_new_workspace(self):
        with tempfile.TemporaryDirectory() as temp:
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "install.py"), "--platform", "agents", "--workspace", temp],
                capture_output=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            source = {path.name for path in (ROOT / "skills").iterdir() if path.is_dir()}
            destination = Path(temp) / ".agents" / "skills"
            self.assertEqual(source, {path.name for path in destination.iterdir()})
            for name in source:
                self.assertEqual((ROOT / "skills" / name / "SKILL.md").read_bytes(),
                                 (destination / name / "SKILL.md").read_bytes())


class UpdateTests(unittest.TestCase):
    def test_preview_and_apply_preserve_customized_skills_in_backup(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "source"
            for name in ("existing", "new"):
                (source / name).mkdir(parents=True)
                (source / name / "SKILL.md").write_text("new version", encoding="utf-8")
            workspace = root / "workspace"
            target = workspace / ".github" / "skills"
            (target / "existing").mkdir(parents=True)
            (target / "existing" / "SKILL.md").write_text("custom version", encoding="utf-8")
            (target / "existing" / "custom.txt").write_text("keep", encoding="utf-8")
            (target / "unrelated").mkdir()
            (target / "unrelated" / "SKILL.md").write_text("unrelated", encoding="utf-8")

            plan = update.plan_update(source, workspace, "copilot")
            self.assertEqual([item[2] for item in plan], ["alterada", "nova"])
            self.assertEqual((target / "existing" / "SKILL.md").read_text(encoding="utf-8"), "custom version")
            self.assertFalse((workspace / ".nerdlab-ai-toolkit-backups").exists())

            update.apply_update(plan, workspace)
            backups = list((workspace / ".nerdlab-ai-toolkit-backups").iterdir())
            self.assertEqual(len(backups), 1)
            self.assertEqual((backups[0] / "existing" / "SKILL.md").read_text(encoding="utf-8"), "custom version")
            self.assertEqual((backups[0] / "existing" / "custom.txt").read_text(encoding="utf-8"), "keep")
            self.assertEqual((target / "existing" / "SKILL.md").read_text(encoding="utf-8"), "new version")
            self.assertEqual((target / "new" / "SKILL.md").read_text(encoding="utf-8"), "new version")
            self.assertEqual((target / "unrelated" / "SKILL.md").read_text(encoding="utf-8"), "unrelated")
            self.assertTrue(all(item[2] == "inalterada" for item in update.plan_update(source, workspace, "copilot")))

    def test_rejects_missing_or_unrelated_installation(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "source" / "sample"
            source.mkdir(parents=True)
            (source / "SKILL.md").write_text("source", encoding="utf-8")
            workspace = root / "workspace"
            workspace.mkdir()
            with self.assertRaises(ValueError):
                update.plan_update(source.parent, workspace, "agents")
            (workspace / ".agents" / "skills" / "other").mkdir(parents=True)
            with self.assertRaises(ValueError):
                update.plan_update(source.parent, workspace, "agents")

    def test_cli_preview_then_update_existing_installation(self):
        with tempfile.TemporaryDirectory() as temp:
            workspace = Path(temp)
            install.install(ROOT / "skills", workspace, "agents")
            target = workspace / ".agents" / "skills" / "nl-product-idea" / "SKILL.md"
            target.write_text("custom", encoding="utf-8")
            command = [sys.executable, str(ROOT / "scripts" / "update.py"),
                       "--platform", "agents", "--workspace", temp]
            preview = subprocess.run(command, capture_output=True)
            self.assertEqual(preview.returncode, 0, preview.stderr)
            self.assertEqual(target.read_text(encoding="utf-8"), "custom")
            applied = subprocess.run(command + ["--apply"], capture_output=True)
            self.assertEqual(applied.returncode, 0, applied.stderr)
            self.assertEqual(target.read_bytes(), (ROOT / "skills" / "nl-product-idea" / "SKILL.md").read_bytes())
            backups = list((workspace / ".nerdlab-ai-toolkit-backups").iterdir())
            self.assertEqual((backups[0] / "nl-product-idea" / "SKILL.md").read_text(encoding="utf-8"), "custom")


class ValidationTests(unittest.TestCase):
    def test_valid_yaml_and_invalid_metadata(self):
        with tempfile.TemporaryDirectory() as temp:
            skill = Path(temp) / "sample"
            skill.mkdir()
            file = skill / "SKILL.md"
            file.write_text("---\nname: sample\ndescription: >-\n  Use this for a task.\n---\n# Instructions\n", encoding="utf-8")
            self.assertEqual(validate.validate_skill(skill), [])
            file.write_text("---\nname: Wrong\ndescription: ''\n---\n", encoding="utf-8")
            errors = validate.validate_skill(skill)
            self.assertEqual(len(errors), 3)

    def test_invalid_yaml_and_missing_skill_file(self):
        with tempfile.TemporaryDirectory() as temp:
            skill = Path(temp) / "sample"
            skill.mkdir()
            self.assertIn("ausente", validate.validate_skill(skill)[0])
            (skill / "SKILL.md").write_text("---\nname: [bad\n---\nbody", encoding="utf-8")
            self.assertIn("YAML inválido", validate.validate_skill(skill)[0])

    def test_repository_catalog_passes_validator_cli(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate.py")],
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()

