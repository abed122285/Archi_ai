#!/usr/bin/env python3
"""Independent structural DXF inspector comparing exported DXF against source .plan.json."""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path

import ezdxf


def inspect_dxf(dxf_path: Path, plan_path: Path, level_id: str) -> dict:
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    doc = ezdxf.readfile(str(dxf_path))
    auditor = doc.audit()
    msp = doc.modelspace()

    entity_types = Counter(e.dxftype() for e in msp)
    by_layer = Counter(e.dxf.layer for e in msp)
    inserts = [
        {"name": e.dxf.name, "layer": e.dxf.layer, "insert": [round(e.dxf.insert.x, 1), round(e.dxf.insert.y, 1)], "xscale": round(e.dxf.xscale, 1), "yscale": round(e.dxf.yscale, 1)}
        for e in msp.query("INSERT")
    ]
    texts = [
        {"layer": e.dxf.layer, "text": e.dxf.text, "height": round(e.dxf.height, 1), "non_ascii": any(ord(ch) > 127 for ch in e.dxf.text)}
        for e in msp.query("TEXT")
    ]
    dims = [
        {"layer": e.dxf.layer, "actual_measurement": round(float(e.get_measurement()), 1)}
        for e in msp.query("DIMENSION")
    ]

    # Compare site bounding coordinates
    site_pts = plan["site"]["boundary_mm"]
    exp_w = max(p[0] for p in site_pts) - min(p[0] for p in site_pts)
    exp_h = max(p[1] for p in site_pts) - min(p[1] for p in site_pts)
    site_lines = list(msp.query('LWPOLYLINE[layer=="A-SITE"]'))
    dxf_site_bbox = None
    if site_lines:
        pts = list(site_lines[0].get_points("xy"))
        dxf_site_bbox = {
            "width_mm": round(max(p[0] for p in pts) - min(p[0] for p in pts), 1),
            "height_mm": round(max(p[1] for p in pts) - min(p[1] for p in pts), 1),
        }

    # Count openings/walls/rooms in plan for this level
    expected_rooms = sum(1 for r in plan["rooms"] if r["level_id"] == level_id)
    expected_walls = sum(1 for w in plan["walls"] if w["level_id"] == level_id)
    expected_blocks = sum(
        1
        for o in plan["openings"]
        if o["level_id"] == level_id and o["kind"] in ("window", "door", "double_door")
    )
    expected_furn = sum(1 for f in plan["objects"] if f["level_id"] == level_id)

    non_ascii_texts = [t["text"] for t in texts if t["non_ascii"]]
    font_warning = None
    if non_ascii_texts:
        font_warning = (
            f"Found {len(non_ascii_texts)} TEXT entities containing non-ASCII characters (e.g., 'm²' or Arabic). "
            "Classic SHX 'txt' font may render glyphs as '?' in some AutoCAD installs; verify in AutoCAD or switch to TrueType (e.g., Arial/DejaVu)."
        )

    return {
        "dxf_path": str(dxf_path),
        "level_id": level_id,
        "dxf_version": doc.dxfversion,
        "insunits": doc.header.get("$INSUNITS"),
        "measurement": doc.header.get("$MEASUREMENT"),
        "audit_errors": len(auditor.errors),
        "audit_fixes": len(auditor.fixes),
        "layers_defined": sorted(l.dxf.name for l in doc.layers),
        "entity_counts_by_type": dict(entity_types),
        "entity_counts_by_layer": dict(by_layer),
        "parity_check": {
            "site_width_expected_mm": exp_w,
            "site_height_expected_mm": exp_h,
            "site_bbox_in_dxf": dxf_site_bbox,
            "rooms_in_plan": expected_rooms,
            "room_polylines_in_dxf": by_layer.get("A-ROOM-AREA", 0),
            "walls_in_plan": expected_walls,
            "wall_polylines_in_dxf": by_layer.get("A-WALL-EXT", 0) + by_layer.get("A-WALL-LOAD", 0) + by_layer.get("A-WALL-INT", 0),
            "door_window_blocks_expected": expected_blocks,
            "block_inserts_in_dxf": len(inserts),
            "furniture_in_plan": expected_furn,
            "furniture_polylines_in_dxf": by_layer.get("A-FURN", 0),
        },
        "dimensions": dims,
        "text_count": len(texts),
        "non_ascii_text_count": len(non_ascii_texts),
        "font_warning": font_warning,
        "block_inserts_sample": inserts[:8],
        "autocad_gui_visual_check": "NOT_CHECKED (AutoCAD desktop not installed on remote Linux VM)",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dxf", required=True)
    parser.add_argument("--plan", required=True)
    parser.add_argument("--level", required=True)
    parser.add_argument("--output", "-o")
    args = parser.parse_args()
    res = inspect_dxf(Path(args.dxf), Path(args.plan), args.level)
    txt = json.dumps(res, indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(txt + "\n", encoding="utf-8")
    else:
        print(txt)
    return 0 if res["audit_errors"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
