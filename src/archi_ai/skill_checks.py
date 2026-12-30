"""Deterministic checks for Antigravity customizations (.agents/ rules, skills, agents, hooks)."""

from __future__ import annotations

import json
from pathlib import Path
import re
from typing import Any

import yaml

VALID_TRIGGERS = {"always_on", "model_decision", "glob", "manual"}
SKILL_NAME_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$")
MAX_RULE_BYTES = 24_000
MAX_SKILL_LINES = 500
MAX_DESC_CHARS = 1024
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def _split_frontmatter(text: str) -> tuple[dict[str, Any] | None, str, str | None]:
    if not text.startswith("---\n"):
        return None, text, "Missing starting YAML frontmatter delimiter '---'."
    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        return None, text, "Missing closing YAML frontmatter delimiter '---'."
    raw_yaml = parts[0][4:]
    try:
        data = yaml.safe_load(raw_yaml)
    except yaml.YAMLError as exc:
        return None, parts[1], f"Invalid YAML frontmatter: {exc}"
    if not isinstance(data, dict):
        return None, parts[1], "YAML frontmatter must be a mapping."
    return data, parts[1], None


def check_customizations(root: Path) -> dict[str, Any]:
    errors: list[str] = []
    stats = {"rules": 0, "skills": 0, "agents": 0, "hooks": 0}

    # AGENTS.md size check
    agents_md = root / "AGENTS.md"
    if not agents_md.exists():
        errors.append("AGENTS.md missing at repository root.")
    elif agents_md.stat().st_size > MAX_RULE_BYTES:
        errors.append(f"AGENTS.md exceeds 24,000 byte limit ({agents_md.stat().st_size} bytes).")

    # Rules
    rules_dir = root / ".agents" / "rules"
    if rules_dir.is_dir():
        for rf in sorted(rules_dir.glob("*.md")):
            stats["rules"] += 1
            if rf.stat().st_size > MAX_RULE_BYTES:
                errors.append(f"{rf.relative_to(root)} exceeds {MAX_RULE_BYTES} bytes.")
            fm, _, err = _split_frontmatter(rf.read_text(encoding="utf-8"))
            if err or fm is None:
                errors.append(f"{rf.relative_to(root)}: {err}")
                continue
            trig = fm.get("trigger")
            if trig not in VALID_TRIGGERS:
                errors.append(f"{rf.relative_to(root)}: invalid trigger '{trig}' (must be one of {sorted(VALID_TRIGGERS)}).")
            if trig == "model_decision" and not fm.get("description"):
                errors.append(f"{rf.relative_to(root)}: model_decision trigger requires description.")
            if trig == "glob" and not (fm.get("globs") or fm.get("glob")):
                errors.append(f"{rf.relative_to(root)}: glob trigger requires globs.")

    # Skills
    skills_dir = root / ".agents" / "skills"
    if skills_dir.is_dir():
        for sdir in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
            stats["skills"] += 1
            sm = sdir / "SKILL.md"
            if not sm.exists():
                errors.append(f"{sdir.relative_to(root)}: missing SKILL.md.")
                continue
            raw = sm.read_text(encoding="utf-8")
            line_count = len(raw.splitlines())
            if line_count > MAX_SKILL_LINES:
                errors.append(f"{sm.relative_to(root)}: {line_count} lines exceeds recommended max {MAX_SKILL_LINES}.")
            fm, body, err = _split_frontmatter(raw)
            if err or fm is None:
                errors.append(f"{sm.relative_to(root)}: {err}")
                continue
            name = str(fm.get("name", ""))
            if name != sdir.name:
                errors.append(f"{sm.relative_to(root)}: name '{name}' does not match directory '{sdir.name}'.")
            if not (1 <= len(name) <= 64) or "--" in name or not SKILL_NAME_RE.match(name):
                errors.append(f"{sm.relative_to(root)}: invalid skill name '{name}'.")
            desc = str(fm.get("description", "")).strip()
            if not desc or len(desc) > MAX_DESC_CHARS:
                errors.append(f"{sm.relative_to(root)}: description must be 1..{MAX_DESC_CHARS} chars (got {len(desc)}).")
            # Check relative local links exist and stay shallow
            for target in MD_LINK_RE.findall(body):
                if target.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                resolved = (sdir / target).resolve()
                if not resolved.exists():
                    errors.append(f"{sm.relative_to(root)}: broken link '{target}'.")

    # Custom subagents
    allowed_runtime_tools = {
        "view_file",
        "write_to_file",
        "replace_file_content",
        "run_command",
        "send_message",
        "manage_task",
        "invoke_subagent",
        "define_subagent",
        "manage_subagents",
        "google_search",
        "ask_question",
    }
    deprecated_or_invalid = {"read_file", "write_file", "edit_file"}
    agents_dir = root / ".agents" / "agents"
    if agents_dir.is_dir():
        for af in sorted(agents_dir.glob("*.md")):
            stats["agents"] += 1
            fm, _, err = _split_frontmatter(af.read_text(encoding="utf-8"))
            if err or fm is None:
                errors.append(f"{af.relative_to(root)}: {err}")
                continue
            for req in ("name", "description"):
                if not fm.get(req):
                    errors.append(f"{af.relative_to(root)}: missing required field '{req}'.")
            if fm.get("model") and fm["model"] not in ("inherit", "flash", "pro"):
                errors.append(f"{af.relative_to(root)}: invalid model '{fm['model']}'.")
            for tname in fm.get("tools", []) or []:
                if tname in deprecated_or_invalid or tname not in allowed_runtime_tools:
                    errors.append(
                        f"{af.relative_to(root)}: unmapped/unsupported tool '{tname}' "
                        f"(use runtime names such as view_file, write_to_file, replace_file_content)."
                    )
            for skill_ref in fm.get("skills", []) or []:
                if skill_ref.startswith("//"):
                    spath = root / skill_ref[2:]
                    if not spath.exists():
                        errors.append(f"{af.relative_to(root)}: missing skill path '{skill_ref}'.")

    # Hooks
    hooks_path = root / ".agents" / "hooks.json"
    if hooks_path.exists():
        try:
            hooks = json.loads(hooks_path.read_text(encoding="utf-8"))
            valid_events = {"SessionStart", "PreToolUse", "PostToolUse", "PreInvocation", "PostInvocation", "Stop"}
            for hname, cfg in hooks.items():
                stats["hooks"] += 1
                for k in cfg.keys():
                    if k != "enabled" and k not in valid_events:
                        errors.append(f"hooks.json[{hname}]: unsupported event '{k}'.")
        except json.JSONDecodeError as exc:
            errors.append(f"hooks.json invalid JSON: {exc}")

    return {"status": "PASS" if not errors else "FAIL", "stats": stats, "errors": errors}
