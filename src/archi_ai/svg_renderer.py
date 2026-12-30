"""Architectural SVG visual preview renderer (integer mm -> metric scaled SVG)."""

from __future__ import annotations

import html
import math
from pathlib import Path
from typing import Any

from .models import ValidationReport, mm2_to_m2
from .validator import _make_polygon, _opening_segment_and_swing

ZONE_COLORS = {
    "public": "#E3F2FD",
    "semi_public": "#E8F5E9",
    "private": "#FFF3E0",
    "service": "#F3E5F5",
    "circulation": "#ECEFF1",
    "exterior": "#F1F8E9",
}


def render_plan_svg(
    plan: dict[str, Any],
    level_id: str | None = None,
    report: ValidationReport | None = None,
    scale_px_per_m: float = 48.0,
) -> str:
    """Render a single level of an ARCHI_AI plan as a clean architectural SVG."""
    levels = plan["levels"]
    if level_id is None:
        target_level = sorted(levels, key=lambda l: l["index"])[0]
    else:
        target_level = next((l for l in levels if l["id"] == level_id), levels[0])
    lvl_id = target_level["id"]

    site_pts = plan["site"]["boundary_mm"]
    xs = [p[0] for p in site_pts]
    ys = [p[1] for p in site_pts]
    for rm in plan["rooms"]:
        if rm["level_id"] == lvl_id:
            xs.extend(p[0] for p in rm["polygon_mm"])
            ys.extend(p[1] for p in rm["polygon_mm"])

    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)

    margin_mm = 2500.0
    legend_w_px = 260.0
    header_h_px = 70.0
    px_per_mm = scale_px_per_m / 1000.0

    world_w = (max_x - min_x) + 2 * margin_mm
    world_h = (max_y - min_y) + 2 * margin_mm
    draw_w = world_w * px_per_mm
    draw_h = world_h * px_per_mm
    svg_w = int(math.ceil(draw_w + legend_w_px))
    svg_h = int(math.ceil(draw_h + header_h_px + 40))

    def tx(x_mm: float) -> float:
        return (x_mm - min_x + margin_mm) * px_per_mm

    def ty(y_mm: float) -> float:
        return header_h_px + (max_y - y_mm + margin_mm) * px_per_mm

    def poly_points(ring: list[list[int]] | list[tuple[float, float]]) -> str:
        return " ".join(f"{tx(p[0]):.1f},{ty(p[1]):.1f}" for p in ring)

    lines: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{svg_w}" height="{svg_h}" viewBox="0 0 {svg_w} {svg_h}" font-family="DejaVu Sans, Arial, sans-serif">',
        '<rect width="100%" height="100%" fill="#FFFFFF"/>',
    ]

    # Header bar
    proj_name = html.escape(plan["project"]["name"])
    lvl_name = html.escape(target_level["name"])
    status_txt = report.overall_status.value if report else "UNVALIDATED"
    status_col = {
        "PASS": "#2E7D32",
        "FAIL": "#C62828",
        "WARNING": "#EF6C00",
        "NOT_CHECKED": "#1565C0",
    }.get(status_txt, "#616161")

    lines.append(f'<rect x="0" y="0" width="{svg_w}" height="{header_h_px}" fill="#F5F7FA" stroke="#CFD8DC"/>')
    lines.append(f'<text x="20" y="28" font-size="18" font-weight="bold" fill="#263238">{proj_name} — {lvl_name}</text>')
    lines.append(f'<text x="20" y="50" font-size="12" fill="#546E7A">Units: mm (areas in m²) | Elev: {target_level["elevation_mm"]} mm | Clear H: {target_level["clear_height_mm"]} mm | Frame: +X East, +Y North</text>')
    lines.append(f'<rect x="{svg_w - 230}" y="18" width="210" height="32" rx="6" fill="{status_col}"/>')
    lines.append(f'<text x="{svg_w - 125}" y="39" font-size="13" font-weight="bold" fill="#FFFFFF" text-anchor="middle">STATUS: {status_txt}</text>')

    # 1m Reference Grid
    grid_step = 1000
    gx0 = int(math.floor(min_x / grid_step) * grid_step)
    gx1 = int(math.ceil(max_x / grid_step) * grid_step)
    gy0 = int(math.floor(min_y / grid_step) * grid_step)
    gy1 = int(math.ceil(max_y / grid_step) * grid_step)
    for gx in range(gx0, gx1 + 1, grid_step):
        lines.append(f'<line x1="{tx(gx):.1f}" y1="{ty(gy0):.1f}" x2="{tx(gx):.1f}" y2="{ty(gy1):.1f}" stroke="#ECEFF1" stroke-width="0.7"/>')
    for gy in range(gy0, gy1 + 1, grid_step):
        lines.append(f'<line x1="{tx(gx0):.1f}" y1="{ty(gy):.1f}" x2="{tx(gx1):.1f}" y2="{ty(gy):.1f}" stroke="#ECEFF1" stroke-width="0.7"/>')

    # Site boundary & buildable envelope
    lines.append(f'<polygon points="{poly_points(site_pts)}" fill="#FAFAFA" stroke="#455A64" stroke-width="2" stroke-dasharray="10,5"/>')
    if plan["site"].get("buildable_envelope_mm"):
        lines.append(
            f'<polygon points="{poly_points(plan["site"]["buildable_envelope_mm"])}" '
            'fill="none" stroke="#1976D2" stroke-width="1.3" stroke-dasharray="6,4"/>'
        )

    # Rooms
    room_polys = {}
    for rm in plan["rooms"]:
        if rm["level_id"] != lvl_id:
            continue
        poly, _ = _make_polygon(rm["polygon_mm"])
        if poly is not None:
            room_polys[rm["id"]] = poly
        fill = ZONE_COLORS.get(rm["zone"], "#F5F5F5")
        lines.append(f'<polygon points="{poly_points(rm["polygon_mm"])}" fill="{fill}" stroke="#B0BEC5" stroke-width="0.8"/>')

    # Furniture / objects
    for obj in plan["objects"]:
        if obj["level_id"] != lvl_id:
            continue
        lines.append(
            f'<polygon points="{poly_points(obj["polygon_mm"])}" '
            'fill="#D7CCC8" fill-opacity="0.75" stroke="#5D4037" stroke-width="1"/>'
        )
        cx = sum(p[0] for p in obj["polygon_mm"][:-1]) / max(len(obj["polygon_mm"]) - 1, 1)
        cy = sum(p[1] for p in obj["polygon_mm"][:-1]) / max(len(obj["polygon_mm"]) - 1, 1)
        lbl = html.escape(obj.get("label") or obj["category"])
        lines.append(f'<text x="{tx(cx):.1f}" y="{ty(cy) + 3:.1f}" font-size="8.5" fill="#3E2723" text-anchor="middle">{lbl}</text>')

    # Stairs
    for st in plan.get("stairs", []):
        if st["from_level_id"] != lvl_id and st["to_level_id"] != lvl_id:
            continue
        lines.append(
            f'<polygon points="{poly_points(st["polygon_mm"])}" '
            'fill="#CFD8DC" fill-opacity="0.65" stroke="#37474F" stroke-width="1.2"/>'
        )
        sxs = [p[0] for p in st["polygon_mm"]]
        sys_ = [p[1] for p in st["polygon_mm"]]
        scx = (min(sxs) + max(sxs)) / 2
        scy = min(sys_) + (max(sys_) - min(sys_)) * 0.20
        lines.append(f'<text x="{tx(scx):.1f}" y="{ty(scy):.1f}" font-size="9" fill="#263238" text-anchor="middle">STAIR ({st["risers"]}R)</text>')

    # Walls (closed rectangles matching DXF geometry — avoids square-cap corner ears)
    walls = {w["id"]: w for w in plan["walls"] if w["level_id"] == lvl_id}
    for w in walls.values():
        sx, sy = float(w["start_mm"][0]), float(w["start_mm"][1])
        ex, ey = float(w["end_mm"][0]), float(w["end_mm"][1])
        wlen = math.hypot(ex - sx, ey - sy)
        if wlen == 0:
            continue
        nx, ny = -(ey - sy) / wlen, (ex - sx) / wlen
        ht = float(w["thickness_mm"]) / 2.0
        corners = [
            (sx + nx * ht, sy + ny * ht),
            (ex + nx * ht, ey + ny * ht),
            (ex - nx * ht, ey - ny * ht),
            (sx - nx * ht, sy - ny * ht),
        ]
        col = "#263238" if w["wall_type"] in ("exterior", "load_bearing", "shear", "retaining") else "#546E7A"
        lines.append(f'<polygon points="{poly_points(corners)}" fill="{col}" stroke="{col}" stroke-width="0.4"/>')

    # Openings & door swings
    for op in plan["openings"]:
        if op["level_id"] != lvl_id or op["wall_id"] not in walls:
            continue
        wall = walls[op["wall_id"]]
        seg, sw_poly, _ = _opening_segment_and_swing(op, wall, room_polys)
        (x0, y0), (x1, y1) = list(seg.coords)[0], list(seg.coords)[-1]
        sw_gap = max(2.0, wall["thickness_mm"] * px_per_mm + 0.8)
        lines.append(
            f'<line x1="{tx(x0):.1f}" y1="{ty(y0):.1f}" x2="{tx(x1):.1f}" y2="{ty(y1):.1f}" '
            f'stroke="#FFFFFF" stroke-width="{sw_gap:.1f}"/>'
        )
        if op["kind"] == "window":
            lines.append(
                f'<line x1="{tx(x0):.1f}" y1="{ty(y0):.1f}" x2="{tx(x1):.1f}" y2="{ty(y1):.1f}" '
                'stroke="#0288D1" stroke-width="2.5"/>'
            )
        elif op["kind"] in ("door", "double_door", "sliding_door"):
            lines.append(
                f'<line x1="{tx(x0):.1f}" y1="{ty(y0):.1f}" x2="{tx(x1):.1f}" y2="{ty(y1):.1f}" '
                'stroke="#BF360C" stroke-width="1.4" stroke-dasharray="3,2"/>'
            )
            if sw_poly is not None and isinstance(sw_poly.exterior.coords, object):
                ring = list(sw_poly.exterior.coords)
                lines.append(
                    f'<polygon points="{poly_points(ring)}" fill="#FFAB91" fill-opacity="0.22" '
                    'stroke="#D84315" stroke-width="1"/>'
                )

    # Room labels + net areas (width-aware wrapping + deterministic 2D pill de-overlap)
    label_boxes: list[dict[str, Any]] = []
    for rm in plan["rooms"]:
        if rm["level_id"] != lvl_id:
            continue
        poly = room_polys.get(rm["id"])
        if poly is None:
            continue
        c = poly.centroid
        bminx, bminy, bmaxx, bmaxy = poly.bounds
        rw_px = (bmaxx - bminx) * px_per_mm
        rh_px = (bmaxy - bminy) * px_per_mm
        area_m2 = mm2_to_m2(poly.area)
        raw_name = rm["name"]

        # Choose font size & optional 2-line wrap to fit inside narrow rooms
        if rw_px < 76:
            fsize = 8.2
            char_w = 4.6
        elif rw_px < 110:
            fsize = 9.0
            char_w = 5.2
        else:
            fsize = 11.0
            char_w = 6.3

        max_chars = max(6, int((rw_px - 10) / char_w))
        if len(raw_name) > max_chars and (" " in raw_name or "/" in raw_name):
            parts = raw_name.replace("/", "/ ").split()
            line1, line2 = "", ""
            for token in parts:
                if not line1 or len(line1) + 1 + len(token) <= max_chars:
                    line1 = f"{line1} {token}".strip()
                else:
                    line2 = f"{line2} {token}".strip()
            name_lines = [line1, line2] if line2 else [line1]
        else:
            name_lines = [raw_name]

        longest = max(len(s) for s in name_lines)
        pill_w = max(50.0, min(max(rw_px - 6.0, 50.0), max(longest * char_w, 42.0) + 10.0))
        if longest * char_w + 10.0 > pill_w:
            pill_w = longest * char_w + 8.0
        line_step = fsize + 2.0
        pill_h = len(name_lines) * line_step + 14.0
        cx_px, cy_px = tx(c.x), ty(c.y)
        label_boxes.append({
            "name_lines": name_lines,
            "area_text": f"{area_m2:.2f} m²",
            "fsize": fsize,
            "line_step": line_step,
            "cx": cx_px,
            "cy": cy_px,
            "w": pill_w,
            "h": pill_h,
            "min_cy": ty(bmaxy) + pill_h / 2.0 + 3.0 if rh_px > pill_h + 8.0 else cy_px - 12.0,
            "max_cy": ty(bminy) - pill_h / 2.0 - 3.0 if rh_px > pill_h + 8.0 else cy_px + 12.0,
        })

    # De-overlap colliding room label pills deterministically (small vertical nudges)
    for _ in range(4):
        moved = False
        for i in range(len(label_boxes)):
            a = label_boxes[i]
            for j in range(i + 1, len(label_boxes)):
                b = label_boxes[j]
                dx = abs(a["cx"] - b["cx"])
                dy = abs(a["cy"] - b["cy"])
                min_dx = (a["w"] + b["w"]) / 2.0 + 2.0
                min_dy = (a["h"] + b["h"]) / 2.0 + 2.0
                if dx < min_dx and dy < min_dy:
                    shift = (min_dy - dy) / 2.0 + 1.0
                    if a["cy"] <= b["cy"]:
                        a["cy"] = max(a["min_cy"], a["cy"] - shift)
                        b["cy"] = min(b["max_cy"], b["cy"] + shift)
                    else:
                        a["cy"] = min(a["max_cy"], a["cy"] + shift)
                        b["cy"] = max(b["min_cy"], b["cy"] - shift)
                    moved = True
        if not moved:
            break

    for box in label_boxes:
        cx_px, cy_px = box["cx"], box["cy"]
        pw, ph = box["w"], box["h"]
        fsize = box["fsize"]
        lstep = box["line_step"]
        lines.append(
            f'<rect x="{cx_px - pw / 2:.1f}" y="{cy_px - ph / 2:.1f}" '
            f'width="{pw:.1f}" height="{ph:.1f}" rx="4" fill="#FFFFFF" fill-opacity="0.86" stroke="#CFD8DC" stroke-width="0.4"/>'
        )
        y_cursor = cy_px - ph / 2 + fsize + 2.0
        for s in box["name_lines"]:
            lines.append(f'<text x="{cx_px:.1f}" y="{y_cursor:.1f}" font-size="{fsize:.1f}" font-weight="bold" fill="#263238" text-anchor="middle">{html.escape(s)}</text>')
            y_cursor += lstep
        lines.append(f'<text x="{cx_px:.1f}" y="{y_cursor - 1.0:.1f}" font-size="{max(7.8, fsize - 1.2):.1f}" fill="#455A64" text-anchor="middle">{box["area_text"]}</text>')

    # Dimension lines (overall site width & height)
    dim_y = ty(min_y) + 28
    lines.append(f'<line x1="{tx(min_x):.1f}" y1="{dim_y:.1f}" x2="{tx(max_x):.1f}" y2="{dim_y:.1f}" stroke="#263238" stroke-width="1"/>')
    lines.append(f'<text x="{(tx(min_x)+tx(max_x))/2:.1f}" y="{dim_y + 14:.1f}" font-size="11" fill="#263238" text-anchor="middle">{int(max_x - min_x)} mm</text>')

    dim_x = tx(min_x) - 24
    lines.append(f'<line x1="{dim_x:.1f}" y1="{ty(min_y):.1f}" x2="{dim_x:.1f}" y2="{ty(max_y):.1f}" stroke="#263238" stroke-width="1"/>')
    lines.append(f'<text x="{dim_x - 8:.1f}" y="{(ty(min_y)+ty(max_y))/2:.1f}" font-size="11" fill="#263238" text-anchor="middle" transform="rotate(-90 {dim_x - 8:.1f},{(ty(min_y)+ty(max_y))/2:.1f})">{int(max_y - min_y)} mm</text>')

    # Violation markers (strictly scoped to current level when level_id is present)
    if report:
        for f in report.findings:
            if f.level_id is not None and f.level_id != lvl_id:
                continue
            if f.coordinates_mm and f.severity.value in ("FAIL", "WARNING"):
                mx, my = tx(f.coordinates_mm[0]), ty(f.coordinates_mm[1])
                mc = "#D32F2F" if f.severity.value == "FAIL" else "#F57C00"
                lines.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="9" fill="{mc}" fill-opacity="0.85" stroke="#FFFFFF" stroke-width="1.5"/>')
                lines.append(f'<text x="{mx:.1f}" y="{my + 3:.1f}" font-size="8" font-weight="bold" fill="#FFFFFF" text-anchor="middle">!</text>')

    # North Arrow & Legend sidebar
    lx = draw_w + 18
    ly = header_h_px + 25
    north_deg = float(plan["coordinate_system"]["north_angle_deg"])
    lines.append(f'<rect x="{draw_w + 5}" y="{header_h_px + 8}" width="{legend_w_px - 15}" height="{draw_h - 10}" rx="6" fill="#FAFAFA" stroke="#CFD8DC"/>')
    # North compass
    ncx, ncy = lx + 110, ly + 28
    lines.append(f'<g transform="translate({ncx:.1f},{ncy:.1f}) rotate({north_deg:.1f})">')
    lines.append('<circle cx="0" cy="0" r="22" fill="#FFFFFF" stroke="#37474F" stroke-width="1.2"/>')
    lines.append('<polygon points="0,-18 -6,8 0,3 6,8" fill="#263238"/>')
    lines.append('<text x="0" y="-25" font-size="11" font-weight="bold" fill="#263238" text-anchor="middle">N</text>')
    lines.append('</g>')

    ly += 72
    lines.append(f'<text x="{lx}" y="{ly}" font-size="12" font-weight="bold" fill="#263238">Zones Legend</text>')
    ly += 10
    for zone, col in ZONE_COLORS.items():
        ly += 18
        lines.append(f'<rect x="{lx}" y="{ly - 10}" width="14" height="12" fill="{col}" stroke="#90A4AE"/>')
        lines.append(f'<text x="{lx + 20}" y="{ly}" font-size="11" fill="#37474F">{zone}</text>')

    ly += 28
    lines.append(f'<text x="{lx}" y="{ly}" font-size="12" font-weight="bold" fill="#263238">Scale Bar (2 m)</text>')
    ly += 12
    bar_w = 2000 * px_per_mm
    lines.append(f'<rect x="{lx}" y="{ly}" width="{bar_w:.1f}" height="8" fill="#263238"/>')
    lines.append(f'<text x="{lx}" y="{ly + 20}" font-size="10" fill="#546E7A">0</text>')
    lines.append(f'<text x="{lx + bar_w:.1f}" y="{ly + 20}" font-size="10" fill="#546E7A" text-anchor="end">2000 mm</text>')

    if report:
        ly += 42
        lines.append(f'<text x="{lx}" y="{ly}" font-size="12" font-weight="bold" fill="#263238">Validation Summary</text>')
        for key in ("FAIL", "WARNING", "NOT_CHECKED"):
            ly += 16
            lines.append(f'<text x="{lx}" y="{ly}" font-size="11" fill="#37474F">{key}: {report.summary[key]}</text>')
        hab = report.metrics.get("total_habitable_area_m2")
        circ = report.metrics.get("circulation_to_habitable_pct")
        if hab is not None:
            ly += 20
            lines.append(f'<text x="{lx}" y="{ly}" font-size="10.5" fill="#455A64">Habitable: {hab} m²</text>')
        if circ is not None:
            ly += 15
            lines.append(f'<text x="{lx}" y="{ly}" font-size="10.5" fill="#455A64">Circ. ratio: {circ}%</text>')

    if report and report.overall_status.value == "FAIL":
        lines.append(f'<text x="{draw_w / 2:.1f}" y="{svg_h - 14}" font-size="12" font-weight="bold" fill="#C62828" text-anchor="middle">DRAFT — CONTAINS VALIDATION ERRORS (DO NOT ISSUE FOR CONSTRUCTION)</text>')

    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def write_plan_svg(
    plan: dict[str, Any],
    output_path: Path,
    level_id: str | None = None,
    report: ValidationReport | None = None,
) -> Path:
    svg = render_plan_svg(plan, level_id=level_id, report=report)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(svg, encoding="utf-8")
    return output_path
