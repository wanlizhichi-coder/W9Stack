#!/usr/bin/env python3
"""Validate W9Stack manifest, skill frontmatter, links, and redaction rules."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
STACK_JSON = REPO_ROOT / "stack.json"
SKILLS_DIR = REPO_ROOT / "skills"
MODE_DIR = SKILLS_DIR / "w9-mode"
PLAYBOOKS_DIR = MODE_DIR / "playbooks"
PRINCIPLES_DIR = MODE_DIR / "principles"

KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
CODE_FENCE_RE = re.compile(r"```.*?```", re.S)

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
        re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b|\bsk-[A-Za-z0-9]{20,}\b|BEGIN [A-Z ]+ PRIVATE KEY"),
    ),
]


def parse_frontmatter(skill_md: Path) -> tuple[dict[str, str], list[str]]:
    errors: list[str] = []
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, [f"{skill_md.relative_to(REPO_ROOT)}: missing valid YAML frontmatter"]

    meta: dict[str, str] = {}
    for raw_line in m.group(1).splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        kv = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not kv:
            errors.append(f"{skill_md.relative_to(REPO_ROOT)}: unsupported multiline/malformed frontmatter line: {raw_line!r}")
            continue
        key, val = kv.group(1), kv.group(2).strip()
        if val.startswith('"') and val.endswith('"'):
            try:
                val = json.loads(val)
            except json.JSONDecodeError:
                val = val.strip('"')
        meta[key] = str(val)
    return meta, errors


def check_markdown_links(md_path: Path) -> list[str]:
    errors: list[str] = []
    text = CODE_FENCE_RE.sub("", md_path.read_text(encoding="utf-8"))
    for target in LINK_RE.findall(text):
        cleaned = target.strip().strip("<>")
        if not cleaned or cleaned.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path_part = cleaned.split("#", 1)[0]
        if not path_part or "<" in path_part or ">" in path_part:
            continue
        resolved = (md_path.parent / path_part).resolve()
        if not resolved.exists():
            errors.append(f"{md_path.relative_to(REPO_ROOT)}: broken relative link -> {target}")
    return errors


def check_redaction() -> list[str]:
    errors: list[str] = []
    for path in sorted(REPO_ROOT.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(REPO_ROOT)
        if any(part == ".git" for part in rel.parts):
            continue
        if path.suffix in {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip"}:
            continue
        if rel == Path("scripts/validate.py"):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for label, pattern in SENSITIVE_PATTERNS:
            for match in pattern.finditer(text):
                errors.append(f"{rel}: {label}: {match.group(0)!r}")
    return errors


def validate() -> int:
    errors: list[str] = []

    if not STACK_JSON.exists():
        print("ERROR: missing stack.json", file=sys.stderr)
        return 1

    try:
        manifest = json.loads(STACK_JSON.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid stack.json: {exc}", file=sys.stderr)
        return 1

    # 1. Skills bidirectional sync + frontmatter checks
    manifest_skills = {item["name"]: item for item in manifest.get("skills", [])}
    disk_skills = sorted(
        d.name for d in SKILLS_DIR.iterdir()
        if d.is_dir() and not d.name.startswith(".")
    )

    for name in sorted(set(manifest_skills) - set(disk_skills)):
        errors.append(f"stack.json declares skill {name!r}, but skills/{name}/ does not exist")
    for name in sorted(set(disk_skills) - set(manifest_skills)):
        errors.append(f"skills/{name}/ exists on disk, but is not registered in stack.json")

    for name in disk_skills:
        if not KEBAB_RE.match(name):
            errors.append(f"Skill directory {name!r} is not kebab-case")
        skill_md = SKILLS_DIR / name / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"skills/{name}/SKILL.md is missing")
            continue
        meta, fm_errors = parse_frontmatter(skill_md)
        errors.extend(fm_errors)
        if meta.get("name") != name:
            errors.append(f"skills/{name}/SKILL.md: frontmatter name={meta.get('name')!r} != {name!r}")
        if meta.get("disable-model-invocation", "").lower() != "true":
            errors.append(f"skills/{name}/SKILL.md: must set disable-model-invocation: true")
        desc = meta.get("description", "")
        if not desc:
            errors.append(f"skills/{name}/SKILL.md: missing description")
        elif len(desc) > 160:
            errors.append(f"skills/{name}/SKILL.md: description exceeds 160 chars ({len(desc)})")
        if name in manifest_skills and desc != manifest_skills[name].get("summary"):
            errors.append(f"skills/{name}/SKILL.md: description differs from stack.json summary")

    # 2. Playbooks bidirectional sync + routing check
    manifest_playbooks = {item["slug"]: item for item in manifest.get("playbooks", [])}
    disk_playbooks = sorted(p.stem for p in PLAYBOOKS_DIR.glob("*.md"))
    for slug in sorted(set(manifest_playbooks) - set(disk_playbooks)):
        errors.append(f"stack.json declares playbook {slug!r}, but file is missing")
    for slug in sorted(set(disk_playbooks) - set(manifest_playbooks)):
        errors.append(f"Playbook {slug}.md exists on disk, but is not registered in stack.json")

    mode_text = (MODE_DIR / "SKILL.md").read_text(encoding="utf-8")
    for slug in disk_playbooks:
        if f"playbooks/{slug}.md" not in mode_text:
            errors.append(f"skills/w9-mode/SKILL.md does not route to playbooks/{slug}.md")

    # 3. Principles bidirectional sync + index check
    manifest_principles = {item["slug"]: item for item in manifest.get("principles", [])}
    disk_principles = sorted(p.stem for p in PRINCIPLES_DIR.glob("*.md"))
    for slug in sorted(set(manifest_principles) - set(disk_principles)):
        errors.append(f"stack.json declares principle {slug!r}, but file is missing")
    for slug in sorted(set(disk_principles) - set(manifest_principles)):
        errors.append(f"Principle {slug}.md exists on disk, but is not registered in stack.json")

    for slug in disk_principles:
        if f"principles/{slug}.md" not in mode_text:
            errors.append(f"skills/w9-mode/SKILL.md does not index principles/{slug}.md")

    # 4. Relative link checks across all markdown files
    for md_path in sorted(REPO_ROOT.rglob("*.md")):
        if any(part == ".git" for part in md_path.relative_to(REPO_ROOT).parts):
            continue
        errors.extend(check_markdown_links(md_path))

    # 5. Sensitive info / machine-path redaction scan
    errors.extend(check_redaction())

    print(
        f"W9Stack validate: skills={len(disk_skills)} playbooks={len(disk_playbooks)} "
        f"principles={len(disk_principles)} errors={len(errors)}"
    )
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print("VALIDATE OK: 0 errors")
    return 0


if __name__ == "__main__":
    raise SystemExit(validate())
