"""Lightweight static checks for the isolated integrations/dwg-mcp/ adapter."""
from __future__ import annotations

import json
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
DWG_MCP_DIR = REPO_ROOT / "integrations" / "dwg-mcp"


def _parse_frontmatter(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    assert text.startswith("---\n"), f"{path} missing YAML frontmatter opener"
    parts = text.split("---\n", 2)
    assert len(parts) == 3, f"{path} missing YAML frontmatter closer"
    meta = yaml.safe_load(parts[1])
    assert isinstance(meta, dict), f"{path} frontmatter must parse as dict"
    return meta, parts[2]


def test_mcp_config_matches_antigravity_stdio_schema() -> None:
    cfg_path = DWG_MCP_DIR / "configuration" / "mcp-config.json"
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    assert set(cfg.keys()) == {"mcpServers"}
    assert "dwg-mcp" in cfg["mcpServers"]
    entry = cfg["mcpServers"]["dwg-mcp"]
    assert set(entry.keys()).issubset({"command", "args", "env"})
    assert isinstance(entry["command"], str) and entry["command"]
    assert isinstance(entry["args"], list)
    assert "@dmytro-prototypes/dwg-mcp-server@0.2.6" in entry["args"]
    env = entry["env"]
    assert "DWG_MCP_ALLOWED_ROOTS" in env
    allowed = env["DWG_MCP_ALLOWED_ROOTS"]
    assert allowed not in ("/", "/home", "~", "")
    assert "REPLACE/WITH/ABSOLUTE/PATH" in allowed


def test_isolated_dwg_mcp_skills_have_valid_frontmatter() -> None:
    expected = ("dwg-inspection", "cad-geometry-analysis", "existing-plan-audit")
    for skill_name in expected:
        skill_md = DWG_MCP_DIR / "skills" / skill_name / "SKILL.md"
        assert skill_md.is_file(), f"Missing {skill_md}"
        meta, body = _parse_frontmatter(skill_md)
        assert meta.get("name") == skill_name
        desc = meta.get("description", "")
        assert isinstance(desc, str) and 20 < len(desc) <= 1024
        assert len(skill_md.read_text(encoding="utf-8").splitlines()) < 500
        assert "NOT_CHECKED" in body
        assert "AC1015" in body or "dwg-inspection" in body


def test_v10_core_skills_and_gpl_separation_preserved() -> None:
    core_skills = sorted(p.name for p in (REPO_ROOT / ".agents" / "skills").iterdir() if p.is_dir())
    assert core_skills == [
        "arch-brief-program",
        "architectural-site-analysis",
        "cad-dxf-export",
        "floorplan-code-validator",
        "floorplan-zoning-solver",
    ]
    # Ensure no upstream .dwg fixtures or GPL binaries leaked into Archi_ai
    leaked_dwgs = list(DWG_MCP_DIR.rglob("*.dwg"))
    leaked_bins = [p for p in DWG_MCP_DIR.rglob("*") if p.name in ("dwg-mcp-server", "dwg-worker", "libredwg.so")]
    assert leaked_dwgs == []
    assert leaked_bins == []
