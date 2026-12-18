#!/usr/bin/env python3
"""Typed schema and shared invariants for W9Stack manifest and repository checks."""
from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
import re
from typing import Any, Literal

SkillCategory = Literal["core", "domain"]
Track = Literal["engineering", "research", "cross"]
PrincipleGroup = Literal["alignment", "engineering", "research", "collaboration"]

ALLOWED_SKILL_CATEGORIES: tuple[str, ...] = ("core", "domain")
ALLOWED_TRACKS: tuple[str, ...] = ("engineering", "research", "cross")
ALLOWED_PRINCIPLE_GROUPS: tuple[str, ...] = (
    "alignment",
    "engineering",
    "research",
    "collaboration",
)
ALLOWED_MODEL_ROLES: tuple[str, ...] = (
    "swarm_workers",
    "primary_coding",
    "hardest_tasks",
    "research_verify",
    "review_panel",
    "vote_panel",
)

EXPECTED_CONFIG_PATH = "~/.agents/w9stack-models.yaml"
MAX_SKILL_DESCRIPTION_CHARS = 160
KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")


@dataclass(frozen=True)
class SkillEntry:
    name: str
    category: SkillCategory
    track: Track
    summary: str
    auto_invoke: bool = False


@dataclass(frozen=True)
class PlaybookEntry:
    slug: str
    track: Track
    linked_skill: str | None
    summary: str


@dataclass(frozen=True)
class PrincipleEntry:
    slug: str
    group: PrincipleGroup
    summary: str


@dataclass(frozen=True)
class StackManifest:
    name: str
    version: str
    description: str
    mode_skill: str
    config_path: str
    skills: tuple[SkillEntry, ...]
    playbooks: tuple[PlaybookEntry, ...]
    principles: tuple[PrincipleEntry, ...]


def _require_nonempty_str(obj: dict[str, Any], field: str, ctx: str, errors: list[str]) -> str:
    val = obj.get(field)
    if not isinstance(val, str) or not val.strip():
        errors.append(f"{ctx}: field {field!r} must be a non-empty string")
        return ""
    return val


def parse_manifest_data(raw: Any) -> tuple[StackManifest | None, list[str]]:
    """Validate raw JSON object into a typed StackManifest."""
    errors: list[str] = []
    if not isinstance(raw, dict):
        return None, ["stack.json root must be a JSON object"]

    name = _require_nonempty_str(raw, "name", "stack.json", errors)
    version = _require_nonempty_str(raw, "version", "stack.json", errors)
    if version and not SEMVER_RE.match(version):
        errors.append(f"stack.json: version {version!r} must follow semver (X.Y.Z)")
    description = _require_nonempty_str(raw, "description", "stack.json", errors)
    mode_skill = _require_nonempty_str(raw, "mode_skill", "stack.json", errors)
    config_path = _require_nonempty_str(raw, "config_path", "stack.json", errors)
    if config_path and config_path != EXPECTED_CONFIG_PATH:
        errors.append(
            f"stack.json: config_path must be {EXPECTED_CONFIG_PATH!r} for cross-host neutrality (got {config_path!r})"
        )

    raw_skills = raw.get("skills")
    raw_playbooks = raw.get("playbooks")
    raw_principles = raw.get("principles")
    if not isinstance(raw_skills, list):
        errors.append("stack.json: 'skills' must be a list")
        raw_skills = []
    if not isinstance(raw_playbooks, list):
        errors.append("stack.json: 'playbooks' must be a list")
        raw_playbooks = []
    if not isinstance(raw_principles, list):
        errors.append("stack.json: 'principles' must be a list")
        raw_principles = []

    skills: list[SkillEntry] = []
    seen_skills: set[str] = set()
    for idx, item in enumerate(raw_skills):
        ctx = f"stack.json.skills[{idx}]"
        if not isinstance(item, dict):
            errors.append(f"{ctx}: must be an object")
            continue
        sname = _require_nonempty_str(item, "name", ctx, errors)
        category = _require_nonempty_str(item, "category", ctx, errors)
        track = _require_nonempty_str(item, "track", ctx, errors)
        summary = _require_nonempty_str(item, "summary", ctx, errors)
        if sname:
            if not KEBAB_RE.match(sname):
                errors.append(f"{ctx}: name {sname!r} must be kebab-case")
            if sname.startswith("principle-"):
                errors.append(f"{ctx}: top-level principle skill {sname!r} is forbidden; place under w9-mode/principles/")
            if sname in seen_skills:
                errors.append(f"{ctx}: duplicate skill name {sname!r}")
            seen_skills.add(sname)
        if category and category not in ALLOWED_SKILL_CATEGORIES:
            errors.append(f"{ctx}: invalid category {category!r} (allowed: {ALLOWED_SKILL_CATEGORIES})")
        if track and track not in ALLOWED_TRACKS:
            errors.append(f"{ctx}: invalid track {track!r} (allowed: {ALLOWED_TRACKS})")
        if summary:
            if "\n" in summary or "\r" in summary:
                errors.append(f"{ctx}: summary must be single-line")
            if len(summary) > MAX_SKILL_DESCRIPTION_CHARS:
                errors.append(f"{ctx}: summary exceeds {MAX_SKILL_DESCRIPTION_CHARS} chars ({len(summary)})")
        raw_auto = item.get("auto_invoke", False)
        if not isinstance(raw_auto, bool):
            errors.append(f"{ctx}: field 'auto_invoke' must be a boolean")
            auto_invoke = False
        else:
            auto_invoke = raw_auto
        skills.append(SkillEntry(sname, category, track, summary, auto_invoke=auto_invoke))  # type: ignore[arg-type]

    if mode_skill and mode_skill not in seen_skills:
        errors.append(f"stack.json: mode_skill {mode_skill!r} is not declared in skills[]")

    playbooks: list[PlaybookEntry] = []
    seen_playbooks: set[str] = set()
    for idx, item in enumerate(raw_playbooks):
        ctx = f"stack.json.playbooks[{idx}]"
        if not isinstance(item, dict):
            errors.append(f"{ctx}: must be an object")
            continue
        slug = _require_nonempty_str(item, "slug", ctx, errors)
        track = _require_nonempty_str(item, "track", ctx, errors)
        summary = _require_nonempty_str(item, "summary", ctx, errors)
        linked = item.get("linked_skill")
        if linked is not None and (not isinstance(linked, str) or not linked.strip()):
            errors.append(f"{ctx}: linked_skill must be null or a non-empty string")
            linked = None
        if slug:
            if not KEBAB_RE.match(slug):
                errors.append(f"{ctx}: slug {slug!r} must be kebab-case")
            if slug in seen_playbooks:
                errors.append(f"{ctx}: duplicate playbook slug {slug!r}")
            seen_playbooks.add(slug)
        if track and track not in ALLOWED_TRACKS:
            errors.append(f"{ctx}: invalid track {track!r} (allowed: {ALLOWED_TRACKS})")
        if linked and linked not in seen_skills:
            errors.append(f"{ctx}: linked_skill {linked!r} does not exist in skills[]")
        playbooks.append(PlaybookEntry(slug, track, linked, summary))  # type: ignore[arg-type]

    principles: list[PrincipleEntry] = []
    seen_principles: set[str] = set()
    for idx, item in enumerate(raw_principles):
        ctx = f"stack.json.principles[{idx}]"
        if not isinstance(item, dict):
            errors.append(f"{ctx}: must be an object")
            continue
        slug = _require_nonempty_str(item, "slug", ctx, errors)
        group = _require_nonempty_str(item, "group", ctx, errors)
        summary = _require_nonempty_str(item, "summary", ctx, errors)
        if slug:
            if not KEBAB_RE.match(slug):
                errors.append(f"{ctx}: slug {slug!r} must be kebab-case")
            if slug in seen_principles:
                errors.append(f"{ctx}: duplicate principle slug {slug!r}")
            seen_principles.add(slug)
        if group and group not in ALLOWED_PRINCIPLE_GROUPS:
            errors.append(f"{ctx}: invalid group {group!r} (allowed: {ALLOWED_PRINCIPLE_GROUPS})")
        principles.append(PrincipleEntry(slug, group, summary))  # type: ignore[arg-type]

    manifest = StackManifest(
        name=name,
        version=version,
        description=description,
        mode_skill=mode_skill,
        config_path=config_path,
        skills=tuple(skills),
        playbooks=tuple(playbooks),
        principles=tuple(principles),
    )
    return manifest, errors


def load_manifest_file(stack_json_path: Path) -> tuple[StackManifest | None, list[str]]:
    if not stack_json_path.exists():
        return None, [f"missing {stack_json_path.name}"]
    try:
        raw = json.loads(stack_json_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return None, [f"invalid JSON in {stack_json_path.name}: {exc}"]
    return parse_manifest_data(raw)
