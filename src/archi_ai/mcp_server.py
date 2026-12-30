"""Zero-extra-dependency MCP stdio server for ARCHI_AI (JSON-RPC 2.0, protocol 2024-11-05).

Exposes five deterministic architectural tools:
  - archi.analyze_site
  - archi.solve_floorplan
  - archi.validate_plan
  - archi.render_svg
  - archi.export_dxf

Optionally confines file reads/writes to semicolon-separated directories in
ARCHI_MCP_ALLOWED_ROOTS. Never overwrites source drawings or fakes PASS status.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import sys
from typing import Any

from .dxf_export import export_plan_dxf
from .rulepacks import load_json
from .site_analysis import analyze_site
from .solver import RoomSpec, solve_rectangular_zoning
from .svg_renderer import render_plan_svg, write_plan_svg
from .validator import PlanValidator

SERVER_NAME = "archi-ai-mcp"
SERVER_VERSION = "1.3.0"
PROTOCOL_VERSION = "2024-11-05"

TOOLS: list[dict[str, Any]] = [
    {
        "name": "archi.analyze_site",
        "description": "Compute deterministic parcel area, perimeter, edge bearings (mm), and explicit missing-data gaps (POS/PDAU, topo, climate). Never invents setbacks.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "site_data": {"type": "object", "description": "Inline site object or full .plan.json fragment."},
                "input_path": {"type": "string", "description": "Path to site JSON or .plan.json (confined if ARCHI_MCP_ALLOWED_ROOTS is set)."},
            },
            "additionalProperties": False,
        },
        "annotations": {"readOnlyHint": True},
    },
    {
        "name": "archi.solve_floorplan",
        "description": "Solve integer-mm rectangular room zoning inside an envelope using OR-Tools CP-SAT hard constraints first, then soft adjacency/frontage preferences.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "envelope_width_mm": {"type": "integer", "minimum": 100},
                "envelope_depth_mm": {"type": "integer", "minimum": 100},
                "rooms": {
                    "type": "array",
                    "minItems": 1,
                    "items": {
                        "type": "object",
                        "properties": {
                            "id": {"type": "string"},
                            "name": {"type": "string"},
                            "zone": {"type": "string"},
                            "min_width_mm": {"type": "integer", "minimum": 100},
                            "min_area_m2": {"type": "number", "minimum": 0.1},
                            "max_aspect_ratio": {"type": "number"},
                            "prefer_edge": {"type": ["string", "null"]},
                        },
                        "required": ["id", "min_width_mm", "min_area_m2"],
                    },
                },
                "adjacencies": {
                    "type": "array",
                    "items": {"type": "array", "items": {"type": "string"}, "minItems": 2, "maxItems": 2},
                },
                "grid_mm": {"type": "integer", "minimum": 10},
                "wall_gap_mm": {"type": "integer", "minimum": 0},
                "time_limit_s": {"type": "number", "minimum": 0.1, "maximum": 30.0},
            },
            "required": ["envelope_width_mm", "envelope_depth_mm", "rooms"],
            "additionalProperties": False,
        },
        "annotations": {"readOnlyHint": True},
    },
    {
        "name": "archi.validate_plan",
        "description": "Validate an ARCHI_AI .plan.json deterministically (JSON Schema, Shapely polygons, door swings, archway throats, stair landings/windows, load paths, scoped rulepacks).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "plan": {"type": "object", "description": "Inline .plan.json object."},
                "plan_path": {"type": "string", "description": "Path to .plan.json file."},
            },
            "additionalProperties": False,
        },
        "annotations": {"readOnlyHint": True},
    },
    {
        "name": "archi.render_svg",
        "description": "Render one level of a .plan.json into a clean architectural SVG preview with level-scoped validation markers.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "plan": {"type": "object"},
                "plan_path": {"type": "string"},
                "level_id": {"type": "string"},
                "output_path": {"type": "string", "description": "Optional path to save the generated SVG."},
            },
            "additionalProperties": False,
        },
        "annotations": {"readOnlyHint": False},
    },
    {
        "name": "archi.export_dxf",
        "description": "Export a validated .plan.json level to editable AutoCAD DXF R2018 (mm) via ezdxf and run doc.audit(). Blocks FAIL plans unless force_draft=true. Does NOT export native DWG.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "plan": {"type": "object"},
                "plan_path": {"type": "string"},
                "output_path": {"type": "string"},
                "level_id": {"type": "string"},
                "force_draft": {"type": "boolean"},
            },
            "required": ["output_path"],
            "additionalProperties": False,
        },
        "annotations": {"readOnlyHint": False},
    },
]


def _allowed_roots() -> list[Path]:
    raw = os.environ.get("ARCHI_MCP_ALLOWED_ROOTS", "").strip()
    if not raw:
        return []
    return [Path(p).expanduser().resolve() for p in raw.split(";") if p.strip()]


def _resolve_path(path_str: str, *, must_exist: bool) -> Path:
    candidate = Path(path_str).expanduser()
    resolved = candidate.resolve(strict=must_exist) if must_exist else candidate.resolve(strict=False)
    roots = _allowed_roots()
    if roots:
        if not any(resolved == r or r in resolved.parents for r in roots):
            raise ValueError(f"Path '{path_str}' is outside ARCHI_MCP_ALLOWED_ROOTS.")
    return resolved


def _load_plan(args: dict[str, Any]) -> tuple[dict[str, Any], str, Path | None]:
    if "plan" in args and isinstance(args["plan"], dict):
        return args["plan"], "<inline>", None
    if "plan_path" in args and args["plan_path"]:
        p = _resolve_path(str(args["plan_path"]), must_exist=True)
        return load_json(p), str(p), p.parent
    raise ValueError("Provide either 'plan' (object) or 'plan_path' (string).")


def _handle_tool(name: str, args: dict[str, Any]) -> tuple[dict[str, Any], bool]:
    if name == "archi.analyze_site":
        if "site_data" in args and isinstance(args["site_data"], dict):
            data = args["site_data"]
        elif "input_path" in args and args["input_path"]:
            data = load_json(_resolve_path(str(args["input_path"]), must_exist=True))
        else:
            raise ValueError("Provide either 'site_data' or 'input_path'.")
        res = analyze_site(data)
        return res, res.get("status") == "FAIL"

    if name == "archi.solve_floorplan":
        specs = [
            RoomSpec(
                id=r["id"],
                name=r.get("name", r["id"]),
                zone=r.get("zone", "public"),
                min_width_mm=int(r["min_width_mm"]),
                min_area_m2=float(r["min_area_m2"]),
                max_aspect_ratio=float(r.get("max_aspect_ratio", 2.5)),
                prefer_edge=r.get("prefer_edge"),
            )
            for r in args["rooms"]
        ]
        adjs = [(a[0], a[1]) for a in args.get("adjacencies", [])]
        res = solve_rectangular_zoning(
            envelope_width_mm=int(args["envelope_width_mm"]),
            envelope_depth_mm=int(args["envelope_depth_mm"]),
            room_specs=specs,
            adjacencies=adjs,
            grid_mm=int(args.get("grid_mm", 100)),
            wall_gap_mm=int(args.get("wall_gap_mm", 100)),
            time_limit_s=float(args.get("time_limit_s", 5.0)),
        )
        return res, res.get("status") not in ("OPTIMAL", "FEASIBLE")

    if name == "archi.validate_plan":
        plan, label, pdir = _load_plan(args)
        report = PlanValidator().validate_dict(plan, plan_path=label, plan_dir=pdir)
        return report.to_dict(), False

    if name == "archi.render_svg":
        plan, label, pdir = _load_plan(args)
        report = PlanValidator().validate_dict(plan, plan_path=label, plan_dir=pdir)
        level_id = args.get("level_id")
        if args.get("output_path"):
            out_path = _resolve_path(str(args["output_path"]), must_exist=False)
            write_plan_svg(plan, out_path, level_id=level_id, report=report)
            return {
                "svg_path": str(out_path),
                "level_id": level_id or plan["levels"][0]["id"],
                "validation_status": report.overall_status.value,
                "summary": report.summary,
            }, False
        svg = render_plan_svg(plan, level_id=level_id, report=report)
        return {
            "level_id": level_id or plan["levels"][0]["id"],
            "validation_status": report.overall_status.value,
            "summary": report.summary,
            "svg": svg,
        }, False

    if name == "archi.export_dxf":
        plan, label, pdir = _load_plan(args)
        out_path = _resolve_path(str(args["output_path"]), must_exist=False)
        report = PlanValidator().validate_dict(plan, plan_path=label, plan_dir=pdir)
        force_draft = bool(args.get("force_draft", False))
        if report.summary["FAIL"] > 0 and not force_draft:
            return {
                "status": "BLOCKED",
                "reason": f"Plan has {report.summary['FAIL']} FAIL findings. Pass force_draft=true for watermarked draft DXF.",
                "summary": report.summary,
                "native_dwg_supported": False,
            }, True
        res = export_plan_dxf(
            plan,
            out_path,
            level_id=args.get("level_id"),
            report=report,
            draft_watermark=(report.summary["FAIL"] > 0),
        )
        return res, res["audit_errors"] > 0

    raise ValueError(f"Unknown tool: {name}")


def _send(obj: dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(obj, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main() -> int:
    for line in sys.stdin:
        raw = line.strip()
        if not raw:
            continue
        try:
            msg = json.loads(raw)
        except json.JSONDecodeError as exc:
            _send({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": f"Parse error: {exc}"}})
            continue

        rid = msg.get("id")
        method = msg.get("method", "")
        params = msg.get("params") or {}

        # Notifications have no id
        if rid is None:
            continue

        try:
            if method == "initialize":
                _send({
                    "jsonrpc": "2.0",
                    "id": rid,
                    "result": {
                        "protocolVersion": PROTOCOL_VERSION,
                        "capabilities": {"tools": {"listChanged": False}},
                        "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
                        "instructions": (
                            "Deterministic architectural engine for ARCHI_AI (integer mm). "
                            "Statuses are strictly PASS/FAIL/WARNING/NOT_CHECKED. "
                            "archi.export_dxf writes editable DXF R2018 only (never native DWG)."
                        ),
                    },
                })
            elif method == "ping":
                _send({"jsonrpc": "2.0", "id": rid, "result": {}})
            elif method == "tools/list":
                _send({"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}})
            elif method == "tools/call":
                tname = params.get("name", "")
                targs = params.get("arguments") or {}
                payload, is_err = _handle_tool(tname, targs)
                _send({
                    "jsonrpc": "2.0",
                    "id": rid,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(payload, indent=2, ensure_ascii=False)}],
                        "structuredContent": payload,
                        "isError": is_err,
                    },
                })
            else:
                _send({
                    "jsonrpc": "2.0",
                    "id": rid,
                    "error": {"code": -32601, "message": f"Method not found: {method}"},
                })
        except Exception as exc:  # noqa: BLE001
            _send({
                "jsonrpc": "2.0",
                "id": rid,
                "result": {
                    "content": [{"type": "text", "text": str(exc)}],
                    "isError": True,
                },
            })
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
