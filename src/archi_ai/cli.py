"""Command-line entrypoints for standalone ARCHI_AI package (uvx / pip / scripts)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from .dxf_export import export_plan_dxf
from .rulepacks import load_json
from .site_analysis import analyze_site
from .solver import RoomSpec, solve_rectangular_zoning
from .svg_renderer import write_plan_svg
from .validator import PlanValidator


def validate_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate an ARCHI_AI .plan.json file deterministically (JSON stdout, diagnostics stderr)."
    )
    parser.add_argument("--input", "-i", required=True, help="Path to .plan.json file.")
    parser.add_argument("--output", "-o", help="Optional file path to write JSON report.")
    parser.add_argument(
        "--require-no-unchecked",
        action="store_true",
        help="Exit non-zero if any NOT_CHECKED items remain (strict compliance gate).",
    )
    args = parser.parse_args(argv)

    plan_path = Path(args.input)
    if not plan_path.exists():
        print(f"Error: input file not found: {plan_path}", file=sys.stderr)
        return 2

    try:
        report = PlanValidator().validate_file(plan_path)
    except (json.JSONDecodeError, OSError) as exc:
        print(f"Error: failed to read/parse plan JSON: {exc}", file=sys.stderr)
        return 2

    payload = json.dumps(report.to_dict(), indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)

    print(
        f"[validate] {plan_path.name}: overall={report.overall_status.value} "
        f"compliance={report.compliance_status.value} "
        f"FAIL={report.summary['FAIL']} WARN={report.summary['WARNING']} "
        f"NOT_CHECKED={report.summary['NOT_CHECKED']}",
        file=sys.stderr,
    )

    if report.summary["FAIL"] > 0:
        return 1
    if args.require_no_unchecked and report.summary["NOT_CHECKED"] > 0:
        return 1
    return 0


def render_svg_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Render an ARCHI_AI .plan.json level as SVG preview.")
    parser.add_argument("--input", "-i", required=True, help="Path to .plan.json file.")
    parser.add_argument("--output", "-o", required=True, help="Output .svg path.")
    parser.add_argument("--level", help="Optional level_id (defaults to lowest level).")
    args = parser.parse_args(argv)

    plan_path = Path(args.input)
    if not plan_path.exists():
        print(f"Error: input file not found: {plan_path}", file=sys.stderr)
        return 2
    plan = load_json(plan_path)
    report = PlanValidator().validate_dict(plan, plan_path=str(plan_path), plan_dir=plan_path.parent)
    out = write_plan_svg(plan, Path(args.output), level_id=args.level, report=report)
    print(json.dumps({
        "svg_path": str(out),
        "level_id": args.level or plan["levels"][0]["id"],
        "validation_status": report.overall_status.value,
    }, indent=2))
    print(f"[svg] Rendered {out}", file=sys.stderr)
    return 0


def export_dxf_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Export a validated ARCHI_AI .plan.json level to editable DXF R2018 (mm)."
    )
    parser.add_argument("--input", "-i", required=True, help="Path to .plan.json file.")
    parser.add_argument("--output", "-o", required=True, help="Output .dxf path.")
    parser.add_argument("--level", help="Optional level_id (defaults to lowest level).")
    parser.add_argument(
        "--force-draft",
        action="store_true",
        help="Allow draft export even when validation has FAIL findings (adds watermark).",
    )
    args = parser.parse_args(argv)

    plan_path = Path(args.input)
    if not plan_path.exists():
        print(f"Error: input file not found: {plan_path}", file=sys.stderr)
        return 2
    plan = load_json(plan_path)
    report = PlanValidator().validate_dict(plan, plan_path=str(plan_path), plan_dir=plan_path.parent)
    if report.summary["FAIL"] > 0 and not args.force_draft:
        print(json.dumps({
            "status": "BLOCKED",
            "reason": f"Plan has {report.summary['FAIL']} FAIL findings. Pass --force-draft to emit watermarked draft DXF.",
            "summary": report.summary,
        }, indent=2))
        return 1

    res = export_plan_dxf(
        plan,
        Path(args.output),
        level_id=args.level,
        report=report,
        draft_watermark=(report.summary["FAIL"] > 0),
    )
    print(json.dumps(res, indent=2))
    print(f"[dxf] Exported {res['dxf_path']} audit_errors={res['audit_errors']}", file=sys.stderr)
    return 0 if res["audit_errors"] == 0 else 1


def solve_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Solve rectangular room zoning inside an integer-mm envelope via OR-Tools CP-SAT."
    )
    parser.add_argument("--input", "-i", required=True, help="Path to zoning solver input JSON.")
    parser.add_argument("--output", "-o", help="Optional file path to write JSON solution.")
    args = parser.parse_args(argv)

    spec_path = Path(args.input)
    if not spec_path.exists():
        print(f"Error: input file not found: {spec_path}", file=sys.stderr)
        return 2
    raw = load_json(spec_path)
    rooms = [
        RoomSpec(
            id=r["id"],
            name=r.get("name", r["id"]),
            zone=r.get("zone", "public"),
            min_width_mm=int(r["min_width_mm"]),
            min_area_m2=float(r["min_area_m2"]),
            max_aspect_ratio=float(r.get("max_aspect_ratio", 2.5)),
            prefer_edge=r.get("prefer_edge"),
        )
        for r in raw["rooms"]
    ]
    adjs = [(a[0], a[1]) for a in raw.get("adjacencies", [])]
    res = solve_rectangular_zoning(
        envelope_width_mm=int(raw["envelope_width_mm"]),
        envelope_depth_mm=int(raw["envelope_depth_mm"]),
        room_specs=rooms,
        adjacencies=adjs,
        grid_mm=int(raw.get("grid_mm", 100)),
        wall_gap_mm=int(raw.get("wall_gap_mm", 100)),
        time_limit_s=float(raw.get("time_limit_s", 5.0)),
    )
    payload = json.dumps(res, indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)
    print(f"[solve] status={res.get('status')}", file=sys.stderr)
    return 0 if res.get("status") in ("OPTIMAL", "FEASIBLE") else 1


def analyze_site_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Analyze residential parcel geometry (integer mm) and surface explicit site data gaps."
    )
    parser.add_argument("--input", "-i", required=True, help="Path to site or .plan.json file.")
    parser.add_argument("--output", "-o", help="Optional file path to write JSON analysis.")
    args = parser.parse_args(argv)

    in_path = Path(args.input)
    if not in_path.exists():
        print(f"Error: input file not found: {in_path}", file=sys.stderr)
        return 2
    res = analyze_site(load_json(in_path))
    payload = json.dumps(res, indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)
    print(f"[site] status={res.get('status')} gaps={len(res.get('data_gaps', []))}", file=sys.stderr)
    return 0 if res.get("status") != "FAIL" else 1
