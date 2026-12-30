"""Editable AutoCAD DXF exporter using ezdxf (millimeters, audited output).

Note: ezdxf exports DXF only. Native DWG requires AutoCAD or an external
dedicated converter (not bundled in ARCHI_AI).
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Any

import ezdxf
from ezdxf import units
from ezdxf.enums import TextEntityAlignment

from .models import ValidationReport, mm2_to_m2
from .validator import _make_polygon, _opening_segment_and_swing, _wall_unit_vectors

LAYERS: dict[str, dict[str, Any]] = {
    "A-SITE": {"color": 8, "linetype": "DASHED", "lineweight": 35},
    "A-SETBACK": {"color": 5, "linetype": "DASHED", "lineweight": 18},
    "A-WALL-EXT": {"color": 7, "linetype": "CONTINUOUS", "lineweight": 50},
    "A-WALL-LOAD": {"color": 1, "linetype": "CONTINUOUS", "lineweight": 50},
    "A-WALL-INT": {"color": 7, "linetype": "CONTINUOUS", "lineweight": 30},
    "A-DOOR": {"color": 30, "linetype": "CONTINUOUS", "lineweight": 20},
    "A-WINDOW": {"color": 4, "linetype": "CONTINUOUS", "lineweight": 20},
    "A-ROOM-AREA": {"color": 3, "linetype": "CONTINUOUS", "lineweight": 13},
    "A-FURN": {"color": 8, "linetype": "CONTINUOUS", "lineweight": 15},
    "A-STAIR": {"color": 6, "linetype": "CONTINUOUS", "lineweight": 25},
    "A-DIM": {"color": 2, "linetype": "CONTINUOUS", "lineweight": 13},
    "A-ANNO-TEXT": {"color": 7, "linetype": "CONTINUOUS", "lineweight": 18},
    "A-NORTH": {"color": 7, "linetype": "CONTINUOUS", "lineweight": 25},
    "A-DRAFT-WARN": {"color": 1, "linetype": "CONTINUOUS", "lineweight": 35},
}


def _ensure_blocks(doc: ezdxf.document.Drawing) -> None:
    if "DOOR_LEAF_UNIT" not in doc.blocks:
        blk = doc.blocks.new(name="DOOR_LEAF_UNIT")
        blk.add_line((0, 0), (1, 0), dxfattribs={"layer": "A-DOOR"})
        blk.add_arc((0, 0), radius=1, start_angle=0, end_angle=90, dxfattribs={"layer": "A-DOOR"})
    if "WINDOW_UNIT" not in doc.blocks:
        blk = doc.blocks.new(name="WINDOW_UNIT")
        blk.add_line((0, -0.5), (1, -0.5), dxfattribs={"layer": "A-WINDOW"})
        blk.add_line((0, 0), (1, 0), dxfattribs={"layer": "A-WINDOW"})
        blk.add_line((0, 0.5), (1, 0.5), dxfattribs={"layer": "A-WINDOW"})
    if "SLIDING_DOOR_UNIT" not in doc.blocks:
        blk = doc.blocks.new(name="SLIDING_DOOR_UNIT")
        blk.add_line((0, -0.5), (1, -0.5), dxfattribs={"layer": "A-DOOR", "linetype": "DASHED"})
        blk.add_line((0, 0.5), (1, 0.5), dxfattribs={"layer": "A-DOOR", "linetype": "DASHED"})
        blk.add_line((0, -0.18), (0.55, -0.18), dxfattribs={"layer": "A-DOOR"})
        blk.add_line((0.45, 0.18), (1, 0.18), dxfattribs={"layer": "A-DOOR"})


def export_plan_dxf(
    plan: dict[str, Any],
    output_path: Path,
    level_id: str | None = None,
    report: ValidationReport | None = None,
    draft_watermark: bool = False,
) -> dict[str, Any]:
    """Export one plan level to an R2018 DXF file in integer millimeters and audit it."""
    levels = plan["levels"]
    target_level = (
        sorted(levels, key=lambda l: l["index"])[0]
        if level_id is None
        else next((l for l in levels if l["id"] == level_id), levels[0])
    )
    lvl_id = target_level["id"]

    doc = ezdxf.new(dxfversion="R2018", setup=True)
    doc.units = units.MM
    doc.header["$INSUNITS"] = 4  # millimeters
    doc.header["$MEASUREMENT"] = 1  # metric

    if "DASHED" not in doc.linetypes:
        doc.linetypes.add("DASHED", pattern=[0.6, 0.4, -0.2])
    if "ARCHI_TXT" not in doc.styles:
        doc.styles.add("ARCHI_TXT", font="arial.ttf")

    for name, props in LAYERS.items():
        if name not in doc.layers:
            doc.layers.add(
                name=name,
                color=props["color"],
                linetype=props["linetype"],
                lineweight=props["lineweight"],
            )

    _ensure_blocks(doc)
    msp = doc.modelspace()

    # Site & buildable envelope
    site_pts = [(p[0], p[1]) for p in plan["site"]["boundary_mm"]]
    msp.add_lwpolyline(site_pts, close=True, dxfattribs={"layer": "A-SITE"})
    if plan["site"].get("buildable_envelope_mm"):
        env_pts = [(p[0], p[1]) for p in plan["site"]["buildable_envelope_mm"]]
        msp.add_lwpolyline(env_pts, close=True, dxfattribs={"layer": "A-SETBACK"})

    # Rooms & net area annotations
    room_polys = {}
    for rm in plan["rooms"]:
        if rm["level_id"] != lvl_id:
            continue
        pts = [(p[0], p[1]) for p in rm["polygon_mm"]]
        msp.add_lwpolyline(pts, close=True, dxfattribs={"layer": "A-ROOM-AREA"})
        poly, _ = _make_polygon(rm["polygon_mm"])
        if poly is not None:
            room_polys[rm["id"]] = poly
            c = poly.centroid
            label = f"{rm['name']} ({mm2_to_m2(poly.area):.2f} m2)"
            msp.add_text(
                label,
                height=180,
                dxfattribs={"layer": "A-ANNO-TEXT", "style": "ARCHI_TXT"},
            ).set_placement((c.x, c.y), align=TextEntityAlignment.MIDDLE_CENTER)

    # Walls as thick closed rectangular polylines
    lvl_walls = {w["id"]: w for w in plan["walls"] if w["level_id"] == lvl_id}
    for w in lvl_walls.values():
        (_, _), (nx, ny), length = _wall_unit_vectors(w)
        if length == 0:
            continue
        ht = w["thickness_mm"] / 2.0
        sx, sy = w["start_mm"]
        ex, ey = w["end_mm"]
        corners = [
            (sx + nx * ht, sy + ny * ht),
            (ex + nx * ht, ey + ny * ht),
            (ex - nx * ht, ey - ny * ht),
            (sx - nx * ht, sy - ny * ht),
        ]
        if w["wall_type"] in ("exterior", "retaining"):
            layer = "A-WALL-EXT"
        elif w["wall_type"] in ("load_bearing", "shear"):
            layer = "A-WALL-LOAD"
        else:
            layer = "A-WALL-INT"
        msp.add_lwpolyline(corners, close=True, dxfattribs={"layer": layer})

    # Openings using reusable DXF blocks (BUG-005 fix: honor hinge_side, inner face offset, double & sliding doors)
    for op in plan["openings"]:
        if op["level_id"] != lvl_id or op["wall_id"] not in lvl_walls:
            continue
        wall = lvl_walls[op["wall_id"]]
        (tx, ty), (nx, ny), length = _wall_unit_vectors(wall)
        if length == 0:
            continue
        ang_deg = math.degrees(math.atan2(ty, tx))
        seg, sw_poly, side_sign = _opening_segment_and_swing(op, wall, room_polys)
        _ = sw_poly
        p0, p1 = list(seg.coords)[0], list(seg.coords)[-1]
        width = float(op["width_mm"])
        half_t = float(wall["thickness_mm"]) / 2.0
        ss = 1.0 if (side_sign or 1) >= 0 else -1.0
        face_off_x, face_off_y = nx * ss * half_t, ny * ss * half_t
        if op["kind"] == "window":
            msp.add_blockref(
                "WINDOW_UNIT",
                insert=p0,
                dxfattribs={
                    "layer": "A-WINDOW",
                    "xscale": width,
                    "yscale": float(wall["thickness_mm"]),
                    "rotation": ang_deg,
                },
            )
        elif op["kind"] == "sliding_door":
            msp.add_blockref(
                "SLIDING_DOOR_UNIT",
                insert=p0,
                dxfattribs={
                    "layer": "A-DOOR",
                    "xscale": width,
                    "yscale": float(wall["thickness_mm"]),
                    "rotation": ang_deg,
                },
            )
        elif op["kind"] in ("door", "double_door"):
            hinge_side = (op.get("swing") or {}).get("hinge_side", "start")
            if hinge_side == "double" or op["kind"] == "double_door" and hinge_side not in ("start", "end"):
                half_w = width / 2.0
                msp.add_blockref(
                    "DOOR_LEAF_UNIT",
                    insert=(p0[0] + face_off_x, p0[1] + face_off_y),
                    dxfattribs={
                        "layer": "A-DOOR",
                        "xscale": half_w,
                        "yscale": half_w * ss,
                        "rotation": ang_deg,
                    },
                )
                msp.add_blockref(
                    "DOOR_LEAF_UNIT",
                    insert=(p1[0] + face_off_x, p1[1] + face_off_y),
                    dxfattribs={
                        "layer": "A-DOOR",
                        "xscale": -half_w,
                        "yscale": half_w * ss,
                        "rotation": ang_deg,
                    },
                )
            elif hinge_side == "end":
                msp.add_blockref(
                    "DOOR_LEAF_UNIT",
                    insert=(p1[0] + face_off_x, p1[1] + face_off_y),
                    dxfattribs={
                        "layer": "A-DOOR",
                        "xscale": -width,
                        "yscale": width * ss,
                        "rotation": ang_deg,
                    },
                )
            else:
                msp.add_blockref(
                    "DOOR_LEAF_UNIT",
                    insert=(p0[0] + face_off_x, p0[1] + face_off_y),
                    dxfattribs={
                        "layer": "A-DOOR",
                        "xscale": width,
                        "yscale": width * ss,
                        "rotation": ang_deg,
                    },
                )
        elif op["kind"] == "archway":
            msp.add_line(p0, p1, dxfattribs={"layer": "A-DOOR", "linetype": "DASHED"})
        else:
            msp.add_line(p0, p1, dxfattribs={"layer": "A-DOOR"})

    # Objects / furniture
    for obj in plan["objects"]:
        if obj["level_id"] != lvl_id:
            continue
        msp.add_lwpolyline([(p[0], p[1]) for p in obj["polygon_mm"]], close=True, dxfattribs={"layer": "A-FURN"})

    # Stairs
    for st in plan.get("stairs", []):
        if st["from_level_id"] != lvl_id and st["to_level_id"] != lvl_id:
            continue
        msp.add_lwpolyline([(p[0], p[1]) for p in st["polygon_mm"]], close=True, dxfattribs={"layer": "A-STAIR"})

    # Overall dimensions
    sxs = [p[0] for p in site_pts]
    sys_ = [p[1] for p in site_pts]
    min_x, max_x = min(sxs), max(sxs)
    min_y, max_y = min(sys_), max(sys_)

    dim_h = msp.add_linear_dim(
        base=(min_x, min_y - 1200),
        p1=(min_x, min_y),
        p2=(max_x, min_y),
        angle=0,
        dimstyle="EZDXF",
        dxfattribs={"layer": "A-DIM"},
    )
    dim_h.render()

    dim_v = msp.add_linear_dim(
        base=(min_x - 1200, min_y),
        p1=(min_x, min_y),
        p2=(min_x, max_y),
        angle=90,
        dimstyle="EZDXF",
        dxfattribs={"layer": "A-DIM"},
    )
    dim_v.render()

    # Custom plan dimensions
    for dim in plan.get("dimensions", []):
        if dim["level_id"] != lvl_id:
            continue
        p1 = tuple(dim["start_mm"])
        p2 = tuple(dim["end_mm"])
        ang = math.degrees(math.atan2(p2[1] - p1[1], p2[0] - p1[0]))
        d = msp.add_aligned_dim(
            p1=p1,
            p2=p2,
            distance=float(dim["offset_mm"]),
            dimstyle="EZDXF",
            dxfattribs={"layer": "A-DIM"},
        )
        _ = ang
        d.render()

    # North indicator & title note
    nx_pos, ny_pos = max_x + 1200, max_y - 800
    msp.add_circle((nx_pos, ny_pos), radius=450, dxfattribs={"layer": "A-NORTH"})
    msp.add_line((nx_pos, ny_pos - 300), (nx_pos, ny_pos + 400), dxfattribs={"layer": "A-NORTH"})
    msp.add_text("N", height=260, dxfattribs={"layer": "A-NORTH", "style": "ARCHI_TXT"}).set_placement(
        (nx_pos, ny_pos + 620), align=TextEntityAlignment.MIDDLE_CENTER
    )

    status_label = report.overall_status.value if report else "UNVALIDATED"
    safe_proj = plan["project"]["name"].replace("\u2014", "-").replace("\u2013", "-")
    safe_lvl = target_level["name"].replace("\u2014", "-").replace("\u2013", "-")
    title_text = (
        f"ARCHI_AI | {safe_proj} | {safe_lvl} | "
        f"Units: mm | Status: {status_label} | DXF only (native DWG requires AutoCAD/ODA converter)"
    )
    msp.add_text(title_text, height=220, dxfattribs={"layer": "A-ANNO-TEXT", "style": "ARCHI_TXT"}).set_placement(
        (min_x, min_y - 2200), align=TextEntityAlignment.LEFT
    )

    if draft_watermark:
        msp.add_text(
            "DRAFT - UNVALIDATED GEOMETRY - DO NOT ISSUE FOR CONSTRUCTION",
            height=380,
            dxfattribs={"layer": "A-DRAFT-WARN", "style": "ARCHI_TXT"},
        ).set_placement(((min_x + max_x) / 2, (min_y + max_y) / 2), align=TextEntityAlignment.MIDDLE_CENTER)

    # Structural DXF audit before saving
    auditor = doc.audit()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.saveas(str(output_path))

    return {
        "dxf_path": str(output_path),
        "level_id": lvl_id,
        "dxf_version": doc.dxfversion,
        "units": "mm ($INSUNITS=4)",
        "layers_count": len(doc.layers),
        "entity_count": len(msp),
        "audit_errors": len(auditor.errors),
        "audit_fixes": len(auditor.fixes),
        "error_messages": [str(e) for e in auditor.errors],
        "draft_watermark": draft_watermark,
        "native_dwg_supported": False,
    }
