"""Tests for ARCHI_AI Skills Distribution v1.0: Agent Skills metadata, stdio MCP server, and confinement."""

from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys

import yaml

ROOT = Path(__file__).resolve().parents[1]


def _parse_frontmatter(path: Path) -> tuple[dict, str]:
    raw = path.read_text(encoding="utf-8")
    assert raw.startswith("---\n")
    fm_raw, body = raw[4:].split("\n---\n", 1)
    return yaml.safe_load(fm_raw), body


def test_core_skills_meet_open_agent_skills_distribution_metadata() -> None:
    expected = (
        "arch-brief-program",
        "architectural-site-analysis",
        "cad-dxf-export",
        "floorplan-code-validator",
        "floorplan-zoning-solver",
    )
    for name in expected:
        skill_md = ROOT / ".agents" / "skills" / name / "SKILL.md"
        fm, body = _parse_frontmatter(skill_md)
        assert fm["name"] == name
        assert fm.get("license") == "MIT"
        assert isinstance(fm.get("description"), str) and 20 < len(fm["description"]) <= 1024
        assert isinstance(fm.get("compatibility"), str) and fm["compatibility"].strip()
        meta = fm.get("metadata") or {}
        assert meta.get("author") == "abed122285"
        assert meta.get("version") == "1.0.0"
        assert meta.get("category") == "architecture"
        assert meta.get("project") == "ARCHI_AI"
        assert "## Standalone Usage Tiers" in body
        assert len(skill_md.read_text(encoding="utf-8").splitlines()) < 500


def test_mcp_server_config_schema_valid() -> None:
    cfg = json.loads((ROOT / "integrations" / "mcp-server" / "mcp-config.json").read_text(encoding="utf-8"))
    assert set(cfg.keys()) == {"mcpServers"}
    entry = cfg["mcpServers"]["archi-ai"]
    assert set(entry.keys()).issubset({"command", "args", "env"})
    assert "archi-mcp" in entry["args"]
    assert "REPLACE/WITH/ABSOLUTE/PATH" in entry["env"]["ARCHI_MCP_ALLOWED_ROOTS"]


def test_archi_mcp_stdio_roundtrip_and_confinement(tmp_path: Path) -> None:
    env = os.environ.copy()
    env["ARCHI_MCP_ALLOWED_ROOTS"] = str(tmp_path)
    proc = subprocess.Popen(
        [sys.executable, "-m", "archi_ai.mcp_server"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=env,
        text=True,
        bufsize=1,
    )
    rid = 0

    def rpc(method: str, params: dict | None = None) -> dict:
        nonlocal rid
        rid += 1
        msg: dict = {"jsonrpc": "2.0", "id": rid, "method": method}
        if params is not None:
            msg["params"] = params
        assert proc.stdin is not None and proc.stdout is not None
        proc.stdin.write(json.dumps(msg) + "\n")
        proc.stdin.flush()
        return json.loads(proc.stdout.readline())

    try:
        init = rpc("initialize", {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "pytest", "version": "1.0"}})
        assert init["result"]["protocolVersion"] == "2024-11-05"
        assert init["result"]["serverInfo"]["name"] == "archi-ai-mcp"

        tools = [t["name"] for t in rpc("tools/list")["result"]["tools"]]
        assert tools == [
            "archi.analyze_site",
            "archi.solve_floorplan",
            "archi.validate_plan",
            "archi.render_svg",
            "archi.export_dxf",
        ]

        # Copy example files into allowed root
        sc01 = json.loads((ROOT / "examples" / "01_rectangular_plot.plan.json").read_text(encoding="utf-8"))
        sc05 = json.loads((ROOT / "examples" / "05_deliberate_errors.plan.json").read_text(encoding="utf-8"))
        sc01_path = tmp_path / "sc01.plan.json"
        sc01_path.write_text(json.dumps(sc01), encoding="utf-8")

        site_res = rpc("tools/call", {"name": "archi.analyze_site", "arguments": {"input_path": str(sc01_path)}})["result"]
        assert site_res["isError"] is False
        assert site_res["structuredContent"]["parcel_area_m2"] > 0

        # Traversal outside ARCHI_MCP_ALLOWED_ROOTS must be rejected
        esc = rpc("tools/call", {"name": "archi.validate_plan", "arguments": {"plan_path": str(ROOT / "examples" / "01_rectangular_plot.plan.json")}})["result"]
        assert esc["isError"] is True
        assert "ARCHI_MCP_ALLOWED_ROOTS" in esc["content"][0]["text"]

        # CP-SAT zoning solve
        solved = rpc(
            "tools/call",
            {
                "name": "archi.solve_floorplan",
                "arguments": {
                    "envelope_width_mm": 10000,
                    "envelope_depth_mm": 8000,
                    "rooms": [
                        {"id": "rm_a", "min_width_mm": 3000, "min_area_m2": 12.0, "prefer_edge": "south"},
                        {"id": "rm_b", "min_width_mm": 3000, "min_area_m2": 12.0, "prefer_edge": "north"},
                    ],
                    "adjacencies": [["rm_a", "rm_b"]],
                },
            },
        )["result"]
        assert solved["isError"] is False
        assert solved["structuredContent"]["status"] in ("OPTIMAL", "FEASIBLE")

        # Validate failing plan inline
        val_fail = rpc("tools/call", {"name": "archi.validate_plan", "arguments": {"plan": sc05}})["result"]
        assert val_fail["structuredContent"]["overall_status"] == "FAIL"

        # DXF export blocks FAIL plan unless force_draft=true
        blocked = rpc(
            "tools/call",
            {"name": "archi.export_dxf", "arguments": {"plan": sc05, "output_path": str(tmp_path / "blocked.dxf")}},
        )["result"]
        assert blocked["isError"] is True
        assert blocked["structuredContent"]["status"] == "BLOCKED"
        assert not (tmp_path / "blocked.dxf").exists()

        # DXF export succeeds on valid plan
        out_dxf = tmp_path / "ok.dxf"
        exported = rpc(
            "tools/call",
            {"name": "archi.export_dxf", "arguments": {"plan_path": str(sc01_path), "output_path": str(out_dxf)}},
        )["result"]
        assert exported["isError"] is False
        assert exported["structuredContent"]["audit_errors"] == 0
        assert exported["structuredContent"]["native_dwg_supported"] is False
        assert out_dxf.exists()

        # SVG render inline returns XML
        svg_res = rpc("tools/call", {"name": "archi.render_svg", "arguments": {"plan_path": str(sc01_path)}})["result"]
        assert svg_res["isError"] is False
        assert svg_res["structuredContent"]["svg"].startswith("<svg ")
    finally:
        if proc.stdin and not proc.stdin.closed:
            proc.stdin.close()
        proc.wait(timeout=5)
