# Intermediate Geometry Model (`schemas/plan.schema.json`)

The canonical source of truth in ARCHI_AI is JSON conforming to `schemas/plan.schema.json` (`1.0.0`).

## Coordinate Frame & Units
- **Units:** Integer **millimeters (`mm`)** for all coordinates, wall thicknesses, offsets, heights, elevations, and dimensions. Areas are converted to **`m²`** only for reporting (`mm² / 1_000_000`).
- **Frame:** Right-handed Cartesian: `+X` = East, `+Y` = North, `+Z` = Up.
- **Orientation:** `coordinate_system.north_angle_deg` (clockwise angle from `+Y` to true North) and `site_rotation_deg` are stored explicitly.

## Entity Separation (Avoiding Conflicting Geometry)
- **`site`:** Closed parcel `boundary_mm`, `street_frontages[]`, nullable `setbacks_mm` with `source_document`, optional `buildable_envelope_mm`, and `topography` (`survey_status`, `slope_pct`, `elevation_points_mm`).
- **`levels[]`:** Datum-relative `elevation_mm`, `clear_height_mm`, `slab_thickness_mm`, and `floor_to_floor_mm`.
- **`rooms[]`:** Net interior usable polygons (separated from neighboring room polygons by wall thickness), semantic `zone`, `type`, `is_habitable`, `requires_daylight`, and optional `is_exterior`.
- **`walls[]`:** Centerline segment (`start_mm` → `end_mm`) + `thickness_mm` + `wall_type` (`exterior`, `interior`, `load_bearing`, `partition`, `retaining`, `shear`, `parapet`).
- **`openings[]`:** Hosted parametrically on `wall_id` via `offset_from_start_mm`, `width_mm`, `height_mm`, `sill_height_mm`, `connects_room_ids`, and optional door `swing`. Never flattened into `objects[]`.
- **`objects[]`:** Furniture/fixtures with `room_id`, closed `polygon_mm`, and `blocks_door_swing`.
- **`stairs[]`:** Vertical link between `from_level_id` and `to_level_id` with `risers`, `riser_height_mm`, `tread_depth_mm`.
- **`adjacencies[]`:** Explicit `hard` / `soft` topological rules (`required_door`, `direct_open`, `preferred_adjacent`, `separated`, `avoid_visual`).
- **`rulepacks[]`:** Declared regulatory packs with explicit `applicability_confirmed` boolean.
