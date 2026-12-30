"""Deterministic geometry, topology, and scoped-rulepack validator for ARCHI_AI."""

from __future__ import annotations

from collections import Counter, defaultdict, deque
import json
import math
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator
from shapely.geometry import LineString, Point, Polygon
from shapely.validation import explain_validity

from .models import ComplianceStatus, Finding, Status, ValidationReport, dist_mm, is_int_coord, mm2_to_m2
from .rulepacks import load_json, load_rulepack, repo_root, rule_applies

AREA_OVERLAP_TOLERANCE_MM2 = 1000.0  # 0.001 m^2
CONTAINMENT_TOLERANCE_MM = 5.0
STAIR_ELEV_TOLERANCE_MM = 10.0


def _centroid_mm(geom: Any) -> list[int] | None:
    if geom is None or geom.is_empty:
        return None
    c = geom.centroid
    return [int(round(c.x)), int(round(c.y))]


def _make_polygon(coords: list[Any]) -> tuple[Polygon | None, str | None]:
    if not isinstance(coords, list) or len(coords) < 4:
        return None, "Polygon must have at least 4 vertices (closed ring)."
    for pt in coords:
        if not isinstance(pt, list) or len(pt) != 2 or not (is_int_coord(pt[0]) and is_int_coord(pt[1])):
            return None, f"Non-integer or malformed coordinate {pt}; expected [int_mm, int_mm]."
    if coords[0] != coords[-1]:
        return None, f"Polygon ring is not closed (first={coords[0]}, last={coords[-1]})."
    poly = Polygon([(p[0], p[1]) for p in coords])
    if not poly.is_valid:
        return poly, explain_validity(poly)
    if poly.area <= 0:
        return poly, "Polygon has zero area."
    return poly, None


def _wall_unit_vectors(wall: dict[str, Any]) -> tuple[tuple[float, float], tuple[float, float], float]:
    sx, sy = float(wall["start_mm"][0]), float(wall["start_mm"][1])
    ex, ey = float(wall["end_mm"][0]), float(wall["end_mm"][1])
    length = math.hypot(ex - sx, ey - sy)
    if length == 0:
        return (0.0, 0.0), (0.0, 0.0), 0.0
    tx, ty = (ex - sx) / length, (ey - sy) / length
    nx, ny = -ty, tx  # left normal
    return (tx, ty), (nx, ny), length


def _opening_segment_and_swing(
    opening: dict[str, Any],
    wall: dict[str, Any],
    room_polys: dict[str, Polygon],
) -> tuple[LineString, Polygon | None, int | None]:
    """Return opening centerline segment and approximate door-swing polygon."""
    (tx, ty), (nx, ny), length = _wall_unit_vectors(wall)
    sx, sy = float(wall["start_mm"][0]), float(wall["start_mm"][1])
    off = float(opening["offset_from_start_mm"])
    width = float(opening["width_mm"])
    p0 = (sx + tx * off, sy + ty * off)
    p1 = (sx + tx * (off + width), sy + ty * (off + width))
    seg = LineString([p0, p1])

    swing = opening.get("swing")
    if not swing or opening["kind"] not in ("door", "double_door") or length == 0:
        return seg, None, None

    angle_deg = float(swing.get("angle_deg", 90.0))
    radius = float(swing.get("clear_arc_radius_mm", width))
    hinge_side = swing.get("hinge_side", "start")
    target_room_id = swing.get("opens_into_room_id")

    side_sign = swing.get("side_sign")
    if side_sign is None:
        mid = ((p0[0] + p1[0]) / 2.0, (p0[1] + p1[1]) / 2.0)
        if target_room_id and target_room_id in room_polys:
            rp = room_polys[target_room_id]
            d_pos = rp.distance(Point(mid[0] + nx * 100.0, mid[1] + ny * 100.0))
            d_neg = rp.distance(Point(mid[0] - nx * 100.0, mid[1] - ny * 100.0))
            side_sign = 1 if d_pos <= d_neg else -1
        else:
            side_sign = 1

    # Shift hinge slightly inward from wall centerline toward interior face
    half_t = float(wall.get("thickness_mm", 0)) / 2.0
    inward_nx, inward_ny = nx * side_sign, ny * side_sign

    def build_sector(hinge: tuple[float, float], base_dir: tuple[float, float], leaf_r: float) -> Polygon:
        hx = hinge[0] + inward_nx * half_t
        hy = hinge[1] + inward_ny * half_t
        base_ang = math.atan2(base_dir[1], base_dir[0])
        target_ang = math.atan2(inward_ny, inward_nx)
        diff = math.atan2(math.sin(target_ang - base_ang), math.cos(target_ang - base_ang))
        sign_rot = 1.0 if diff >= 0 else -1.0
        sweep = math.radians(min(max(angle_deg, 1.0), 180.0)) * sign_rot
        pts = [(hx, hy)]
        steps = 20
        for i in range(steps + 1):
            ang = base_ang + sweep * (i / steps)
            pts.append((hx + math.cos(ang) * leaf_r, hy + math.sin(ang) * leaf_r))
        pts.append((hx, hy))
        return Polygon(pts)

    if hinge_side == "double":
        half_r = radius / 2.0
        s1 = build_sector(p0, (tx, ty), half_r)
        s2 = build_sector(p1, (-tx, -ty), half_r)
        poly = s1.union(s2)
        if not isinstance(poly, Polygon):
            poly = poly.convex_hull
        return seg, poly, side_sign

    if hinge_side == "end":
        return seg, build_sector(p1, (-tx, -ty), radius), side_sign
    return seg, build_sector(p0, (tx, ty), radius), side_sign


class PlanValidator:
    """Validates an ARCHI_AI `.plan.json` document deterministically."""

    def __init__(self, schema_path: Path | None = None, base_dir: Path | None = None) -> None:
        self.root = base_dir or repo_root()
        self.schema_path = schema_path or (self.root / "schemas" / "plan.schema.json")
        self.schema = load_json(self.schema_path)
        self.schema_validator = Draft202012Validator(self.schema)
        self._findings: list[Finding] = []
        self._seq = 0

    def _add(
        self,
        severity: Status,
        check_name: str,
        object_id: str,
        expected: str,
        actual: str,
        source_rule: str,
        remediation: str,
        coordinates_mm: list[int] | None = None,
        level_id: str | None = None,
    ) -> None:
        self._seq += 1
        prefix = {
            Status.FAIL: "ERR",
            Status.WARNING: "WARN",
            Status.NOT_CHECKED: "NC",
            Status.PASS: "OK",
        }[severity]
        self._findings.append(
            Finding(
                error_id=f"{prefix}-{self._seq:04d}",
                severity=severity,
                check_name=check_name,
                object_id=object_id,
                coordinates_mm=coordinates_mm,
                expected=expected,
                actual=actual,
                source_rule=source_rule,
                remediation=remediation,
                level_id=level_id,
            )
        )

    def validate_file(self, plan_path: Path) -> ValidationReport:
        data = load_json(plan_path)
        return self.validate_dict(data, plan_path=str(plan_path), plan_dir=plan_path.parent)

    def validate_dict(
        self,
        plan: dict[str, Any],
        plan_path: str = "<memory>",
        plan_dir: Path | None = None,
    ) -> ValidationReport:
        self._findings = []
        self._seq = 0

        schema_errors = list(self.schema_validator.iter_errors(plan))
        for err in schema_errors:
            loc = ".".join(str(p) for p in err.path) or "<root>"
            self._add(
                Status.FAIL,
                "schema_validity",
                loc,
                "Valid JSON conforming to schemas/plan.schema.json",
                err.message,
                "schemas/plan.schema.json",
                f"Fix schema violation at '{loc}': {err.message}.",
            )

        if schema_errors:
            return self._finalize(plan, plan_path, metrics={}, rulepack_summary=[])

        # 1. Unique IDs
        self._check_unique_ids(plan)

        # Index core entities
        levels = {lvl["id"]: lvl for lvl in plan["levels"]}
        rooms = {rm["id"]: rm for rm in plan["rooms"]}
        walls = {w["id"]: w for w in plan["walls"]}
        openings = {op["id"]: op for op in plan["openings"]}
        objects = {obj["id"]: obj for obj in plan["objects"]}

        # 2. Level and elevation consistency
        self._check_levels(plan["levels"])

        # 3. Polygons (site, buildable envelope, rooms, objects, stairs)
        site_poly, site_err = _make_polygon(plan["site"]["boundary_mm"])
        if site_err:
            self._add(
                Status.FAIL,
                "polygon_validity",
                "site.boundary_mm",
                "Valid non-self-intersecting closed integer-mm polygon",
                site_err,
                "geometry.valid_polygon",
                "Fix vertex order, close the ring, and remove self-intersections in site.boundary_mm.",
            )

        env_poly: Polygon | None = None
        if plan["site"].get("buildable_envelope_mm") is not None:
            env_poly, env_err = _make_polygon(plan["site"]["buildable_envelope_mm"])
            if env_err:
                self._add(
                    Status.FAIL,
                    "polygon_validity",
                    "site.buildable_envelope_mm",
                    "Valid non-self-intersecting closed integer-mm polygon",
                    env_err,
                    "geometry.valid_polygon",
                    "Fix site.buildable_envelope_mm polygon ring.",
                )

        room_polys: dict[str, Polygon] = {}
        room_poly_entries: list[tuple[dict[str, Any], Polygon]] = []
        for rm in plan["rooms"]:
            poly, err = _make_polygon(rm["polygon_mm"])
            if err:
                self._add(
                    Status.FAIL,
                    "polygon_validity",
                    rm["id"],
                    "Valid non-self-intersecting closed integer-mm polygon",
                    err,
                    "geometry.valid_polygon",
                    f"Repair polygon_mm for room '{rm['id']}': {err}.",
                    _centroid_mm(poly),
                )
            elif poly is not None:
                if rm["id"] not in room_polys:
                    room_polys[rm["id"]] = poly
                room_poly_entries.append((rm, poly))

        obj_polys: dict[str, Polygon] = {}
        for obj in plan["objects"]:
            poly, err = _make_polygon(obj["polygon_mm"])
            if err:
                self._add(
                    Status.FAIL,
                    "polygon_validity",
                    obj["id"],
                    "Valid non-self-intersecting closed integer-mm polygon",
                    err,
                    "geometry.valid_polygon",
                    f"Repair polygon_mm for object '{obj['id']}'.",
                    _centroid_mm(poly),
                )
            elif poly is not None:
                if obj["id"] not in obj_polys:
                    obj_polys[obj["id"]] = poly

        # 4. Site containment & setbacks
        self._check_site_and_setbacks(plan, site_poly, env_poly, room_polys, walls)

        # 5. Room overlaps (per level, preserving all entries even if IDs collide)
        self._check_room_overlaps(room_poly_entries)

        # 6. Wall consistency
        self._check_walls(plan["walls"], levels, rooms)

        # 7. Opening-to-wall hosting & door swing clearance
        self._check_openings_and_swings(plan["openings"], walls, levels, rooms, room_polys, obj_polys, objects)

        # 8. Furniture containment & overlaps
        self._check_objects(plan["objects"], levels, rooms, room_polys, obj_polys)

        # 9. Stairs consistency, landing clearance (GAP-002), & 3D mid-landing window clash (GAP-004)
        self._check_stairs(plan.get("stairs", []), levels, rooms, room_polys, plan["openings"], walls)

        # 9b. Cross-level structural load-path continuity warning (GAP-003)
        self._check_cross_level_wall_continuity(plan["walls"], levels)

        # 10. Adjacency & circulation connectivity
        self._check_adjacencies_and_connectivity(plan, rooms, openings)

        # 11. Program completeness
        self._check_program_completeness(plan)

        # 12. Area metrics
        metrics = self._compute_metrics(plan, site_poly, room_polys)

        # 13. Rulepack evaluation (strictly scoped!)
        rulepack_summary = self._check_rulepacks(plan, metrics, room_polys, levels, plan_dir=plan_dir)

        # 14. Record explicit PASS for core deterministic checks that had zero FAILs
        self._record_core_passes()

        # 15. Explicit specialist / simulation checks (never faked as PASS)
        self._add_specialist_not_checked(plan)

        return self._finalize(plan, plan_path, metrics=metrics, rulepack_summary=rulepack_summary)

    def _check_unique_ids(self, plan: dict[str, Any]) -> None:
        seen: dict[str, str] = {}
        groups = [
            ("street_frontages", plan["site"].get("street_frontages", [])),
            ("levels", plan.get("levels", [])),
            ("rooms", plan.get("rooms", [])),
            ("walls", plan.get("walls", [])),
            ("openings", plan.get("openings", [])),
            ("objects", plan.get("objects", [])),
            ("stairs", plan.get("stairs", [])),
            ("dimensions", plan.get("dimensions", [])),
            ("adjacencies", plan.get("adjacencies", [])),
        ]
        for group_name, items in groups:
            for item in items:
                eid = item.get("id")
                if not eid:
                    continue
                if eid in seen:
                    self._add(
                        Status.FAIL,
                        "unique_ids",
                        eid,
                        "Globally unique entity ID",
                        f"Duplicate ID '{eid}' found in '{group_name}' (already used in '{seen[eid]}')",
                        "geometry.unique_ids",
                        f"Rename duplicate entity '{eid}' in '{group_name}' to a unique ID.",
                    )
                else:
                    seen[eid] = group_name

    def _check_levels(self, levels: list[dict[str, Any]]) -> None:
        ordered = sorted(levels, key=lambda l: l["index"])
        for lvl in ordered:
            expected_f2f = lvl["clear_height_mm"] + lvl["slab_thickness_mm"]
            if lvl["floor_to_floor_mm"] != expected_f2f:
                self._add(
                    Status.FAIL,
                    "level_consistency",
                    lvl["id"],
                    f"floor_to_floor_mm == clear_height_mm + slab_thickness_mm ({expected_f2f} mm)",
                    f"floor_to_floor_mm={lvl['floor_to_floor_mm']} mm",
                    "geometry.level_consistency",
                    f"Set floor_to_floor_mm to {expected_f2f} mm or adjust clear_height_mm/slab_thickness_mm on '{lvl['id']}'.",
                )
        for prev, curr in zip(ordered, ordered[1:]):
            if curr["index"] > prev["index"] and curr["elevation_mm"] <= prev["elevation_mm"]:
                self._add(
                    Status.FAIL,
                    "level_consistency",
                    curr["id"],
                    f"elevation_mm > {prev['elevation_mm']} mm (level {prev['id']})",
                    f"elevation_mm={curr['elevation_mm']} mm",
                    "geometry.level_consistency",
                    f"Increase elevation_mm on '{curr['id']}' above '{prev['id']}' ({prev['elevation_mm']} mm).",
                )

    def _check_site_and_setbacks(
        self,
        plan: dict[str, Any],
        site_poly: Polygon | None,
        env_poly: Polygon | None,
        room_polys: dict[str, Polygon],
        walls: dict[str, dict[str, Any]],
    ) -> None:
        if site_poly is not None and site_poly.is_valid:
            buffered_site = site_poly.buffer(CONTAINMENT_TOLERANCE_MM)
            for rid, rpoly in room_polys.items():
                if not buffered_site.covers(rpoly):
                    outside = rpoly.difference(site_poly)
                    self._add(
                        Status.FAIL,
                        "site_containment",
                        rid,
                        "Room polygon strictly inside site.boundary_mm",
                        f"Exceeds site boundary by {mm2_to_m2(outside.area)} m²",
                        "geometry.site_containment",
                        f"Translate or resize room '{rid}' to lie inside site.boundary_mm.",
                        _centroid_mm(outside),
                    )
            for wid, wall in walls.items():
                line = LineString([tuple(wall["start_mm"]), tuple(wall["end_mm"])])
                if not buffered_site.covers(line):
                    outside = line.difference(site_poly)
                    self._add(
                        Status.FAIL,
                        "site_containment",
                        wid,
                        "Wall centerline inside site.boundary_mm",
                        "Wall segment extends outside site boundary",
                        "geometry.site_containment",
                        f"Shorten or move wall '{wid}' inside site.boundary_mm.",
                        _centroid_mm(outside),
                    )

        if env_poly is not None and env_poly.is_valid:
            buffered_env = env_poly.buffer(CONTAINMENT_TOLERANCE_MM)
            for rm in plan["rooms"]:
                if rm.get("is_exterior"):
                    continue
                rpoly = room_polys.get(rm["id"])
                if rpoly is not None and not buffered_env.covers(rpoly):
                    outside = rpoly.difference(env_poly)
                    self._add(
                        Status.FAIL,
                        "buildable_envelope_containment",
                        rm["id"],
                        "Interior room inside site.buildable_envelope_mm",
                        f"Protrudes outside buildable envelope by {mm2_to_m2(outside.area)} m²",
                        "site.buildable_envelope",
                        f"Move or trim room '{rm['id']}' within site.buildable_envelope_mm.",
                        _centroid_mm(outside),
                    )
        else:
            sb = plan["site"].get("setbacks_mm", {})
            has_any_sb = any(sb.get(k) is not None for k in ("north", "south", "east", "west", "front", "rear", "side"))
            if not has_any_sb or not sb.get("source_document"):
                self._add(
                    Status.NOT_CHECKED,
                    "setback_compliance",
                    "site.setbacks_mm",
                    "Verified POS/PDAU setbacks with source_document and buildable_envelope_mm",
                    "No verified setback envelope supplied",
                    "dz.urbanism.pos_pdau",
                    "Obtain local POS/PDAU or urbanism certificate setbacks and supply site.buildable_envelope_mm.",
                )

    def _check_room_overlaps(self, room_poly_entries: list[tuple[dict[str, Any], Polygon]]) -> None:
        by_level: dict[str, list[tuple[dict[str, Any], Polygon]]] = defaultdict(list)
        for rm, poly in room_poly_entries:
            by_level[rm["level_id"]].append((rm, poly))

        for lvl_id, lvl_rooms in by_level.items():
            for i in range(len(lvl_rooms)):
                r1, p1 = lvl_rooms[i]
                for j in range(i + 1, len(lvl_rooms)):
                    r2, p2 = lvl_rooms[j]
                    if not p1.intersects(p2):
                        continue
                    inter = p1.intersection(p2)
                    if inter.area > AREA_OVERLAP_TOLERANCE_MM2:
                        self._add(
                            Status.FAIL,
                            "room_overlap",
                            f"{r1['id']}:{r2['id']}",
                            "Zero overlap between distinct rooms on the same level",
                            f"Overlap area = {mm2_to_m2(inter.area)} m² on level '{lvl_id}'",
                            "geometry.room_non_overlap",
                            f"Separate polygons of '{r1['id']}' and '{r2['id']}' (leaving wall thickness between net room polygons).",
                            _centroid_mm(inter),
                        )

    def _check_walls(
        self,
        walls_list: list[dict[str, Any]],
        levels: dict[str, dict[str, Any]],
        rooms: dict[str, dict[str, Any]],
    ) -> None:
        for w in walls_list:
            wid = w["id"]
            if w["level_id"] not in levels:
                self._add(
                    Status.FAIL,
                    "wall_consistency",
                    wid,
                    "Valid level_id reference",
                    f"Unknown level_id '{w['level_id']}'",
                    "geometry.references",
                    f"Update wall '{wid}' level_id to an existing level ID.",
                )
            length = dist_mm(w["start_mm"], w["end_mm"])
            if length < 10.0:
                self._add(
                    Status.FAIL,
                    "wall_consistency",
                    wid,
                    "Wall centerline length >= 10 mm",
                    f"length={round(length, 1)} mm",
                    "geometry.wall_length",
                    f"Fix degenerate start_mm/end_mm coordinates for wall '{wid}'.",
                    w["start_mm"],
                )
            for rid in w.get("room_ids", []):
                if rid not in rooms and rid != "exterior":
                    self._add(
                        Status.FAIL,
                        "wall_consistency",
                        wid,
                        "Valid room_ids reference",
                        f"Unknown room_id '{rid}'",
                        "geometry.references",
                        f"Fix room_ids entry '{rid}' on wall '{wid}'.",
                    )

    def _check_openings_and_swings(
        self,
        openings_list: list[dict[str, Any]],
        walls: dict[str, dict[str, Any]],
        levels: dict[str, dict[str, Any]],
        rooms: dict[str, dict[str, Any]],
        room_polys: dict[str, Polygon],
        obj_polys: dict[str, Polygon],
        objects: dict[str, dict[str, Any]],
    ) -> dict[str, Polygon]:
        openings_by_wall: dict[str, list[dict[str, Any]]] = defaultdict(list)
        swing_polys: dict[str, Polygon] = {}

        for op in openings_list:
            oid = op["id"]
            wid = op["wall_id"]
            if op["level_id"] not in levels:
                self._add(
                    Status.FAIL,
                    "opening_wall_host",
                    oid,
                    "Valid level_id reference",
                    f"Unknown level_id '{op['level_id']}'",
                    "geometry.references",
                    f"Set opening '{oid}' level_id to an existing level.",
                )
            if wid not in walls:
                self._add(
                    Status.FAIL,
                    "opening_wall_host",
                    oid,
                    "Opening hosted by an existing wall_id",
                    f"Unknown wall_id '{wid}'",
                    "geometry.opening_host",
                    f"Reference a valid wall_id in opening '{oid}'.",
                )
                continue

            wall = walls[wid]
            if wall["level_id"] != op["level_id"]:
                self._add(
                    Status.FAIL,
                    "opening_wall_host",
                    oid,
                    f"Opening level_id == host wall level_id ('{wall['level_id']}')",
                    f"Opening level_id='{op['level_id']}'",
                    "geometry.opening_host",
                    f"Align level_id on opening '{oid}' with wall '{wid}'.",
                )

            wall_len = dist_mm(wall["start_mm"], wall["end_mm"])
            end_off = op["offset_from_start_mm"] + op["width_mm"]
            if end_off > wall_len + 1.0:
                self._add(
                    Status.FAIL,
                    "opening_wall_host",
                    oid,
                    f"offset + width <= wall length ({int(round(wall_len))} mm)",
                    f"offset={op['offset_from_start_mm']} + width={op['width_mm']} = {end_off} mm",
                    "geometry.opening_bounds",
                    f"Reduce offset_from_start_mm or width_mm on opening '{oid}' (or lengthen wall '{wid}') so end <= {int(round(wall_len))} mm.",
                    wall["start_mm"],
                )

            lvl = levels.get(op["level_id"])
            if lvl is not None:
                max_h = wall.get("height_mm") or lvl["clear_height_mm"]
                if op["sill_height_mm"] + op["height_mm"] > max_h:
                    self._add(
                        Status.FAIL,
                        "opening_wall_host",
                        oid,
                        f"sill_height_mm + height_mm <= {max_h} mm",
                        f"{op['sill_height_mm']} + {op['height_mm']} = {op['sill_height_mm'] + op['height_mm']} mm",
                        "geometry.opening_vertical_bounds",
                        f"Lower sill_height_mm or height_mm on opening '{oid}' to fit within {max_h} mm.",
                    )

            for rid in op["connects_room_ids"]:
                if rid != "exterior" and rid not in rooms:
                    self._add(
                        Status.FAIL,
                        "opening_wall_host",
                        oid,
                        "Valid room ID (or 'exterior') in connects_room_ids",
                        f"Unknown room '{rid}'",
                        "geometry.references",
                        f"Replace '{rid}' in opening '{oid}' connects_room_ids.",
                    )

            openings_by_wall[wid].append(op)

            # Door swing check
            seg, sw_poly, _ = _opening_segment_and_swing(op, wall, room_polys)
            if sw_poly is not None and not sw_poly.is_empty:
                swing_polys[oid] = sw_poly
                target_rm = op["swing"].get("opens_into_room_id")
                if target_rm and target_rm != "exterior" and target_rm in room_polys:
                    rpoly = room_polys[target_rm]
                    if not rpoly.buffer(CONTAINMENT_TOLERANCE_MM + (wall["thickness_mm"] / 2.0)).covers(sw_poly):
                        outside = sw_poly.difference(rpoly)
                        if outside.area > 5000.0:
                            self._add(
                                Status.WARNING,
                                "door_swing_clearance",
                                oid,
                                f"Door swing clear arc inside '{target_rm}'",
                                f"Arc protrudes {mm2_to_m2(outside.area)} m² outside '{target_rm}'",
                                "geometry.door_swing",
                                f"Verify hinge_side, side_sign, or width_mm for door '{oid}' opening into '{target_rm}'.",
                                _centroid_mm(seg),
                            )

                for obj_id, obj_poly in obj_polys.items():
                    obj = objects[obj_id]
                    if obj["level_id"] != op["level_id"] or not obj.get("blocks_door_swing", True):
                        continue
                    if sw_poly.intersects(obj_poly):
                        inter = sw_poly.intersection(obj_poly)
                        if inter.area > AREA_OVERLAP_TOLERANCE_MM2:
                            self._add(
                                Status.FAIL,
                                "door_swing_clearance",
                                f"{oid}:{obj_id}",
                                "Door swing clearance free of furniture obstruction",
                                f"Object '{obj_id}' intersects door '{oid}' swing by {mm2_to_m2(inter.area)} m²",
                                "geometry.door_swing_clearance",
                                f"Move object '{obj_id}' outside the swing arc of door '{oid}' or reverse door hinge_side/side_sign.",
                                _centroid_mm(inter),
                                level_id=op["level_id"],
                            )

            # GAP-001: Archway and sliding_door throat clearance against furniture
            if op["kind"] in ("archway", "sliding_door") and dist_mm(wall["start_mm"], wall["end_mm"]) > 0:
                (tx, ty), (nx, ny), _ = _wall_unit_vectors(wall)
                half_t = float(wall.get("thickness_mm", 0)) / 2.0
                reach = half_t + 650.0  # clear passage throat extending 650 mm past each wall face
                p0, p1 = list(seg.coords)[0], list(seg.coords)[-1]
                throat = Polygon([
                    (p0[0] + nx * reach, p0[1] + ny * reach),
                    (p1[0] + nx * reach, p1[1] + ny * reach),
                    (p1[0] - nx * reach, p1[1] - ny * reach),
                    (p0[0] - nx * reach, p0[1] - ny * reach),
                ])
                for obj_id, obj_poly in obj_polys.items():
                    obj = objects[obj_id]
                    if obj["level_id"] != op["level_id"] or not obj.get("blocks_door_swing", True):
                        continue
                    if throat.intersects(obj_poly):
                        inter = throat.intersection(obj_poly)
                        if inter.area > 10_000.0:  # > 0.01 m^2
                            self._add(
                                Status.FAIL,
                                "opening_passage_clearance",
                                f"{oid}:{obj_id}",
                                f"Clear passage throat free of furniture obstruction through '{oid}'",
                                f"Object '{obj_id}' obstructs {op['kind']} '{oid}' throat by {mm2_to_m2(inter.area)} m²",
                                "geometry.opening_passage_clearance",
                                f"Relocate object '{obj_id}' at least 650 mm clear of '{oid}' faces.",
                                _centroid_mm(inter),
                                level_id=op["level_id"],
                            )

            # GAP-005: Sliding/pocket door inside structural or exterior wall
            if op["kind"] == "sliding_door" and wall["wall_type"] in ("load_bearing", "shear", "exterior", "retaining"):
                self._add(
                    Status.WARNING,
                    "structural_pocket_door",
                    f"{oid}:{wid}",
                    f"Pocket/sliding door '{oid}' should not recess inside {wall['wall_type']} wall '{wid}' without engineering verification",
                    f"sliding_door ({op['width_mm']} mm) hosted in {wall['wall_type']} wall '{wid}' ({wall['thickness_mm']} mm)",
                    "discipline.structural_pocket_door",
                    f"Switch '{oid}' to a surface-mounted sliding track or hinged door, relocate to a partition wall, or obtain structural engineer lintel/seismic approval (RPA 2024).",
                    _centroid_mm(seg),
                    level_id=op["level_id"],
                )
            elif op["kind"] == "sliding_door" and wall_len > 0:
                left_run = op["offset_from_start_mm"]
                right_run = wall_len - (op["offset_from_start_mm"] + op["width_mm"])
                if left_run < op["width_mm"] and right_run < op["width_mm"]:
                    self._add(
                        Status.WARNING,
                        "structural_pocket_door",
                        f"{oid}:{wid}",
                        f"Host wall '{wid}' should allow >= {op['width_mm']} mm leaf retraction run on one side of '{oid}'",
                        f"Available runs: start={left_run} mm, end={int(round(right_run))} mm (< {op['width_mm']} mm)",
                        "ergonomics.sliding_door_pocket_run",
                        f"Shift '{oid}' or lengthen '{wid}' to fit the retracted door leaf, or use a hinged/bi-fold door.",
                        _centroid_mm(seg),
                        level_id=op["level_id"],
                    )

        # Overlapping openings on the same wall
        for wid, ops in openings_by_wall.items():
            ops_sorted = sorted(ops, key=lambda o: o["offset_from_start_mm"])
            for a, b in zip(ops_sorted, ops_sorted[1:]):
                a_end = a["offset_from_start_mm"] + a["width_mm"]
                if a_end > b["offset_from_start_mm"]:
                    self._add(
                        Status.FAIL,
                        "opening_wall_host",
                        f"{a['id']}:{b['id']}",
                        "Non-overlapping openings on host wall",
                        f"'{a['id']}' ends at {a_end} mm, overlapping '{b['id']}' starting at {b['offset_from_start_mm']} mm on wall '{wid}'",
                        "geometry.opening_non_overlap",
                        f"Shift offset_from_start_mm of '{b['id']}' to >= {a_end} mm on wall '{wid}'.",
                        level_id=a["level_id"],
                    )

        # Door swing vs door swing collisions (BUG-002 fix: strictly same level_id!)
        op_level_map = {op["id"]: op["level_id"] for op in openings_list}
        sw_items = list(swing_polys.items())
        for i in range(len(sw_items)):
            id1, p1 = sw_items[i]
            lvl1 = op_level_map.get(id1)
            for j in range(i + 1, len(sw_items)):
                id2, p2 = sw_items[j]
                lvl2 = op_level_map.get(id2)
                if lvl1 != lvl2:
                    continue
                if p1.intersects(p2):
                    inter = p1.intersection(p2)
                    if inter.area > 10_000.0:  # > 0.01 m^2
                        self._add(
                            Status.WARNING,
                            "door_swing_clearance",
                            f"{id1}:{id2}",
                            "Door swing arcs on the same level should not collide",
                            f"Swing overlap = {mm2_to_m2(inter.area)} m² on level '{lvl1}'",
                            "geometry.door_swing_collision",
                            f"Flip hinge_side or reposition door '{id1}' or '{id2}' to avoid clash.",
                            _centroid_mm(inter),
                            level_id=lvl1,
                        )

        return swing_polys

    def _check_objects(
        self,
        objects_list: list[dict[str, Any]],
        levels: dict[str, dict[str, Any]],
        rooms: dict[str, dict[str, Any]],
        room_polys: dict[str, Polygon],
        obj_polys: dict[str, Polygon],
    ) -> None:
        by_level: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for obj in objects_list:
            oid = obj["id"]
            if obj["level_id"] not in levels:
                self._add(Status.FAIL, "furniture_obstruction", oid, "Valid level_id", f"Unknown level_id '{obj['level_id']}'", "geometry.references", "Fix object level_id.")
            rid = obj["room_id"]
            if rid not in rooms:
                self._add(Status.FAIL, "furniture_obstruction", oid, "Valid room_id", f"Unknown room_id '{rid}'", "geometry.references", "Fix object room_id.")
                continue
            opoly = obj_polys.get(oid)
            rpoly = room_polys.get(rid)
            if opoly is not None and rpoly is not None:
                if not rpoly.buffer(CONTAINMENT_TOLERANCE_MM).covers(opoly):
                    outside = opoly.difference(rpoly)
                    self._add(
                        Status.FAIL,
                        "furniture_obstruction",
                        oid,
                        f"Object strictly inside room '{rid}'",
                        f"Extends outside '{rid}' by {mm2_to_m2(outside.area)} m²",
                        "geometry.furniture_containment",
                        f"Reposition or resize object '{oid}' inside room '{rid}'.",
                        _centroid_mm(outside),
                    )
                by_level[obj["level_id"]].append(obj)

        for lvl_id, lvl_objs in by_level.items():
            for i in range(len(lvl_objs)):
                o1 = lvl_objs[i]
                p1 = obj_polys[o1["id"]]
                for j in range(i + 1, len(lvl_objs)):
                    o2 = lvl_objs[j]
                    p2 = obj_polys[o2["id"]]
                    if p1.intersects(p2):
                        inter = p1.intersection(p2)
                        if inter.area > AREA_OVERLAP_TOLERANCE_MM2:
                            self._add(
                                Status.FAIL,
                                "furniture_obstruction",
                                f"{o1['id']}:{o2['id']}",
                                "Non-overlapping furniture/objects",
                                f"Overlap area = {mm2_to_m2(inter.area)} m² on level '{lvl_id}'",
                                "geometry.furniture_non_overlap",
                                f"Separate objects '{o1['id']}' and '{o2['id']}'.",
                                _centroid_mm(inter),
                            )

    def _check_stairs(
        self,
        stairs_list: list[dict[str, Any]],
        levels: dict[str, dict[str, Any]],
        rooms: dict[str, dict[str, Any]],
        room_polys: dict[str, Polygon],
        openings_list: list[dict[str, Any]] | None = None,
        walls: dict[str, dict[str, Any]] | None = None,
    ) -> None:
        for st in stairs_list:
            sid = st["id"]
            st_poly, err = _make_polygon(st["polygon_mm"])
            if err:
                self._add(Status.FAIL, "polygon_validity", sid, "Valid stair polygon", err, "geometry.valid_polygon", f"Repair polygon_mm on stair '{sid}'.", level_id=st["from_level_id"])
            fl = levels.get(st["from_level_id"])
            tl = levels.get(st["to_level_id"])
            if fl is None or tl is None:
                self._add(
                    Status.FAIL,
                    "level_consistency",
                    sid,
                    "Valid from_level_id and to_level_id",
                    f"from={st['from_level_id']}, to={st['to_level_id']}",
                    "geometry.stair_levels",
                    f"Reference existing level IDs on stair '{sid}'.",
                )
                continue
            delta = abs(tl["elevation_mm"] - fl["elevation_mm"])
            total_rise = st["risers"] * st["riser_height_mm"]
            if abs(total_rise - delta) > STAIR_ELEV_TOLERANCE_MM:
                self._add(
                    Status.FAIL,
                    "level_consistency",
                    sid,
                    f"risers * riser_height_mm ≈ |elevation delta| ({delta} mm ± {STAIR_ELEV_TOLERANCE_MM} mm)",
                    f"{st['risers']} * {st['riser_height_mm']} = {total_rise} mm",
                    "geometry.stair_rise",
                    f"Adjust risers or riser_height_mm on stair '{sid}' to match {delta} mm level difference.",
                    _centroid_mm(st_poly),
                    level_id=st["from_level_id"],
                )
            # GAP-002: Advisory landing-depth check for full-storey stairs (>= 14 risers)
            span_poly = st_poly
            if st["risers"] >= 14 and st_poly is not None:
                flight_treads = max(1, (st["risers"] // 2) - 1)
                min_u_span = flight_treads * st["tread_depth_mm"] + st["width_mm"]
                min_arrival_margin = 600  # minimum advisory arrival/departure landing inside stairwell
                for rid, rm in rooms.items():
                    if rm["level_id"] == st["from_level_id"] and rm["type"] == "stairwell" and rid in room_polys:
                        if room_polys[rid].buffer(10.0).intersects(st_poly):
                            span_poly = room_polys[rid]
                            break
                minx, miny, maxx, maxy = span_poly.bounds
                major_span = max(maxx - minx, maxy - miny)
                margin = major_span - min_u_span
                if margin < min_arrival_margin:
                    self._add(
                        Status.WARNING,
                        "stair_landing_clearance",
                        sid,
                        f"Stairwell major span >= {min_u_span + min_arrival_margin} mm (U-flight {min_u_span} + arrival landing >= {min_arrival_margin} mm)",
                        f"Major span = {int(round(major_span))} mm (remaining arrival margin ≈ {int(round(margin))} mm)",
                        "ergonomics.stair_landing_clearance",
                        f"Lengthen stairwell or re-proportion flights/treads for '{sid}' to provide full arrival/departure landings (>= stair width advised).",
                        _centroid_mm(st_poly),
                        level_id=st["from_level_id"],
                    )

            # GAP-004: 3D mid-landing slab vs stair-shaft window elevation clash warning
            if st["risers"] >= 14 and span_poly is not None and openings_list and walls:
                z_low = min(fl["elevation_mm"], tl["elevation_mm"])
                z_mid = z_low + delta / 2.0
                landing_slab_t = 200.0  # conservative advisory RC mid-landing slab thickness
                band_lo, band_hi = z_mid - landing_slab_t, z_mid
                for op in openings_list:
                    if op["kind"] != "window" or op["wall_id"] not in walls:
                        continue
                    op_lvl = levels.get(op["level_id"])
                    if op_lvl is None or op["level_id"] not in (st["from_level_id"], st["to_level_id"]):
                        continue
                    wall = walls[op["wall_id"]]
                    seg, _, _ = _opening_segment_and_swing(op, wall, room_polys)
                    # Check whether window lies adjacent to the stair shaft (within wall thickness + 50 mm)
                    tol = float(wall.get("thickness_mm", 0)) / 2.0 + 50.0
                    if not span_poly.buffer(tol).intersects(seg):
                        continue
                    win_lo = float(op_lvl["elevation_mm"] + op["sill_height_mm"])
                    win_hi = win_lo + float(op["height_mm"])
                    if win_lo < band_hi and win_hi > band_lo:
                        self._add(
                            Status.WARNING,
                            "stair_window_clash",
                            f"{sid}:{op['id']}",
                            f"Window '{op['id']}' glazing should clear mid-landing slab Z=[{int(band_lo)}..{int(band_hi)}] mm (verify in stair section)",
                            f"Window Z=[{int(win_lo)}..{int(win_hi)}] mm intersects inferred mid-landing slab Z=[{int(band_lo)}..{int(band_hi)}] mm",
                            "discipline.stair_section_coordination",
                            f"Raise sill/split window '{op['id']}' around Z={int(z_mid)} mm or provide a full-height mullioned curtain frame decoupled from the landing slab (confirm in section).",
                            _centroid_mm(seg),
                            level_id=op["level_id"],
                        )

    def _check_cross_level_wall_continuity(
        self,
        walls_list: list[dict[str, Any]],
        levels: dict[str, dict[str, Any]],
    ) -> None:
        """GAP-003: Flag upper exterior/load-bearing/shear walls lacking lower structural wall support."""
        from shapely.ops import unary_union

        ordered_levels = sorted(levels.values(), key=lambda l: l["index"])
        if len(ordered_levels) < 2:
            return

        structural_types = {"exterior", "load_bearing", "shear", "retaining"}

        def wall_poly(w: dict[str, Any]) -> Polygon | None:
            _, (nx, ny), length = _wall_unit_vectors(w)
            if length == 0:
                return None
            ht = float(w["thickness_mm"]) / 2.0
            sx, sy = float(w["start_mm"][0]), float(w["start_mm"][1])
            ex, ey = float(w["end_mm"][0]), float(w["end_mm"][1])
            return Polygon([
                (sx + nx * ht, sy + ny * ht),
                (ex + nx * ht, ey + ny * ht),
                (ex - nx * ht, ey - ny * ht),
                (sx - nx * ht, sy - ny * ht),
            ])

        walls_by_lvl: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for w in walls_list:
            walls_by_lvl[w["level_id"]].append(w)

        for lower_lvl, upper_lvl in zip(ordered_levels, ordered_levels[1:]):
            lower_polys = [
                wp for w in walls_by_lvl.get(lower_lvl["id"], [])
                if w["wall_type"] in structural_types and (wp := wall_poly(w)) is not None
            ]
            if not lower_polys:
                continue
            support_union = unary_union(lower_polys).buffer(50.0)
            for w in walls_by_lvl.get(upper_lvl["id"], []):
                if w["wall_type"] not in ("exterior", "load_bearing", "shear"):
                    continue
                wp = wall_poly(w)
                if wp is None or wp.area <= 0:
                    continue
                supported_ratio = wp.intersection(support_union).area / wp.area
                if supported_ratio < 0.70:
                    overhang_pct = round((1.0 - supported_ratio) * 100.0, 1)
                    self._add(
                        Status.WARNING,
                        "structural_load_path",
                        w["id"],
                        f"Upper {w['wall_type']} wall aligned >= 70% over lower structural/exterior walls",
                        f"Only {round(supported_ratio * 100.0, 1)}% supported by '{lower_lvl['id']}' ({overhang_pct}% overhang/transfer)",
                        "discipline.structural_load_path",
                        f"Stack wall '{w['id']}' over '{lower_lvl['id']}' load-bearing/exterior walls, or verify transfer beam design with a structural engineer (RPA 2024).",
                        _centroid_mm(wp),
                        level_id=upper_lvl["id"],
                    )

    def _check_adjacencies_and_connectivity(
        self,
        plan: dict[str, Any],
        rooms: dict[str, dict[str, Any]],
        openings: dict[str, dict[str, Any]],
    ) -> None:
        graph: dict[str, set[str]] = defaultdict(set)
        passable_kinds = {"door", "double_door", "sliding_door", "archway"}
        entry_nodes: set[str] = set()

        for op in openings.values():
            if op["kind"] not in passable_kinds:
                continue
            c = op["connects_room_ids"]
            if len(c) == 2:
                a, b = c[0], c[1]
                graph[a].add(b)
                graph[b].add(a)
                if "exterior" in (a, b):
                    other = b if a == "exterior" else a
                    entry_nodes.add(other)
            elif len(c) == 1 and op.get("is_exterior"):
                graph["exterior"].add(c[0])
                graph[c[0]].add("exterior")
                entry_nodes.add(c[0])

        # Link stairwells across connected levels if present
        stairs = plan.get("stairs", [])
        for st in stairs:
            fl_stairs = [r["id"] for r in rooms.values() if r["type"] == "stairwell" and r["level_id"] == st["from_level_id"]]
            tl_stairs = [r["id"] for r in rooms.values() if r["type"] == "stairwell" and r["level_id"] == st["to_level_id"]]
            for a in fl_stairs:
                for b in tl_stairs:
                    graph[a].add(b)
                    graph[b].add(a)

        # BFS reachability from exterior
        visited: set[str] = set()
        if "exterior" in graph or entry_nodes:
            q: deque[str] = deque(["exterior"] if "exterior" in graph else list(entry_nodes))
            visited.update(q)
            while q:
                curr = q.popleft()
                for nxt in graph.get(curr, ()):
                    if nxt not in visited:
                        visited.add(nxt)
                        q.append(nxt)

            for rid, rm in rooms.items():
                if rm.get("is_exterior"):
                    continue
                if rid not in visited:
                    self._add(
                        Status.FAIL,
                        "circulation_connectivity",
                        rid,
                        "Every interior room reachable from exterior via passable openings/stairs",
                        f"Room '{rid}' on level '{rm['level_id']}' is disconnected from exterior entry",
                        "geometry.circulation_connectivity",
                        f"Add a door/archway connecting '{rid}' to the circulation graph (or stairwell across levels).",
                    )
        else:
            self._add(
                Status.FAIL,
                "circulation_connectivity",
                "plan",
                "At least one exterior entry door connecting to interior rooms",
                "No exterior passable opening found",
                "geometry.circulation_connectivity",
                "Add an exterior door opening with connects_room_ids containing 'exterior' and the entry room.",
            )

        # Explicit adjacency checks
        for adj in plan.get("adjacencies", []):
            a, b = adj["from_room_id"], adj["to_room_id"]
            if a not in rooms or b not in rooms:
                self._add(
                    Status.FAIL,
                    "adjacency",
                    adj["id"],
                    "Valid room IDs in adjacency rule",
                    f"from={a}, to={b}",
                    "geometry.references",
                    f"Fix room IDs in adjacency '{adj['id']}'.",
                )
                continue
            connected = b in graph.get(a, set())
            rel = adj["relation"]
            sev = Status.FAIL if adj["priority"] == "hard" else Status.WARNING
            if rel in ("required_door", "direct_open") and not connected:
                self._add(
                    sev,
                    "adjacency",
                    adj["id"],
                    f"Direct passable connection ({rel}) between '{a}' and '{b}'",
                    f"No door/opening links '{a}' and '{b}'",
                    f"program.adjacency.{adj['priority']}",
                    f"Add a passable opening linking '{a}' and '{b}', or revise adjacency requirement.",
                )
            elif rel == "separated" and connected:
                self._add(
                    sev,
                    "adjacency",
                    adj["id"],
                    f"Rooms '{a}' and '{b}' must NOT share a direct door",
                    f"Direct opening exists between '{a}' and '{b}'",
                    f"program.adjacency.{adj['priority']}",
                    f"Remove direct opening between '{a}' and '{b}' and route through circulation.",
                )
            elif rel == "avoid_visual" and connected:
                self._add(
                    Status.WARNING,
                    "adjacency_privacy",
                    adj["id"],
                    f"Visual separation advised between '{a}' and '{b}'",
                    f"Direct opening connects '{a}' and '{b}'",
                    f"program.adjacency.{adj['priority']}",
                    f"Consider offsetting doors or inserting a vestibule/screen between '{a}' and '{b}'.",
                )

    def _check_program_completeness(self, plan: dict[str, Any]) -> None:
        prog = plan.get("program")
        if not prog:
            return
        counts = Counter(rm["type"] for rm in plan["rooms"])
        for req in prog.get("required_rooms", []):
            rtype = req["type"]
            needed = req["min_count"]
            actual = counts.get(rtype, 0)
            if actual < needed:
                self._add(
                    Status.FAIL,
                    "program_completeness",
                    rtype,
                    f"At least {needed} room(s) of type '{rtype}'",
                    f"Found {actual}",
                    "program.required_rooms",
                    f"Add {needed - actual} more room(s) of type '{rtype}'.",
                )

    def _compute_metrics(
        self,
        plan: dict[str, Any],
        site_poly: Polygon | None,
        room_polys: dict[str, Polygon],
    ) -> dict[str, Any]:
        room_areas_m2: dict[str, float] = {}
        habitable_mm2 = 0.0
        circulation_mm2 = 0.0
        horiz_circ_mm2 = 0.0
        stairwell_mm2 = 0.0
        total_interior_mm2 = 0.0
        by_level_mm2: dict[str, float] = defaultdict(float)

        for rm in plan["rooms"]:
            poly = room_polys.get(rm["id"])
            if poly is None:
                continue
            area = poly.area
            room_areas_m2[rm["id"]] = mm2_to_m2(area)
            if rm.get("is_exterior"):
                continue
            total_interior_mm2 += area
            by_level_mm2[rm["level_id"]] += area
            if rm.get("is_habitable"):
                habitable_mm2 += area
            if rm["type"] == "stairwell":
                stairwell_mm2 += area
            if rm.get("zone") == "circulation" or rm["type"] in ("corridor", "hall", "entry_foyer"):
                circulation_mm2 += area
                if rm["type"] != "stairwell":
                    horiz_circ_mm2 += area

        site_area = mm2_to_m2(site_poly.area) if (site_poly is not None and site_poly.is_valid) else None
        hab_m2 = mm2_to_m2(habitable_mm2)
        circ_m2 = mm2_to_m2(circulation_mm2)
        circ_ratio = round((circulation_mm2 / habitable_mm2) * 100.0, 2) if habitable_mm2 > 0 else 0.0
        horiz_pct_net = round((horiz_circ_mm2 / total_interior_mm2) * 100.0, 2) if total_interior_mm2 > 0 else 0.0

        return {
            "site_area_m2": site_area,
            "total_net_interior_area_m2": mm2_to_m2(total_interior_mm2),
            "total_habitable_area_m2": hab_m2,
            "circulation_area_m2": circ_m2,
            "horizontal_circulation_area_m2": mm2_to_m2(horiz_circ_mm2),
            "horizontal_circulation_pct_of_net": horiz_pct_net,
            "stairwell_area_m2": mm2_to_m2(stairwell_mm2),
            "circulation_to_habitable_pct": circ_ratio,
            "area_by_level_m2": {k: mm2_to_m2(v) for k, v in by_level_mm2.items()},
            "room_areas_m2": room_areas_m2,
        }

    def _check_rulepacks(
        self,
        plan: dict[str, Any],
        metrics: dict[str, Any],
        room_polys: dict[str, Polygon],
        levels: dict[str, dict[str, Any]],
        plan_dir: Path | None = None,
    ) -> list[dict[str, Any]]:
        rp_summary: list[dict[str, Any]] = []
        project = plan["project"]
        rooms = {rm["id"]: rm for rm in plan["rooms"]}

        for ref in plan.get("rulepacks", []):
            rp_path = Path(ref["path"])
            if not rp_path.is_absolute():
                candidate = (plan_dir / rp_path) if plan_dir else (self.root / rp_path)
                rp_path = candidate if candidate.exists() else (self.root / rp_path)

            if not rp_path.exists():
                self._add(
                    Status.FAIL,
                    "rulepack_load",
                    ref["id"],
                    f"Existing rulepack file at '{ref['path']}'",
                    "File not found",
                    ref["id"],
                    f"Restore rulepack file '{ref['path']}' or update rulepacks[].path.",
                )
                rp_summary.append({"id": ref["id"], "status": "MISSING", "applied": 0, "skipped_out_of_scope": 0, "not_checked": 0})
                continue

            rp_data, errs = load_rulepack(rp_path, schema_path=self.root / "schemas" / "rulepack.schema.json")
            if errs:
                self._add(
                    Status.FAIL,
                    "rulepack_load",
                    ref["id"],
                    "Valid rulepack JSON matching schemas/rulepack.schema.json",
                    "; ".join(errs[:3]),
                    ref["id"],
                    f"Fix schema errors in '{rp_path}'.",
                )
                rp_summary.append({"id": ref["id"], "status": "INVALID", "applied": 0, "skipped_out_of_scope": 0, "not_checked": 0})
                continue

            applied = 0
            skipped = 0
            not_checked = 0
            confirmed = bool(ref.get("applicability_confirmed", False))

            for rule in rp_data.get("rules", []):
                applies, reason = rule_applies(rule, project, confirmed)
                if not applies:
                    skipped += 1
                    continue

                vstatus = rule["verification_status"]
                ctype = rule["check_type"]
                rid = rule["rule_id"]
                src = f"{rule['regulation_name']} ({rule['article_or_section']})"
                is_mandatory = rule["classification"] == "mandatory"
                fail_sev = Status.FAIL if is_mandatory else Status.WARNING

                if vstatus != "VERIFIED_PRIMARY_SOURCE" or ctype in ("manual_or_specialist", "simulation_required", "local_pos_input_required"):
                    not_checked += 1
                    self._add(
                        Status.NOT_CHECKED,
                        "regulatory_rule",
                        rid,
                        f"{src}: {rule.get('applicability_conditions', '')}",
                        f"Status={vstatus}, check_type={ctype}",
                        src,
                        rule.get("notes") or "Verify primary official source or delegate to specialist engineer/simulation.",
                    )
                    continue

                applied += 1
                val = rule.get("numeric_value")
                if ctype == "min_room_area_m2" and val is not None:
                    rtypes = set(rule.get("room_types", []))
                    for room_id, rm in rooms.items():
                        if rm["type"] in rtypes and room_id in room_polys:
                            actual = mm2_to_m2(room_polys[room_id].area)
                            if actual < float(val):
                                self._add(
                                    fail_sev,
                                    "regulatory_rule",
                                    room_id,
                                    f"Area >= {val} m² ({rid})",
                                    f"Area = {actual} m²",
                                    src,
                                    f"Increase net area of '{room_id}' by at least {round(float(val) - actual, 2)} m².",
                                    _centroid_mm(room_polys[room_id]),
                                )
                elif ctype == "min_circulation_ratio_pct" and val is not None:
                    actual_pct = metrics["circulation_to_habitable_pct"]
                    if actual_pct < float(val):
                        self._add(
                            fail_sev,
                            "regulatory_rule",
                            "plan",
                            f"Circulation ratio >= {val}% of habitable area ({rid})",
                            f"Circulation ratio = {actual_pct}%",
                            src,
                            f"Increase circulation/dégagement net area to reach >= {val}% where this rule applies.",
                        )
                elif ctype == "exact_clear_height_mm" and val is not None:
                    for lvl in levels.values():
                        if lvl["clear_height_mm"] != int(val):
                            self._add(
                                fail_sev,
                                "regulatory_rule",
                                lvl["id"],
                                f"clear_height_mm == {int(val)} mm ({rid})",
                                f"clear_height_mm = {lvl['clear_height_mm']} mm",
                                src,
                                f"Set clear_height_mm on '{lvl['id']}' to {int(val)} mm.",
                            )
                elif ctype == "min_clear_height_mm" and val is not None:
                    for lvl in levels.values():
                        if lvl["clear_height_mm"] < int(val):
                            self._add(
                                fail_sev,
                                "regulatory_rule",
                                lvl["id"],
                                f"clear_height_mm >= {int(val)} mm ({rid})",
                                f"clear_height_mm = {lvl['clear_height_mm']} mm",
                                src,
                                f"Increase clear_height_mm on '{lvl['id']}' to >= {int(val)} mm.",
                            )
                elif ctype == "min_room_width_mm" and val is not None:
                    rtypes = set(rule.get("room_types", []))
                    for room_id, rm in rooms.items():
                        if rm["type"] in rtypes and room_id in room_polys:
                            minx, miny, maxx, maxy = room_polys[room_id].bounds
                            narrow = min(maxx - minx, maxy - miny)
                            if narrow < float(val):
                                self._add(
                                    fail_sev,
                                    "regulatory_rule",
                                    room_id,
                                    f"Minimum room dimension >= {int(val)} mm ({rid})",
                                    f"Bounding box minor dimension = {int(round(narrow))} mm",
                                    src,
                                    f"Widen '{room_id}' to >= {int(val)} mm.",
                                    _centroid_mm(room_polys[room_id]),
                                )

            rp_summary.append(
                {
                    "id": ref["id"],
                    "version": rp_data.get("version"),
                    "applicability_confirmed": confirmed,
                    "status": "CHECKED" if applied > 0 or not_checked > 0 else "OUT_OF_SCOPE",
                    "applied": applied,
                    "skipped_out_of_scope": skipped,
                    "not_checked": not_checked,
                }
            )

        return rp_summary

    def _record_core_passes(self) -> None:
        failed_checks = {f.check_name for f in self._findings if f.severity == Status.FAIL}
        core_checks = [
            ("schema_validity", "schemas/plan.schema.json", "Plan conforms to JSON Schema v1.0.0"),
            ("unique_ids", "geometry.unique_ids", "All entity identifiers are globally unique"),
            ("polygon_validity", "geometry.valid_polygon", "All polygons closed, integer-mm, and valid"),
            ("level_consistency", "geometry.level_consistency", "Level elevations and stair rise consistent"),
            ("site_containment", "geometry.site_containment", "Rooms and walls contained within site boundary"),
            ("room_overlap", "geometry.room_non_overlap", "No overlapping rooms on the same level"),
            ("wall_consistency", "geometry.wall_length", "All wall segments and references valid"),
            ("opening_wall_host", "geometry.opening_bounds", "All openings fit cleanly inside host walls"),
            ("door_swing_clearance", "geometry.door_swing_clearance", "No furniture blocks door swing arcs"),
            ("opening_passage_clearance", "geometry.opening_passage_clearance", "Archway and sliding-door throats clear of furniture"),
            ("furniture_obstruction", "geometry.furniture_non_overlap", "Furniture contained and non-overlapping"),
            ("circulation_connectivity", "geometry.circulation_connectivity", "All interior rooms reachable from exterior entry"),
        ]
        for cname, src, msg in core_checks:
            if cname not in failed_checks:
                self._add(
                    Status.PASS,
                    cname,
                    "plan",
                    msg,
                    "Verified deterministically",
                    src,
                    "No action required.",
                )

    def _add_specialist_not_checked(self, plan: dict[str, Any]) -> None:
        needs_daylight = any(rm.get("requires_daylight") for rm in plan["rooms"])
        if needs_daylight:
            self._add(
                Status.NOT_CHECKED,
                "daylight_simulation",
                "plan",
                "Dedicated daylight factor / solar exposure simulation",
                "2D geometry validator cannot certify daylight or thermal performance",
                "discipline.environmental_simulation",
                "Run dedicated daylight/solar/thermal simulation (e.g., Radiance/EnergyPlus) before certifying performance.",
            )
        self._add(
            Status.NOT_CHECKED,
            "structural_engineering",
            "plan",
            "Qualified structural engineer review (e.g., RPA 2024 seismic analysis in Algeria)",
            "Architectural layout validation does not verify structural sizing or seismic compliance",
            "discipline.structural_rpa2024",
            "Submit validated geometry to a civil/structural engineer for RPA 2024 & DTR verification.",
        )

    def _finalize(
        self,
        plan: dict[str, Any],
        plan_path: str,
        metrics: dict[str, Any],
        rulepack_summary: list[dict[str, Any]],
    ) -> ValidationReport:
        counts = {
            "PASS": 0,
            "FAIL": 0,
            "WARNING": 0,
            "NOT_CHECKED": 0,
        }
        for f in self._findings:
            counts[f.severity.value] += 1

        if counts["FAIL"] > 0:
            overall = Status.FAIL
            compliance = ComplianceStatus.GEOMETRY_FAILED
        elif counts["NOT_CHECKED"] > 0:
            overall = Status.NOT_CHECKED
            compliance = ComplianceStatus.GEOMETRY_VALID_WITH_UNCHECKED
        else:
            overall = Status.PASS
            compliance = ComplianceStatus.VERIFIED_AGAINST_ACTIVE_RULES

        return ValidationReport(
            plan_path=plan_path,
            schema_version=str(plan.get("schema_version", "unknown")),
            project_id=plan.get("project", {}).get("id") if isinstance(plan.get("project"), dict) else None,
            overall_status=overall,
            compliance_status=compliance,
            summary=counts,
            metrics=metrics,
            findings=self._findings,
            rulepack_summary=rulepack_summary,
        )
