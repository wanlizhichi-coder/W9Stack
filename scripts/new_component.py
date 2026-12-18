#!/usr/bin/env python3
"""Scaffold a new W9Stack skill, playbook, or principle and register it in stack.json."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from manifest_schema import (  # noqa: E402
    ALLOWED_PRINCIPLE_GROUPS,
    ALLOWED_SKILL_CATEGORIES,
    ALLOWED_TRACKS,
    KEBAB_RE,
    MAX_SKILL_DESCRIPTION_CHARS,
)

REPO_ROOT = SCRIPT_DIR.parent
STACK_JSON = REPO_ROOT / "stack.json"


def load_manifest() -> dict:
    return json.loads(STACK_JSON.read_text(encoding="utf-8"))


def save_manifest(data: dict) -> None:
    STACK_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def ensure_valid_name(name: str) -> None:
    if not KEBAB_RE.match(name):
        raise SystemExit(f"ERROR: name {name!r} must be kebab-case (lowercase letters, digits, hyphens).")


def create_skill(args: argparse.Namespace) -> None:
    ensure_valid_name(args.name)
    if args.name.startswith("principle-"):
        raise SystemExit(
            f"ERROR: top-level principle skill {args.name!r} is forbidden; use 'playbook' or 'principle' subcommand."
        )
    if "\n" in args.summary or "\r" in args.summary:
        raise SystemExit("ERROR: summary must be single-line.")
    if len(args.summary) > MAX_SKILL_DESCRIPTION_CHARS:
        raise SystemExit(f"ERROR: summary must be <= {MAX_SKILL_DESCRIPTION_CHARS} chars (got {len(args.summary)}).")
    manifest = load_manifest()
    if any(s["name"] == args.name for s in manifest["skills"]):
        raise SystemExit(f"ERROR: skill {args.name!r} already exists in stack.json.")

    skill_dir = REPO_ROOT / "skills" / args.name
    skill_md = skill_dir / "SKILL.md"
    if skill_md.exists():
        raise SystemExit(f"ERROR: {skill_md} already exists.")

    skill_dir.mkdir(parents=True, exist_ok=True)
    auto_invoke = bool(getattr(args, "auto_invoke", False))
    dmi_line = "" if auto_invoke else "disable-model-invocation: true\n"
    content = f"""---
name: {args.name}
description: {json.dumps(args.summary, ensure_ascii=False)}
{dmi_line}---

# {args.name}

{args.summary}

## 硬性前置条件

1. 在改动任何文件前，先自主尽调当前仓库与运行环境事实。
2. 明确本次任务的验收标准与安全边界（不泄露凭据、不越权执行不可逆写操作）。

## 执行阶段

### 阶段一：现状与基线采集
- TODO: 补充基线盘点与复现步骤。

### 阶段二：核心实施
- TODO: 补充核心执行步骤与反模式红线。

### 阶段三：真实核验与交付
- TODO: 补充运行态核验、对比证据与简洁交付格式。
"""
    skill_md.write_text(content, encoding="utf-8")
    skill_record: dict[str, object] = {
        "name": args.name,
        "category": args.category,
        "track": args.track,
        "summary": args.summary,
    }
    if auto_invoke:
        skill_record["auto_invoke"] = True
    manifest["skills"].append(skill_record)
    save_manifest(manifest)
    print(f"CREATED skill: {skill_md.relative_to(REPO_ROOT)}")
    print("NEXT: edit SKILL.md, update README.md/w9-mode if needed, then run: python3 scripts/validate.py")


def create_playbook(args: argparse.Namespace) -> None:
    ensure_valid_name(args.name)
    manifest = load_manifest()
    if any(p["slug"] == args.name for p in manifest["playbooks"]):
        raise SystemExit(f"ERROR: playbook {args.name!r} already exists in stack.json.")
    if args.linked_skill and not any(s["name"] == args.linked_skill for s in manifest["skills"]):
        raise SystemExit(f"ERROR: linked_skill {args.linked_skill!r} does not exist in stack.json.")

    pb_path = REPO_ROOT / "skills" / "w9-mode" / "playbooks" / f"{args.name}.md"
    if pb_path.exists():
        raise SystemExit(f"ERROR: {pb_path} already exists.")

    linked_line = (
        f"- **直接联动**：[`../../{args.linked_skill}/SKILL.md`](../../{args.linked_skill}/SKILL.md)\n"
        if args.linked_skill
        else ""
    )
    content = f"""# Playbook: {args.name}

- **主线**：{args.track}
- **适用场景**：{args.summary}
{linked_line}- **必读原则**：`investigate-before-asking`、`prove-it-works`

## 执行步骤

1. **基线查证**：TODO
2. **核心实施**：TODO
3. **真实核验**：TODO
4. **简洁交付**：TODO
"""
    pb_path.write_text(content, encoding="utf-8")
    manifest["playbooks"].append(
        {
            "slug": args.name,
            "track": args.track,
            "linked_skill": args.linked_skill,
            "summary": args.summary,
        }
    )
    save_manifest(manifest)
    print(f"CREATED playbook: {pb_path.relative_to(REPO_ROOT)}")
    print(f"NEXT: add routing bullet for playbooks/{args.name}.md in skills/w9-mode/SKILL.md, then run python3 scripts/validate.py")


def create_principle(args: argparse.Namespace) -> None:
    ensure_valid_name(args.name)
    manifest = load_manifest()
    if any(p["slug"] == args.name for p in manifest["principles"]):
        raise SystemExit(f"ERROR: principle {args.name!r} already exists in stack.json.")

    pr_path = REPO_ROOT / "skills" / "w9-mode" / "principles" / f"{args.name}.md"
    if pr_path.exists():
        raise SystemExit(f"ERROR: {pr_path} already exists.")

    content = f"""# 原则：{args.name}

## 触发时机
{args.summary}

## 核心要求
1. TODO

## 典型反模式
- TODO

## 合格判据
TODO
"""
    pr_path.write_text(content, encoding="utf-8")
    manifest["principles"].append(
        {
            "slug": args.name,
            "group": args.group,
            "summary": args.summary,
        }
    )
    save_manifest(manifest)
    print(f"CREATED principle: {pr_path.relative_to(REPO_ROOT)}")
    print(f"NEXT: add index bullet for principles/{args.name}.md in skills/w9-mode/SKILL.md, then run python3 scripts/validate.py")


def main() -> int:
    parser = argparse.ArgumentParser(description="Scaffold a new W9Stack component.")
    sub = parser.add_subparsers(dest="kind", required=True)

    p_skill = sub.add_parser("skill", help="Create a new top-level W9Stack skill")
    p_skill.add_argument("name", help="Skill ID in kebab-case")
    p_skill.add_argument("--summary", required=True, help=f"Single-line description (<={MAX_SKILL_DESCRIPTION_CHARS} chars)")
    p_skill.add_argument("--category", default="domain", choices=list(ALLOWED_SKILL_CATEGORIES))
    p_skill.add_argument("--track", default="cross", choices=list(ALLOWED_TRACKS))
    p_skill.add_argument("--auto-invoke", action="store_true", help="Allow model auto-invocation (omit disable-model-invocation)")
    p_skill.set_defaults(func=create_skill)

    p_pb = sub.add_parser("playbook", help="Create a new playbook under w9-mode")
    p_pb.add_argument("name", help="Playbook slug in kebab-case")
    p_pb.add_argument("--summary", required=True, help="When this playbook applies")
    p_pb.add_argument("--track", default="engineering", choices=list(ALLOWED_TRACKS))
    p_pb.add_argument("--linked-skill", default=None, help="Optional linked top-level skill name")
    p_pb.set_defaults(func=create_playbook)

    p_pr = sub.add_parser("principle", help="Create a new atomic principle under w9-mode")
    p_pr.add_argument("name", help="Principle slug in kebab-case")
    p_pr.add_argument("--summary", required=True, help="Trigger and core requirement summary")
    p_pr.add_argument("--group", default="engineering", choices=list(ALLOWED_PRINCIPLE_GROUPS))
    p_pr.set_defaults(func=create_principle)

    args = parser.parse_args()
    args.func(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
