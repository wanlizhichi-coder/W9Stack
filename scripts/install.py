#!/usr/bin/env python3
"""Install, sync, or uninstall W9Stack skills into ~/.agents/skills/ via real copies (no absolute symlinks)."""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from manifest_schema import load_manifest_file  # noqa: E402

REPO_ROOT = SCRIPT_DIR.parent
STACK_JSON = REPO_ROOT / "stack.json"
SKILLS_SRC = REPO_ROOT / "skills"
MARKER_FILE = ".w9stack-managed"
INSTALL_IGNORE_PATTERNS: tuple[str, ...] = (".DS_Store", "__pycache__", "*.pyc")


def load_manifest():
    manifest, errors = load_manifest_file(STACK_JSON)
    if manifest is None or errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        raise SystemExit(1)
    return manifest


def copy_skill_dir(src: Path, dst: Path, version: str, dry_run: bool) -> None:
    if dry_run:
        action = "UPDATE" if dst.exists() else "INSTALL"
        print(f"[dry-run] {action}: {src.name} -> {dst}")
        return

    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.is_symlink():
        dst.unlink()

    with tempfile.TemporaryDirectory(prefix=f".w9-stage-{src.name}-", dir=dst.parent) as tmp_str:
        staged = Path(tmp_str) / src.name
        shutil.copytree(src, staged, ignore=shutil.ignore_patterns(*INSTALL_IGNORE_PATTERNS))
        (staged / MARKER_FILE).write_text(
            json.dumps({"stack": "W9Stack", "version": version, "skill": src.name}, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        backup = None
        if dst.exists():
            backup = dst.parent / f".w9-backup-{src.name}-{os.getpid()}"
            if backup.exists():
                shutil.rmtree(backup)
            dst.rename(backup)
        try:
            staged.rename(dst)
        except Exception:
            if backup and backup.exists() and not dst.exists():
                backup.rename(dst)
            raise
        finally:
            if backup and backup.exists():
                shutil.rmtree(backup)
    print(f"INSTALLED: {src.name} -> {dst}")


def uninstall_managed(target_dir: Path, dry_run: bool) -> None:
    if not target_dir.exists():
        print(f"Target directory does not exist: {target_dir}")
        return
    removed = 0
    for entry in sorted(target_dir.iterdir()):
        if not entry.is_dir() or entry.is_symlink():
            continue
        if (entry / MARKER_FILE).exists():
            if dry_run:
                print(f"[dry-run] REMOVE managed skill: {entry}")
            else:
                shutil.rmtree(entry)
                print(f"REMOVED: {entry}")
            removed += 1
    print(f"Uninstall finished: {removed} W9Stack-managed skill(s) affected.")


def run_sync_script(local_only: bool, dry_run: bool) -> int:
    sync_script = Path.home() / ".agents" / "sync-skills.sh"
    if not sync_script.exists():
        print(f"NOTE: {sync_script} not found; skipping multi-host sync.", file=sys.stderr)
        return 0
    cmd = ["bash", str(sync_script)]
    if local_only:
        cmd.extend(["--local-only", "--verify"])
    elif dry_run:
        cmd.append("--dry-run")
    print(f"Running: {' '.join(cmd)}")
    return subprocess.run(cmd, check=False).returncode


def main() -> int:
    parser = argparse.ArgumentParser(description="Install W9Stack skills into an agent skills directory.")
    parser.add_argument(
        "--target",
        type=Path,
        default=Path.home() / ".agents" / "skills",
        help="Destination skills directory (default: ~/.agents/skills)",
    )
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without writing")
    parser.add_argument("--uninstall", action="store_true", help="Remove only W9Stack-managed skills from target")
    parser.add_argument("--skip-validate", action="store_true", help="Skip running scripts/validate.py before install")
    parser.add_argument("--local-rebuild", action="store_true", help="Run ~/.agents/sync-skills.sh --local-only --verify after install")
    parser.add_argument("--sync-macs", action="store_true", help="Run ~/.agents/sync-skills.sh across configured Macs after install")
    args = parser.parse_args()

    target_dir = args.target.expanduser().resolve()

    if args.uninstall:
        uninstall_managed(target_dir, args.dry_run)
        if args.local_rebuild and not args.dry_run:
            return run_sync_script(local_only=True, dry_run=False)
        return 0

    if not args.skip_validate:
        rc = subprocess.run([sys.executable, str(REPO_ROOT / "scripts" / "validate.py")], check=False).returncode
        if rc != 0:
            print("Aborting install because validate.py failed.", file=sys.stderr)
            return rc

    manifest = load_manifest()
    version = manifest.version
    declared_names = [item.name for item in manifest.skills]
    declared_set = set(declared_names)

    # Prune retired W9Stack-managed skills removed from stack.json
    if target_dir.exists():
        for entry in sorted(target_dir.iterdir()):
            if entry.is_dir() and not entry.is_symlink() and (entry / MARKER_FILE).exists() and entry.name not in declared_set:
                if args.dry_run:
                    print(f"[dry-run] PRUNE retired managed skill: {entry}")
                else:
                    shutil.rmtree(entry)
                    print(f"PRUNED retired skill: {entry}")

    for name in declared_names:
        src = SKILLS_SRC / name
        if not src.is_dir():
            print(f"ERROR: missing skill directory {src}", file=sys.stderr)
            return 1
        copy_skill_dir(src, target_dir / name, version, args.dry_run)

    if args.sync_macs:
        return run_sync_script(local_only=False, dry_run=args.dry_run)
    if args.local_rebuild and not args.dry_run:
        return run_sync_script(local_only=True, dry_run=False)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
