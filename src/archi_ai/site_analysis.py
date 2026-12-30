"""Deterministic parcel geometry analysis for ARCHI_AI (no invented setbacks/rules)."""

from __future__ import annotations

import math
from typing import Any

from shapely.geometry import Polygon
from shapely.validation import explain_validity

from .models import is_int_coord, mm2_to_m2


def _bearing_label(dx: float, dy: float, north_angle_deg: float) -> str:
    """Return cardinal orientation of the outward normal for a CCW polygon edge."""
    # For CCW boundary, outward normal is (dy, -dx). Rotate by north_angle_deg.
    out_x, out_y = dy, -dx
    ang = (math.degrees(math.atan2(out_x, out_y)) - north_angle_deg) % 360.0
    sectors = ("N", "NE", "E", "SE", "S", "SW", "W", "NW")
    idx = int((ang + 22.5) // 45.0) % 8
    return sectors[idx]


def analyze_site(site_input: dict[str, Any]) -> dict[str, Any]:
    """Compute honest parcel metrics and explicit data gaps from integer-mm site input."""
    site = site_input.get("site", site_input)
    coord = site_input.get("coordinate_system", {})
    north_deg = float(coord.get("north_angle_deg", site_input.get("north_angle_deg", 0.0)))

    boundary = site.get("boundary_mm")
    if not isinstance(boundary, list) or len(boundary) < 4:
        return {
            "status": "FAIL",
            "error": "site.boundary_mm must be a closed ring of at least 4 [int_mm, int_mm] points.",
        }
    for pt in boundary:
        if not isinstance(pt, list) or len(pt) != 2 or not (is_int_coord(pt[0]) and is_int_coord(pt[1])):
            return {
                "status": "FAIL",
                "error": f"Non-integer or malformed boundary coordinate: {pt}; canonical unit is integer mm.",
            }
    if boundary[0] != boundary[-1]:
        return {
            "status": "FAIL",
            "error": f"Boundary polygon is not closed (first={boundary[0]}, last={boundary[-1]}).",
        }

    poly = Polygon([(p[0], p[1]) for p in boundary])
    if not poly.is_valid or poly.area <= 0:
        return {
            "status": "FAIL",
            "error": f"Invalid site boundary polygon: {explain_validity(poly)}",
        }

    # Ensure CCW orientation for outward edge normals
    ring = list(poly.exterior.coords)
    signed_area = sum(
        ring[i][0] * ring[i + 1][1] - ring[i + 1][0] * ring[i][1]
        for i in range(len(ring) - 1)
    ) / 2.0
    if signed_area < 0:
        ring = list(reversed(ring))

    edges: list[dict[str, Any]] = []
    for i in range(len(ring) - 1):
        p0, p1 = ring[i], ring[i + 1]
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        length_mm = int(round(math.hypot(dx, dy)))
        edges.append({
            "index": i,
            "start_mm": [int(p0[0]), int(p0[1])],
            "end_mm": [int(p1[0]), int(p1[1])],
            "length_mm": length_mm,
            "outward_orientation": _bearing_label(dx, dy, north_deg),
        })

    min_x, min_y, max_x, max_y = poly.bounds
    data_gaps: list[dict[str, str]] = []

    setbacks = site.get("setbacks_mm") or {}
    if not setbacks.get("source_document") or site.get("buildable_envelope_mm") is None:
        data_gaps.append({
            "field": "site.setbacks_mm / site.buildable_envelope_mm",
            "status": "NOT_CHECKED",
            "reason": "Missing verified POS/PDAU or Certificat d'Urbanisme setbacks; do not invent setbacks.",
        })
    topo = site.get("topography") or {}
    if not topo.get("elevation_points_mm") and topo.get("survey_status") in (None, "unknown", "flat_assumed"):
        data_gaps.append({
            "field": "site.topography",
            "status": "NOT_CHECKED",
            "reason": "No measured topographic survey supplied; slope and retaining walls remain unverified.",
        })
    if not site.get("climate"):
        data_gaps.append({
            "field": "site.climate",
            "status": "NOT_CHECKED",
            "reason": "No site climate/solar/wind dataset attached; shading and thermal performance require simulation.",
        })
    if not site.get("street_frontages"):
        data_gaps.append({
            "field": "site.street_frontages",
            "status": "NOT_CHECKED",
            "reason": "Street frontage(s) and road widths not declared; verify vehicle/pedestrian access.",
        })

    buildable_area_m2 = None
    env = site.get("buildable_envelope_mm")
    if isinstance(env, list) and len(env) >= 4 and env[0] == env[-1]:
        ep = Polygon([(p[0], p[1]) for p in env])
        if ep.is_valid and ep.area > 0:
            buildable_area_m2 = round(mm2_to_m2(ep.area), 2)

    return {
        "status": "NOT_CHECKED" if data_gaps else "PASS",
        "units": "mm (areas in m²)",
        "north_angle_deg": north_deg,
        "parcel_area_m2": round(mm2_to_m2(poly.area), 2),
        "perimeter_mm": int(round(poly.length)),
        "bbox_mm": {
            "min_x": int(min_x),
            "min_y": int(min_y),
            "max_x": int(max_x),
            "max_y": int(max_y),
            "width_mm": int(max_x - min_x),
            "depth_mm": int(max_y - min_y),
        },
        "edges": edges,
        "street_frontages": site.get("street_frontages", []),
        "buildable_area_m2": buildable_area_m2,
        "data_gaps": data_gaps,
        "disclaimer": "Geometric site analysis only. POS/PDAU, geotechnical, RPA 2024, and climate studies require verified primary inputs and specialist review.",
    }
