#!/usr/bin/env python3
"""Validate W9Stack manifest, typed schema, cross-file invariants, links, and redaction rules."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from manifest_schema import (  # noqa: E402
    ALLOWED_MODEL_ROLES,
    KEBAB_RE,
    MAX_SKILL_DESCRIPTION_CHARS,
    load_manifest_file,
)

REPO_ROOT = SCRIPT_DIR.parent

LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
CODE_FENCE_RE = re.compile(r"```.*?```", re.S)
YAML_JSON_FENCE_RE = re.compile(r"```(?:yaml|yml|json)\n(.*?)```", re.S | re.I)
FABLE_52_RE = re.compile(r"\bfable[\s._-]*5[\s._-]*2\b|claude-fable-5-2", re.I)
OVERBROAD_FABLE_BAN_RE = re.compile(
    r"(?:任何|全部|所有)\s*`?fable`?\s*系列|claude-fable-\*|"
    r"(?:严?禁|排除|剔除|杜绝|非|无|non[-_])\s*`?fable(?![\s._-]*5[\s._-]*2)`?",
    re.I,
)
BARE_FABLE_PATTERN_RE = re.compile(r"""^-\s*["']?(?:fable|claude-fable-\*)["']?\s*$""", re.I)
FABLE_BAN_CONTEXT_RE = re.compile(
    r"❌|禁|严禁|排除|不得|不要|绝不|非\s*`?fable|剔除|杜绝|无\s*`?fable|未配置|不配置|"
    r"ban|forbid|never|non-fable|exclude|prohibit|without|not\b|zero",
    re.I,
)
CURSOR_LOCKIN_RE = re.compile(r"\.cursor/rules|pstack-models\.mdc|\bpoteto-agent\b", re.I)

SENSITIVE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (
        "Hardcoded macOS user path (/Users/<name>)",
        re.compile(r"/Users/(?!<user>|<username>)[A-Za-z0-9._-]+"),
    ),
    (
        "Tailscale or private 100.x IP",
        re.compile(r"\b100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d{1,3}\.\d{1,3}\b"),
    ),
    (
        "Potential secret token",
        re.compile(
            r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b|"
            r"\bsk-[A-Za-z0-9]{20,}\b|BEGIN [A-Z ]+ PRIVATE KEY"
        ),
    ),
]


def parse_frontmatter(skill_md: Path, repo_root: Path) -> tuple[dict[str, str], list[str]]:
    errors: list[str] = []
    text = skill_md.read_text(encoding="utf-8")
    rel = skill_md.relative_to(repo_root)
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, [f"{rel}: missing valid YAML frontmatter"]

    meta: dict[str, str] = {}
    for raw_line in m.group(1).splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        kv = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not kv:
            errors.append(f"{rel}: unsupported multiline/malformed frontmatter line: {raw_line!r}")
            continue
        key, val = kv.group(1), kv.group(2).strip()
        if val.startswith('"') and val.endswith('"'):
            try:
                val = json.loads(val)
            except json.JSONDecodeError:
                val = val.strip('"')
        meta[key] = str(val)
    return meta, errors


def _github_heading_anchors(md_path: Path) -> set[str]:
    """Compute GitHub-style heading anchors for a Markdown file (excluding fenced code)."""
    text = CODE_FENCE_RE.sub("", md_path.read_text(encoding="utf-8"))
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    for line in text.splitlines():
        m = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if not m:
            continue
        heading = re.sub(r"`([^`]*)`", r"\1", m.group(1)).strip().lower()
        heading = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading)
        slug = re.sub(r"[^\w\u4e00-\u9fff\s-]", "", heading)
        slug = re.sub(r"\s+", "-", slug).strip("-")
        if not slug:
            continue
        idx = counts.get(slug, 0)
        counts[slug] = idx + 1
        anchors.add(slug if idx == 0 else f"{slug}-{idx}")
    return anchors


def check_markdown_links(md_path: Path, repo_root: Path) -> list[str]:
    errors: list[str] = []
    text = CODE_FENCE_RE.sub("", md_path.read_text(encoding="utf-8"))
    anchor_cache: dict[Path, set[str]] = {}
    for target in LINK_RE.findall(text):
        cleaned = target.strip().strip("<>")
        if not cleaned or cleaned.startswith(("http://", "https://", "mailto:")):
            continue
        if "#" in cleaned:
            path_part, fragment = cleaned.split("#", 1)
        else:
            path_part, fragment = cleaned, ""
        if "<" in path_part or ">" in path_part:
            continue
        resolved = md_path.resolve() if not path_part else (md_path.parent / path_part).resolve()
        if not resolved.exists():
            errors.append(f"{md_path.relative_to(repo_root)}: broken relative link -> {target}")
            continue
        if fragment and resolved.is_file() and resolved.suffix.lower() == ".md":
            if resolved not in anchor_cache:
                anchor_cache[resolved] = _github_heading_anchors(resolved)
            if fragment.lower() not in anchor_cache[resolved]:
                errors.append(f"{md_path.relative_to(repo_root)}: broken markdown anchor -> {target}")
    return errors


def check_redaction(repo_root: Path) -> list[str]:
    errors: list[str] = []
    skip_files = {Path("scripts/validate.py"), Path("tests/test_w9stack.py")}
    for path in sorted(repo_root.rglob("*")):
        if not path.is_file() or path.is_symlink():
            continue
        rel = path.relative_to(repo_root)
        if any(part in {".git", "__pycache__", ".pytest_cache", ".venv"} for part in rel.parts):
            continue
        if path.suffix in {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip"} or path.name == ".DS_Store":
            continue
        if rel in skip_files:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for label, pattern in SENSITIVE_PATTERNS:
            for match in pattern.finditer(text):
                errors.append(f"{rel}: {label}: {match.group(0)!r}")
    return errors


def check_fable_and_host_neutrality(repo_root: Path) -> list[str]:
    errors: list[str] = []
    skills_dir = repo_root / "skills"

    # 1. No Cursor-only config/runtime lock-in inside skills/, scripts/, or stack.json
    check_paths: list[Path] = []
    if skills_dir.exists():
        check_paths.extend(p for p in sorted(skills_dir.rglob("*.md")) if p.is_file())
    stack_json = repo_root / "stack.json"
    if stack_json.exists():
        check_paths.append(stack_json)
    scripts_dir = repo_root / "scripts"
    if scripts_dir.exists():
        check_paths.extend(
            p for p in sorted(scripts_dir.glob("*.py")) if p.name != "validate.py"
        )

    for p in check_paths:
        rel = p.relative_to(repo_root)
        text = p.read_text(encoding="utf-8", errors="replace")
        for lineno, line in enumerate(text.splitlines(), 1):
            if CURSOR_LOCKIN_RE.search(line):
                errors.append(
                    f"{rel}:{lineno}: Cursor-specific path/agent reference forbidden in cross-host runtime files"
                )

    # 2. Strict anti-fable-5.2 check across stack.json and all markdown files
    if stack_json.exists():
        raw_text = stack_json.read_text(encoding="utf-8")
        for lineno, line in enumerate(raw_text.splitlines(), 1):
            if FABLE_52_RE.search(line) and not FABLE_BAN_CONTEXT_RE.search(line):
                errors.append(f"stack.json:{lineno}: mentions 'fable 5.2' outside an explicit prohibition")
            if OVERBROAD_FABLE_BAN_RE.search(line):
                errors.append(
                    f"stack.json:{lineno}: overbroad fable ban; target 'fable 5.2' (claude-fable-5-2) specifically"
                )

    for md_path in sorted(repo_root.rglob("*.md")):
        if not md_path.is_file():
            continue
        rel = md_path.relative_to(repo_root)
        if any(part in {".git", ".venv"} for part in rel.parts):
            continue
        text = md_path.read_text(encoding="utf-8")

        # 2a. Structured YAML/JSON code blocks may only cite fable 5.2 under ban_patterns or comments
        for block in YAML_JSON_FENCE_RE.findall(text):
            in_ban_patterns = False
            for bline in block.splitlines():
                stripped = bline.strip()
                if stripped.startswith("#"):
                    continue
                if re.match(r"^ban_patterns\s*:", stripped):
                    in_ban_patterns = True
                    continue
                if in_ban_patterns and not stripped.startswith("-"):
                    in_ban_patterns = False
                if in_ban_patterns and BARE_FABLE_PATTERN_RE.match(stripped):
                    errors.append(
                        f"{rel}: overbroad fable ban in ban_patterns ({stripped!r}); target 'fable 5.2' / 'claude-fable-5-2'"
                    )
                if FABLE_52_RE.search(stripped) and not in_ban_patterns:
                    errors.append(
                        f"{rel}: structured YAML/JSON block references 'fable 5.2' outside ban_patterns: {stripped!r}"
                    )

        # 2b. Prose lines mentioning fable 5.2 must carry explicit ban/exclusion context; no overbroad series ban
        prose = CODE_FENCE_RE.sub("", text)
        for lineno, line in enumerate(prose.splitlines(), 1):
            if FABLE_52_RE.search(line) and not FABLE_BAN_CONTEXT_RE.search(line):
                errors.append(
                    f"{rel}:{lineno}: mentions 'fable 5.2' without explicit prohibition context"
                )
            if OVERBROAD_FABLE_BAN_RE.search(line):
                errors.append(
                    f"{rel}:{lineno}: overbroad fable ban; target 'fable 5.2' (claude-fable-5-2) specifically"
                )

    return errors


def check_no_symlinks_in_skills(repo_root: Path) -> list[str]:
    errors: list[str] = []
    skills_dir = repo_root / "skills"
    if not skills_dir.exists():
        return errors
    for path in sorted(skills_dir.rglob("*")):
        if path.is_symlink():
            errors.append(f"{path.relative_to(repo_root)}: symlinks are forbidden under skills/")
    return errors


def check_no_tracked_junk(repo_root: Path) -> list[str]:
    errors: list[str] = []
    if not (repo_root / ".git").exists():
        return errors
    proc = subprocess.run(
        ["git", "ls-files"],
        cwd=repo_root,
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        return errors
    for tracked in proc.stdout.splitlines():
        if Path(tracked).name == ".DS_Store":
            errors.append(f"{tracked}: .DS_Store must never be tracked in git")
    return errors


def check_model_role_contract(repo_root: Path) -> list[str]:
    errors: list[str] = []
    mr_path = repo_root / "skills" / "w9-mode" / "references" / "model-routing.md"
    setup_path = repo_root / "skills" / "w9-setup" / "SKILL.md"
    if mr_path.exists():
        mr_text = mr_path.read_text(encoding="utf-8")
        mr_roles = set(re.findall(r"^\|\s*`([a-z_]+)`\s*\|", mr_text, re.M))
        for role in ALLOWED_MODEL_ROLES:
            if role not in mr_roles:
                errors.append(f"skills/w9-mode/references/model-routing.md: missing role {role!r}")
    if setup_path.exists():
        setup_text = setup_path.read_text(encoding="utf-8")
        yaml_blocks = YAML_JSON_FENCE_RE.findall(setup_text)
        yaml_text = "\n".join(yaml_blocks)
        setup_roles = set(re.findall(r"^  ([a-z_]+):", yaml_text, re.M))
        for role in ALLOWED_MODEL_ROLES:
            if role not in setup_roles:
                errors.append(f"skills/w9-setup/SKILL.md: YAML template missing role {role!r}")
    return errors


def validate_repo(repo_root: Path = REPO_ROOT) -> tuple[list[str], dict[str, int]]:
    errors: list[str] = []
    stack_json = repo_root / "stack.json"
    skills_dir = repo_root / "skills"
    mode_dir = skills_dir / "w9-mode"
    playbooks_dir = mode_dir / "playbooks"
    principles_dir = mode_dir / "principles"

    manifest, schema_errors = load_manifest_file(stack_json)
    errors.extend(schema_errors)
    if manifest is None:
        return errors, {"skills": 0, "playbooks": 0, "principles": 0}

    # 1. Skills bidirectional sync + frontmatter checks
    manifest_skills = {item.name: item for item in manifest.skills}
    disk_skills = (
        sorted(d.name for d in skills_dir.iterdir() if d.is_dir() and not d.name.startswith("."))
        if skills_dir.exists()
        else []
    )

    for name in sorted(set(manifest_skills) - set(disk_skills)):
        errors.append(f"stack.json declares skill {name!r}, but skills/{name}/ does not exist")
    for name in sorted(set(disk_skills) - set(manifest_skills)):
        errors.append(f"skills/{name}/ exists on disk, but is not registered in stack.json")

    for name in disk_skills:
        if not KEBAB_RE.match(name):
            errors.append(f"Skill directory {name!r} is not kebab-case")
        if name.startswith("principle-"):
            errors.append(f"skills/{name}/: top-level principle-* skill is forbidden; use w9-mode/principles/")
        skill_md = skills_dir / name / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"skills/{name}/SKILL.md is missing")
            continue
        meta, fm_errors = parse_frontmatter(skill_md, repo_root)
        errors.extend(fm_errors)
        if meta.get("name") != name:
            errors.append(f"skills/{name}/SKILL.md: frontmatter name={meta.get('name')!r} != {name!r}")
        is_auto = name in manifest_skills and manifest_skills[name].auto_invoke
        dmi = meta.get("disable-model-invocation", "").lower()
        if is_auto:
            if dmi == "true":
                errors.append(
                    f"skills/{name}/SKILL.md: stack.json marks auto_invoke=true, so disable-model-invocation must not be true"
                )
        elif dmi != "true":
            errors.append(f"skills/{name}/SKILL.md: must set disable-model-invocation: true")
        desc = meta.get("description", "")
        if not desc:
            errors.append(f"skills/{name}/SKILL.md: missing description")
        else:
            if "\n" in desc or "\r" in desc:
                errors.append(f"skills/{name}/SKILL.md: description must be single-line")
            if len(desc) > MAX_SKILL_DESCRIPTION_CHARS:
                errors.append(
                    f"skills/{name}/SKILL.md: description exceeds {MAX_SKILL_DESCRIPTION_CHARS} chars ({len(desc)})"
                )
        if name in manifest_skills and desc != manifest_skills[name].summary:
            errors.append(f"skills/{name}/SKILL.md: description differs from stack.json summary")

    # 2. Playbooks bidirectional sync + routing + linked_skill & principle reference checks
    manifest_playbooks = {item.slug: item for item in manifest.playbooks}
    disk_playbooks = sorted(p.stem for p in playbooks_dir.glob("*.md")) if playbooks_dir.exists() else []
    for slug in sorted(set(manifest_playbooks) - set(disk_playbooks)):
        errors.append(f"stack.json declares playbook {slug!r}, but file is missing")
    for slug in sorted(set(disk_playbooks) - set(manifest_playbooks)):
        errors.append(f"Playbook {slug}.md exists on disk, but is not registered in stack.json")

    mode_skill_md = mode_dir / "SKILL.md"
    mode_text = mode_skill_md.read_text(encoding="utf-8") if mode_skill_md.exists() else ""
    for slug in disk_playbooks:
        if f"playbooks/{slug}.md" not in mode_text:
            errors.append(f"skills/w9-mode/SKILL.md does not route to playbooks/{slug}.md")

    manifest_principles = {item.slug: item for item in manifest.principles}
    for slug in disk_playbooks:
        pb_path = playbooks_dir / f"{slug}.md"
        pb_text = pb_path.read_text(encoding="utf-8")
        if slug in manifest_playbooks and manifest_playbooks[slug].linked_skill:
            ls = manifest_playbooks[slug].linked_skill
            if f"../../{ls}/SKILL.md" not in pb_text:
                errors.append(
                    f"skills/w9-mode/playbooks/{slug}.md: missing relative link to linked_skill ../../{ls}/SKILL.md"
                )
        for m in re.finditer(r"必读原则[^\n]+", pb_text):
            for ref in re.findall(r"`([a-z0-9-]+)`", m.group(0)):
                if ref not in manifest_principles:
                    errors.append(
                        f"skills/w9-mode/playbooks/{slug}.md: references unknown principle {ref!r}"
                    )

    # 3. Principles bidirectional sync + index check
    disk_principles = sorted(p.stem for p in principles_dir.glob("*.md")) if principles_dir.exists() else []
    for slug in sorted(set(manifest_principles) - set(disk_principles)):
        errors.append(f"stack.json declares principle {slug!r}, but file is missing")
    for slug in sorted(set(disk_principles) - set(manifest_principles)):
        errors.append(f"Principle {slug}.md exists on disk, but is not registered in stack.json")

    for slug in disk_principles:
        if f"principles/{slug}.md" not in mode_text:
            errors.append(f"skills/w9-mode/SKILL.md does not index principles/{slug}.md")

    # 4. README.md, w9-help/SKILL.md, and external-skills-map.md coverage sync
    readme_path = repo_root / "README.md"
    if readme_path.exists():
        readme_text = readme_path.read_text(encoding="utf-8")
        for s in manifest.skills:
            if f"/{s.name}" not in readme_text:
                errors.append(f"README.md: missing registered skill '/{s.name}'")
        for pb in manifest.playbooks:
            if f"`{pb.slug}`" not in readme_text:
                errors.append(f"README.md: missing registered playbook '`{pb.slug}`'")
        for pr in manifest.principles:
            if f"`{pr.slug}`" not in readme_text:
                errors.append(f"README.md: missing registered principle '`{pr.slug}`'")

    help_path = skills_dir / "w9-help" / "SKILL.md"
    if help_path.exists():
        help_text = help_path.read_text(encoding="utf-8")
        for s in manifest.skills:
            if s.name != "w9-help" and f"/{s.name}" not in help_text:
                errors.append(f"skills/w9-help/SKILL.md: missing registered skill '/{s.name}'")

    ext_map_path = mode_dir / "references" / "external-skills-map.md"
    if ext_map_path.exists():
        ext_map_text = ext_map_path.read_text(encoding="utf-8")
        for s in manifest.skills:
            if s.category == "domain" and f"../{s.name}/SKILL.md" not in ext_map_text:
                errors.append(
                    f"skills/w9-mode/references/external-skills-map.md: missing domain skill '../{s.name}/SKILL.md'"
                )

    # 5. Relative link checks across all markdown files
    for md_path in sorted(repo_root.rglob("*.md")):
        if not md_path.is_file():
            continue
        if any(part in {".git", ".venv"} for part in md_path.relative_to(repo_root).parts):
            continue
        errors.extend(check_markdown_links(md_path, repo_root))

    # 6. Anti-fable, cross-host neutrality, model role contract, symlinks, redaction, tracked junk
    errors.extend(check_fable_and_host_neutrality(repo_root))
    errors.extend(check_model_role_contract(repo_root))
    errors.extend(check_no_symlinks_in_skills(repo_root))
    errors.extend(check_redaction(repo_root))
    errors.extend(check_no_tracked_junk(repo_root))

    counts = {
        "skills": len(disk_skills),
        "playbooks": len(disk_playbooks),
        "principles": len(disk_principles),
    }
    return errors, counts


def validate(repo_root: Path = REPO_ROOT) -> int:
    errors, counts = validate_repo(repo_root)
    print(
        f"W9Stack validate: skills={counts['skills']} playbooks={counts['playbooks']} "
        f"principles={counts['principles']} errors={len(errors)}"
    )
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print("VALIDATE OK: 0 errors")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate W9Stack repository invariants.")
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=REPO_ROOT,
        help="Repository root to validate (defaults to this repo).",
    )
    args = parser.parse_args()
    return validate(args.repo_root.resolve())


if __name__ == "__main__":
    raise SystemExit(main())
