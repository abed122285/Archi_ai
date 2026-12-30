"""Optional OR-Tools CP-SAT rectangular zoning solver on an integer-mm grid.

Solves hard spatial constraints first (envelope containment, non-overlap, min
width, min area) and optimizes soft preferences (adjacency proximity, street
frontage alignment) only among feasible layouts.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ortools.sat.python import cp_model


@dataclass
class RoomSpec:
    id: str
    name: str
    zone: str
    min_width_mm: int
    min_area_m2: float
    max_aspect_ratio: float = 2.5
    prefer_edge: str | None = None  # "north" | "south" | "east" | "west"


def solve_rectangular_zoning(
    envelope_width_mm: int,
    envelope_depth_mm: int,
    room_specs: list[RoomSpec],
    adjacencies: list[tuple[str, str]] | None = None,
    grid_mm: int = 100,
    wall_gap_mm: int = 100,
    time_limit_s: float = 5.0,
) -> dict[str, Any]:
    """Solve rectangular room placement inside [0..W] x [0..D] in integer mm."""
    if envelope_width_mm <= 0 or envelope_depth_mm <= 0 or grid_mm <= 0:
        return {"status": "INVALID_INPUT", "reason": "Envelope dimensions and grid_mm must be positive integers."}

    W = envelope_width_mm // grid_mm
    D = envelope_depth_mm // grid_mm
    gap = max(0, wall_gap_mm // grid_mm)

    model = cp_model.CpModel()
    x_vars, y_vars, w_vars, h_vars = {}, {}, {}, {}
    x_ivs, y_ivs = [], []
    cx_vars, cy_vars = {}, {}

    for spec in room_specs:
        min_w = max(1, (spec.min_width_mm + grid_mm - 1) // grid_mm)
        min_area_cells = int(-(-spec.min_area_m2 * 1_000_000 // (grid_mm * grid_mm)))
        if min_w > W or min_w > D:
            return {
                "status": "INFEASIBLE",
                "reason": f"Room '{spec.id}' min_width_mm ({spec.min_width_mm}) exceeds envelope ({envelope_width_mm}x{envelope_depth_mm} mm).",
            }

        x = model.new_int_var(0, W - min_w, f"x_{spec.id}")
        y = model.new_int_var(0, D - min_w, f"y_{spec.id}")
        w = model.new_int_var(min_w, W, f"w_{spec.id}")
        h = model.new_int_var(min_w, D, f"h_{spec.id}")
        x_end = model.new_int_var(min_w, W, f"x_end_{spec.id}")
        y_end = model.new_int_var(min_w, D, f"y_end_{spec.id}")

        model.add(x_end == x + w)
        model.add(y_end == y + h)

        # Area hard constraint: w * h >= min_area_cells
        area_var = model.new_int_var(0, W * D, f"area_{spec.id}")
        model.add_multiplication_equality(area_var, [w, h])
        model.add(area_var >= min_area_cells)

        # Aspect ratio constraint (avoid sliver rooms)
        max_ratio_10 = int(round(spec.max_aspect_ratio * 10))
        model.add(w * 10 <= h * max_ratio_10)
        model.add(h * 10 <= w * max_ratio_10)

        # Reserve wall_gap_mm between rooms in non-overlap intervals
        w_gap = model.new_int_var(min_w, W + gap, f"wg_{spec.id}")
        h_gap = model.new_int_var(min_w, D + gap, f"hg_{spec.id}")
        x_end_g = model.new_int_var(min_w, W + gap, f"xeg_{spec.id}")
        y_end_g = model.new_int_var(min_w, D + gap, f"yeg_{spec.id}")
        model.add(w_gap == w + gap)
        model.add(h_gap == h + gap)
        model.add(x_end_g == x + w_gap)
        model.add(y_end_g == y + h_gap)

        x_ivs.append(model.new_interval_var(x, w_gap, x_end_g, f"ix_{spec.id}"))
        y_ivs.append(model.new_interval_var(y, h_gap, y_end_g, f"iy_{spec.id}"))

        # Doubled centroid (integer) for soft proximity objective
        cx = model.new_int_var(0, 2 * W, f"cx2_{spec.id}")
        cy = model.new_int_var(0, 2 * D, f"cy2_{spec.id}")
        model.add(cx == 2 * x + w)
        model.add(cy == 2 * y + h)

        x_vars[spec.id], y_vars[spec.id] = x, y
        w_vars[spec.id], h_vars[spec.id] = w, h
        cx_vars[spec.id], cy_vars[spec.id] = cx, cy

    # Hard non-overlap constraint
    model.add_no_overlap_2d(x_ivs, y_ivs)

    # Soft objectives (adjacency Manhattan distance + preferred frontage edge)
    obj_terms = []
    for a, b in (adjacencies or []):
        if a in cx_vars and b in cx_vars:
            dx = model.new_int_var(0, 2 * W, f"dx_{a}_{b}")
            dy = model.new_int_var(0, 2 * D, f"dy_{a}_{b}")
            model.add_abs_equality(dx, cx_vars[a] - cx_vars[b])
            model.add_abs_equality(dy, cy_vars[a] - cy_vars[b])
            obj_terms.extend([dx, dy])

    for spec in room_specs:
        if spec.prefer_edge == "south":
            obj_terms.append(y_vars[spec.id] * 2)
        elif spec.prefer_edge == "north":
            obj_terms.append((D - (y_vars[spec.id] + h_vars[spec.id])) * 2)
        elif spec.prefer_edge == "west":
            obj_terms.append(x_vars[spec.id] * 2)
        elif spec.prefer_edge == "east":
            obj_terms.append((W - (x_vars[spec.id] + w_vars[spec.id])) * 2)

    if obj_terms:
        model.minimize(sum(obj_terms))

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit_s
    solver.parameters.num_search_workers = 4
    status_code = solver.solve(model)
    status_name = solver.status_name(status_code)

    if status_code not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return {
            "status": status_name,
            "reason": "No feasible layout satisfies hard area, width, non-overlap, and envelope constraints.",
            "envelope_mm": [envelope_width_mm, envelope_depth_mm],
            "grid_mm": grid_mm,
            "wall_gap_mm": wall_gap_mm,
        }

    placed = []
    for spec in room_specs:
        x0 = solver.value(x_vars[spec.id]) * grid_mm
        y0 = solver.value(y_vars[spec.id]) * grid_mm
        ww = solver.value(w_vars[spec.id]) * grid_mm
        hh = solver.value(h_vars[spec.id]) * grid_mm
        placed.append(
            {
                "id": spec.id,
                "name": spec.name,
                "zone": spec.zone,
                "x0_mm": x0,
                "y0_mm": y0,
                "width_mm": ww,
                "height_mm": hh,
                "area_m2": round((ww * hh) / 1_000_000.0, 2),
                "polygon_mm": [
                    [x0, y0],
                    [x0 + ww, y0],
                    [x0 + ww, y0 + hh],
                    [x0, y0 + hh],
                    [x0, y0],
                ],
            }
        )

    return {
        "status": status_name,
        "envelope_mm": [envelope_width_mm, envelope_depth_mm],
        "grid_mm": grid_mm,
        "wall_gap_mm": wall_gap_mm,
        "objective_value": solver.objective_value if obj_terms else 0,
        "rooms": placed,
    }
