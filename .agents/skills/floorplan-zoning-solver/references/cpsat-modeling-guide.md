# OR-Tools CP-SAT Modeling Guide

Use `scripts/solve_layout.py` for automated rectangular room packing on an integer-mm grid (default `grid_mm = 100`, `wall_gap_mm = 100`).

## Input JSON Shape
```json
{
  "envelope_width_mm": 12000,
  "envelope_depth_mm": 10000,
  "grid_mm": 100,
  "wall_gap_mm": 200,
  "rooms": [
    {
      "id": "rm_living",
      "name": "Living Room",
      "zone": "semi_public",
      "min_width_mm": 3600,
      "min_area_m2": 24.0,
      "max_aspect_ratio": 2.2,
      "prefer_edge": "south"
    }
  ],
  "adjacencies": [["rm_living", "rm_kitchen"]]
}
```

## Interpreting Statuses
- `OPTIMAL` / `FEASIBLE`: Convert returned `rooms[].polygon_mm` into `.plan.json`, add centerline walls inside the reserved `wall_gap_mm` bands, add openings/furniture, and run `scripts/validate_plan.py`.
- `INFEASIBLE`: Do NOT fabricate coordinates. Reduce requested areas/counts, adjust `wall_gap_mm`, or ask the client to expand the envelope / add another floor.
- `UNKNOWN`: Increase `--time-limit` or coarsen `grid_mm` (e.g., `200`).
