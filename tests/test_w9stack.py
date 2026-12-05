#!/usr/bin/env python3
"""Automated tests and deterministic property-based checks for W9Stack scripts & invariants."""
from __future__ import annotations

import fnmatch
import json
import random
import re
import shutil
import string
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import install  # noqa: E402
import manifest_schema  # noqa: E402
import validate  # noqa: E402


def clone_repo_to_sandbox(dst: Path) -> Path:
    shutil.copytree(
        REPO_ROOT,
        dst,
        ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache", ".DS_Store"),
    )
    return dst


class TestRepositoryInvariants(unittest.TestCase):
    def test_current_repo_passes_validate(self) -> None:
        errors, counts = validate.validate_repo(REPO_ROOT)
        self.assertEqual(errors, [], f"Unexpected validation errors: {errors}")
        self.assertGreaterEqual(counts["skills"], 9)
        self.assertGreaterEqual(counts["playbooks"], 9)
        self.assertGreaterEqual(counts["principles"], 13)

    def test_rejects_top_level_principle_skill(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            bad_dir = sb / "skills" / "principle-bad"
            bad_dir.mkdir()
            (bad_dir / "SKILL.md").write_text(
                '---\nname: principle-bad\ndescription: "bad"\ndisable-model-invocation: true\n---\n# Bad\n',
                encoding="utf-8",
            )
            data = json.loads((sb / "stack.json").read_text(encoding="utf-8"))
            data["skills"].append(
                {"name": "principle-bad", "category": "domain", "track": "cross", "summary": "bad"}
            )
            (sb / "stack.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("principle-bad" in e and "forbidden" in e for e in errors), errors)

    def test_rejects_fable_52_recommendation_and_overbroad_ban_but_allows_other_fable(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            target = sb / "skills" / "w9-setup" / "SKILL.md"
            original = target.read_text(encoding="utf-8")

            # 1. Recommending claude-fable-5-2 in YAML or fable 5.2 in prose is rejected,
            #    and overly broad "任何 fable 系列" bans are also rejected.
            target.write_text(
                original.replace("<confirmed-coding-model>", "claude-fable-5-2")
                + "\n推荐使用 fable 5.2 模型进行主力开发。\n严禁任何 fable 系列模型。\n",
                encoding="utf-8",
            )
            errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("structured YAML/JSON block" in e for e in errors), errors)
            self.assertTrue(any("without explicit prohibition context" in e for e in errors), errors)
            self.assertTrue(any("overbroad fable ban" in e for e in errors), errors)

            # 2. Non-5.2 fable models (e.g. claude-fable-5-1) are NOT falsely rejected.
            target.write_text(
                original.replace("<confirmed-coding-model>", "claude-fable-5-1")
                + "\n允许使用 claude-fable-5-1 参与协同。\n",
                encoding="utf-8",
            )
            errors_other, _ = validate.validate_repo(sb)
            self.assertEqual(errors_other, [], f"Non-5.2 fable model was falsely rejected: {errors_other}")

    def test_rejects_cursor_lockin_in_skills_and_config_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            target = sb / "skills" / "w9-help" / "SKILL.md"
            target.write_text(
                target.read_text(encoding="utf-8") + "\nRead ~/.cursor/rules/pstack-models.mdc.\n",
                encoding="utf-8",
            )
            data = json.loads((sb / "stack.json").read_text(encoding="utf-8"))
            data["config_path"] = "~/.cursor/rules/w9stack.mdc"
            (sb / "stack.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("Cursor-specific" in e for e in errors), errors)
            self.assertTrue(any("cross-host neutrality" in e for e in errors), errors)

    def test_rejects_redaction_violations(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            leaked = sb / "skills" / "w9-help" / "SKILL.md"
            leaked.write_text(
                leaked.read_text(encoding="utf-8")
                + "\nPath: /Users/alice/secret\nHost: 100.101.102.103\nKey: sk-abcdefghijklmnopqrstuvwx\n",
                encoding="utf-8",
            )
            errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("Hardcoded macOS user path" in e for e in errors), errors)
            self.assertTrue(any("Tailscale or private 100.x IP" in e for e in errors), errors)
            self.assertTrue(any("Potential secret token" in e for e in errors), errors)

    def test_rejects_readme_and_help_drift(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            readme = sb / "README.md"
            readme.write_text(readme.read_text(encoding="utf-8").replace("/w9-swarm", "/w9-removed"), encoding="utf-8")
            w9help = sb / "skills" / "w9-help" / "SKILL.md"
            w9help.write_text(w9help.read_text(encoding="utf-8").replace("/w9-swarm", "/w9-removed"), encoding="utf-8")
            errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("README.md: missing registered skill '/w9-swarm'" in e for e in errors), errors)
            self.assertTrue(any("w9-help/SKILL.md: missing registered skill '/w9-swarm'" in e for e in errors), errors)

    def test_rejects_unknown_principle_reference_and_missing_role(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            pb = sb / "skills" / "w9-mode" / "playbooks" / "bug-fix.md"
            pb.write_text(
                pb.read_text(encoding="utf-8").replace("`fix-root-causes`", "`nonexistent-principle`"),
                encoding="utf-8",
            )
            setup = sb / "skills" / "w9-setup" / "SKILL.md"
            setup.write_text(
                setup.read_text(encoding="utf-8").replace("  swarm_workers:\n", "  other_role:\n"),
                encoding="utf-8",
            )
            errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("unknown principle 'nonexistent-principle'" in e for e in errors), errors)
            self.assertTrue(any("YAML template missing role 'swarm_workers'" in e for e in errors), errors)

    def test_rejects_symlink_inside_skills_dir(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            (sb / "skills" / "w9-help" / "bad-link.md").symlink_to(sb / "README.md")
            errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("symlinks are forbidden under skills/" in e for e in errors), errors)

    def test_rejects_broken_markdown_anchor_and_accepts_valid_anchor(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            target = sb / "skills" / "w9-mode" / "SKILL.md"
            original = target.read_text(encoding="utf-8")

            # Valid heading anchor in model-routing.md passes
            target.write_text(
                original + "\n- Ref: [redlines](references/model-routing.md#2-不可违背的红线)\n",
                encoding="utf-8",
            )
            ok_errors, _ = validate.validate_repo(sb)
            self.assertEqual(ok_errors, [], f"Valid markdown anchor should pass: {ok_errors}")

            # Nonexistent heading anchor fails
            target.write_text(
                original + "\n- Broken: [bad](references/model-routing.md#nonexistent-anchor)\n",
                encoding="utf-8",
            )
            bad_errors, _ = validate.validate_repo(sb)
            self.assertTrue(any("broken markdown anchor" in e for e in bad_errors), bad_errors)

    def test_core_safety_redlines_preserved(self) -> None:
        """Prevent accidental softening or deletion of critical multi-model safety clauses."""
        mr_text = (REPO_ROOT / "skills" / "w9-mode" / "references" / "model-routing.md").read_text(encoding="utf-8")
        self.assertIn("遵循下方全部硬红线", mr_text)
        self.assertIn("严禁未经授权静默替换模型", mr_text)

        mode_text = (REPO_ROOT / "skills" / "w9-mode" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("不自动继承换模授权", mode_text)

    def test_tests_do_not_create_tempdir_in_repo_root(self) -> None:
        """Ensure test isolation: never allocate TemporaryDirectory directly inside REPO_ROOT."""
        forbidden = re.compile(r"TemporaryDirectory\([^)]*dir\s*=\s*REPO_ROOT")
        for test_file in sorted((REPO_ROOT / "tests").glob("*.py")):
            text = test_file.read_text(encoding="utf-8")
            # Strip comments/strings check only on actual calls (exclude this regex literal line itself)
            for lineno, line in enumerate(text.splitlines(), 1):
                if "forbidden = re.compile" in line:
                    continue
                self.assertIsNone(
                    forbidden.search(line),
                    f"{test_file.name}:{lineno} must not create TemporaryDirectory inside REPO_ROOT",
                )

    def test_property_manifest_schema_fuzz_invariants(self) -> None:
        """Deterministic property-based checks on kebab-case, description bounds, and schema enums."""
        rng = random.Random(20261205)
        base_raw = json.loads((REPO_ROOT / "stack.json").read_text(encoding="utf-8"))

        # 1. Valid generated kebab-case names & <=160 single-line summaries always parse cleanly
        for _ in range(40):
            raw = json.loads(json.dumps(base_raw))
            parts = [
                "".join(rng.choices(string.ascii_lowercase + string.digits, k=rng.randint(2, 5)))
                for _ in range(rng.randint(1, 3))
            ]
            name = "w9-" + "-".join(parts)
            summary = "a" * rng.randint(1, manifest_schema.MAX_SKILL_DESCRIPTION_CHARS)
            raw["skills"].append(
                {
                    "name": name,
                    "category": rng.choice(manifest_schema.ALLOWED_SKILL_CATEGORIES),
                    "track": rng.choice(manifest_schema.ALLOWED_TRACKS),
                    "summary": summary,
                }
            )
            _, errs = manifest_schema.parse_manifest_data(raw)
            self.assertEqual(errs, [], f"Valid generated skill {name} failed: {errs}")

        # 2. Descriptions >160 chars or multiline always fail
        for _ in range(25):
            raw = json.loads(json.dumps(base_raw))
            over = "x" * rng.randint(manifest_schema.MAX_SKILL_DESCRIPTION_CHARS + 1, 220)
            raw["skills"][0]["summary"] = over
            _, errs = manifest_schema.parse_manifest_data(raw)
            self.assertTrue(any("exceeds 160 chars" in e for e in errs), errs)

            raw2 = json.loads(json.dumps(base_raw))
            raw2["skills"][0]["summary"] = "line1\nline2"
            _, errs2 = manifest_schema.parse_manifest_data(raw2)
            self.assertTrue(any("single-line" in e for e in errs2), errs2)


class TestInstallAndScaffoldScripts(unittest.TestCase):
    def test_install_preserves_third_party_skills_and_uses_real_copies(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            third_party = target / "poteto-mode"
            third_party.mkdir(parents=True)
            (third_party / "SKILL.md").write_text("# external\n", encoding="utf-8")

            retired = target / "w9-retired-skill"
            retired.mkdir(parents=True)
            (retired / ".w9stack-managed").write_text('{"stack":"W9Stack"}\n', encoding="utf-8")

            proc = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "install.py"), "--target", str(target)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            self.assertTrue((third_party / "SKILL.md").exists(), "Must not touch non-W9Stack skill")
            self.assertFalse(retired.exists(), "Must prune retired managed skill")

            manifest, _ = manifest_schema.load_manifest_file(REPO_ROOT / "stack.json")
            assert manifest is not None
            self.assertIn(".DS_Store", install.INSTALL_IGNORE_PATTERNS)
            self.assertIn("__pycache__", install.INSTALL_IGNORE_PATTERNS)

            def collect_tree_bytes(root: Path, ignore_marker: bool) -> dict[str, bytes]:
                files: dict[str, bytes] = {}
                for path in sorted(root.rglob("*")):
                    rel = path.relative_to(root)
                    if any(
                        any(fnmatch.fnmatch(part, pat) for pat in install.INSTALL_IGNORE_PATTERNS)
                        for part in rel.parts
                    ):
                        continue
                    if ignore_marker and rel.as_posix() == install.MARKER_FILE:
                        continue
                    if path.is_file():
                        files[rel.as_posix()] = path.read_bytes()
                return files

            for skill in manifest.skills:
                installed = target / skill.name
                self.assertTrue(installed.is_dir())
                self.assertFalse(installed.is_symlink(), f"{skill.name} must be a real copy, not symlink")
                self.assertTrue((installed / install.MARKER_FILE).is_file())
                src_files = collect_tree_bytes(REPO_ROOT / "skills" / skill.name, ignore_marker=False)
                dst_files = collect_tree_bytes(installed, ignore_marker=True)
                self.assertEqual(dst_files, src_files, f"Installed copy of {skill.name} diverged from source")

            # Verify every registered playbook and principle is synced under installed w9-mode
            for pb in manifest.playbooks:
                self.assertTrue((target / "w9-mode" / "playbooks" / f"{pb.slug}.md").is_file())
            for pr in manifest.principles:
                self.assertTrue((target / "w9-mode" / "principles" / f"{pr.slug}.md").is_file())

            # Uninstall only removes managed skills
            proc_un = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "install.py"), "--target", str(target), "--uninstall"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc_un.returncode, 0, proc_un.stdout + proc_un.stderr)
            self.assertTrue((third_party / "SKILL.md").exists())
            self.assertFalse((target / "w9-mode").exists())

    def test_new_component_cli_rejects_invalid_inputs_in_sandbox(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sb = clone_repo_to_sandbox(Path(tmp) / "repo")
            script = sb / "scripts" / "new_component.py"

            bad_prefix = subprocess.run(
                [sys.executable, str(script), "skill", "principle-x", "--summary", "bad"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(bad_prefix.returncode, 0)

            bad_link = subprocess.run(
                [
                    sys.executable,
                    str(script),
                    "playbook",
                    "new-pb",
                    "--summary",
                    "test",
                    "--linked-skill",
                    "does-not-exist",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(bad_link.returncode, 0)

            good = subprocess.run(
                [sys.executable, str(script), "skill", "w9-demo-check", "--summary", "演示技能摘要"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(good.returncode, 0, good.stdout + good.stderr)
            self.assertTrue((sb / "skills" / "w9-demo-check" / "SKILL.md").exists())


if __name__ == "__main__":
    unittest.main()
