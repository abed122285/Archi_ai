# Validator Error Remediation Guide

| `check_name` | Typical Root Cause | Fix Procedure |
|---|---|---|
| `schema_validity` | Float coordinate, missing field, invalid enum | Cast geometry to integer `mm`; conform to `schemas/plan.schema.json`. |
| `unique_ids` | Reused ID across rooms/walls/openings | Rename duplicate ID uniquely (prefix by entity type). |
| `polygon_validity` | Unclosed ring or bowtie self-intersection | Repeat first point at end; reorder vertices sequentially. |
| `site_containment` | Room or wall outside `site.boundary_mm` | Shift/shrink geometry inside parcel; re-check wall thickness. |
| `room_overlap` | Net room polygons touch/overlap | Inset adjacent room edges by half the shared wall thickness. |
| `opening_wall_host` | `offset + width > wall_length` or overlapping openings | Shorten/shift opening or extend wall centerline. |
| `door_swing_clearance` | Furniture polygon crosses door swing arc | Move furniture outside arc or invert `hinge_side` / `side_sign`. |
| `circulation_connectivity` | Room unreachable from exterior entry | Add a door/archway to corridor/hall or align stairwell across levels. |
| `level_consistency` | `floor_to_floor != clear_height + slab` or stair rise mismatch | Recompute level elevations or `risers * riser_height_mm`. |
| `regulatory_rule` | Verified applicable rule violated (e.g. LPA Art. 42 on LPA unit) | Adjust room area/circulation, or verify `project.program_type`. |
