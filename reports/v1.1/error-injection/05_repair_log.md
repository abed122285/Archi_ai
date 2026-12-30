# Phase 4 — Error Injection Self-Correction Repair Log

- **Agent Role:** `self` (fallback for V1.0 BUG-001 on `spatial-designer`, following `floorplan-zoning-solver` workflow)
- **Corrupted Input:** `reports/v1.1/error-injection/01_corrupted_villa_001.plan.json` (unchanged; note filename has `villa_001`, matching `plan_path` in `02_corrupted_validation.json`)
- **Baseline Validator Report:** `reports/v1.1/error-injection/02_corrupted_validation.json` (`FAIL=13`, `WARNING=1`, `PASS=4`, `NOT_CHECKED=8`)
- **Repaired Output:** `reports/v1.1/error-injection/03_repaired_villa_01.plan.json`
- **Final Validator Report:** `reports/v1.1/error-injection/04_repaired_validation.json`
- **Iterations Used:** **1** (of maximum allowed **2**)
- **Isolation Check:** Did not read, inspect, or copy `reports/v1.1/villa-001-e2e/04_villa_01_candidate.plan.json`, `examples/`, or `benchmarks/`. No V1.0 source files or corrupted input files were modified.

## Errors Resolved (`ERR-0001` – `ERR-0015`)

Note: Finding IDs `NC-0003` (`setback_compliance`, `NOT_CHECKED`) and `WARN-0007` (`door_swing_collision`, `WARNING`) are non-`FAIL` findings in `02_corrupted_validation.json`. All 13 `FAIL` findings were resolved by 7 minimal, integer-mm edits:

| Error ID | Check / Object | Root Cause | Exact Integer-mm Edit Made |
| --- | --- | --- | --- |
| `ERR-0001` | `level_consistency` / `lvl_f1` | `floor_to_floor_mm=2950` != `clear_height_mm (2900) + slab_thickness_mm (300) = 3200` | `levels[lvl_f1].floor_to_floor_mm`: `2950` -> `3200` (`+250 mm`) |
| `ERR-0002` | `site_containment` / `rm_bed2` | `rm_bed2` shifted east out of `[0, 18000] x [0, 15000]` site (`x=[16400, 19900]`) | `rooms[rm_bed2].polygon_mm`: translated `dx = -10500 mm`, `dy = 0 mm` (`x=[16400, 19900]` -> `x=[5900, 9400]`, `y=[8000, 12100]` unchanged), aligning net room faces to `w_f1_ext_w_bed2` (`5900`), `w_f1_spine` (`9400`), `w_f1_master_bed2` (`8000`), and `w_f1_ext_n` (`12100`). Area preserved at `14.35 m²`. |
| `ERR-0004` | `room_overlap` / `rm_salon:rm_kitchen` | `rm_kitchen` (`y=[7700, 10900]`) overlapped `rm_salon` (`y=[3900, 8700]`) by `5.0 m²` | `rooms[rm_kitchen].polygon_mm`: translated `dx = 0 mm`, `dy = +1200 mm` (`y=[7700, 10900]` -> `y=[8900, 12100]`, `x=[4400, 9400]` unchanged), leaving the `200 mm` load-bearing wall `w_gf_salon_kit` (`y=[8700, 8900]`) between net room polygons and matching `w_gf_ext_n` interior face (`12100`). Area preserved at `16.0 m²`. |
| `ERR-0005` | `opening_wall_host` / `op_win_salon_s` | On `w_gf_ext_s` (length `9800 mm`), `offset=9500 + width=2400 = 11900 mm` | `openings[op_win_salon_s].offset_from_start_mm`: `9500` -> `1600` (`width_mm=2400` unchanged; wall offset span `[1600, 4000]`, world `x=[5700, 8100]`, centered symmetrically inside `rm_salon` `x=[4400, 9400]` with `1300 mm` piers each side and `2400 mm` gap before `op_win_foyer_s`). |
| `ERR-0006` | `door_swing_clearance` / `op_door_main:obj_injected_blocker` | `500 x 500 mm` cabinet at `[12450, 3950]..[12950, 4450]` blocked `op_door_main` swing (`[12200, 3900]..[13200, 4900]`) | `objects[obj_injected_blocker].polygon_mm`: relocated (preserved, not deleted) `dx = +600 mm`, `dy = +1300 mm` to `[13050, 5250]..[13550, 5750]` in the NE corner of `rm_foyer` (`350 mm` north of `op_door_main` swing, `1550 mm` east of `obj_console_foyer`, `50 mm` off north/east walls). |
| `ERR-0008` | `furniture_obstruction` / `obj_kitchen_counter_n` | Counter (`y=[11400, 12050]`) fell outside shifted `rm_kitchen` (`y_max=10900`) | Resolved by `rm_kitchen` `dy = +1200 mm` edit (`ERR-0004`); counter strictly inside `[4400, 9400] x [8900, 12100]`. |
| `ERR-0009` | `furniture_obstruction` / `obj_kitchen_counter_w` | Counter (`y=[9100, 11350]`) fell outside shifted `rm_kitchen` (`y_max=10900`) | Resolved by `rm_kitchen` `dy = +1200 mm` edit (`ERR-0004`); counter strictly inside `[4400, 9400] x [8900, 12100]`. |
| `ERR-0010` | `furniture_obstruction` / `obj_bed_bed2` | Bed (`x=[5950, 7950]`) fell outside shifted `rm_bed2` (`x_min=16400`) | Resolved by `rm_bed2` `dx = -10500 mm` edit (`ERR-0002`); bed strictly inside `[5900, 9400] x [8000, 12100]`. |
| `ERR-0011` | `furniture_obstruction` / `obj_desk_bed2` | Desk (`x=[6600, 7800]`) fell outside shifted `rm_bed2` (`x_min=16400`) | Resolved by `rm_bed2` `dx = -10500 mm` edit (`ERR-0002`); desk strictly inside `[5900, 9400] x [8000, 12100]`. |
| `ERR-0012` | `furniture_obstruction` / `obj_wardrobe_bed2` | Wardrobe (`x=[8750, 9350]`) fell outside shifted `rm_bed2` (`x_min=16400`) | Resolved by `rm_bed2` `dx = -10500 mm` edit (`ERR-0002`); wardrobe strictly inside `[5900, 9400] x [8000, 12100]`. |
| `ERR-0013` | `level_consistency` / `st_main` | `14 * 160 = 2240 mm` != level elevation delta `3200 mm` | `stairs[st_main].risers`: `14` -> `20` (`+6` risers; `20 * 160 = 3200 mm`, matching `rm_stair_gf.notes`; Blondel `2R + T = 620 mm`). |
| `ERR-0014` | `circulation_connectivity` / `rm_bed2` | No door linked `rm_bed2` on `lvl_f1` to the circulation graph | Added `openings[op_door_bed2]` on `w_f1_spine` (`start=[9500, 5900]`, `end=[9500, 12100]`): `level_id="lvl_f1"`, `kind="door"`, `offset_from_start_mm=2350`, `width_mm=900`, `height_mm=2150`, `sill_height_mm=0`, `connects_room_ids=["rm_hall_f1", "rm_bed2"]`, `is_exterior=false`, `swing={hinge_side:"start", opens_into_room_id:"rm_bed2", angle_deg:90, clear_arc_radius_mm:900, side_sign:1}` (world `y=[8250, 9150]`, swing bounds `[8500, 8250]..[9400, 9150]`, `551.5 mm` clear of `obj_wardrobe_bed2`, `890.3 mm` clear of `obj_bed_bed2`). |
| `ERR-0015` | `adjacency` / `adj_hall_bed2` | Required hard door adjacency `rm_hall_f1` <-> `rm_bed2` had no opening | Resolved by adding `openings[op_door_bed2]` (`ERR-0014`). |

## Invariant Preservation Check

- **Rooms:** `11` -> `11` (all IDs and net areas unchanged; total net interior `129.83 m²`).
- **Walls:** `21` -> `21` (unchanged).
- **Openings:** `25` -> `26` (`op_door_bed2` added; none deleted).
- **Objects / Furniture:** `21` -> `21` (none deleted, including `obj_injected_blocker` which was relocated safely).
- **Hard Privacy Adjacency:** `adj_privacy_salon_master` (`rm_salon` GF <-> `rm_master` F1, `relation="separated"`) preserved verbatim; no cross-level/direct opening connects them.
- **Units & Types:** All linear geometry fields verified as integer millimeters (`mm`).

## Final Validator Summary

Command:
`uv run python scripts/validate_plan.py --input reports/v1.1/error-injection/03_repaired_villa_01.plan.json --output reports/v1.1/error-injection/04_repaired_validation.json`

- **Exit code:** `0`
- **Overall Status:** `NOT_CHECKED`
- **Compliance Status:** `GEOMETRY_VALID_WITH_UNCHECKED`
- **Counts:** `PASS=11`, `FAIL=0`, `WARNING=1`, `NOT_CHECKED=8`
- **Rulepack Status:** `dz-lpa-2018` = `OUT_OF_SCOPE` (`applicability_confirmed=false`, skipped `4`); `dz-rpa-2024-ref`, `dz-urbanism-dtr-index`, and `intl-ergonomics-advisory` = `CHECKED` (with `NOT_CHECKED` specialist/primary-source items intact).

## Trade-offs & Residual Warnings

1. **`WARN-0002` (formerly `WARN-0007`) — Cross-level false-positive door swing collision (`op_door_wc_gf:op_door_bath_f1`, `0.5 m²`):** Left unmodified intentionally. `op_door_wc_gf` is on `lvl_gf` (`elevation_mm=0`) and `op_door_bath_f1` is stacked directly above it on `lvl_f1` (`elevation_mm=3200`). `src/archi_ai/validator.py` lines 655–672 compare `swing_polys` across all levels without checking `level_id` equality. Altering a clean wet-area stacked door layout solely to suppress this V1.0 validator bug was avoided; V1.0 validator source was not modified per isolation rules.
2. **`obj_injected_blocker` preservation vs removal:** Rather than deleting `obj_injected_blocker` (`label: "Injected Blocker"`), it was relocated to `[13050, 5250]..[13550, 5750]` inside `rm_foyer` to strictly honor zero silent furniture deletion. A human architect should confirm whether this cabinet belongs in the final foyer design or should be removed.
3. **`op_win_salon_s` horizontal alignment:** Window was centered on `rm_salon` (`x=[5700, 8100]`, midpoint `6900`) rather than aligning directly below `op_win_master_s` on F1 (`x=[5200, 7000]`). Facade composition / mullion alignment with F1 can be refined during schematic elevation review.
4. **Honest `NOT_CHECKED` & Draft Status:** `project.design_status` remains `"draft_unvalidated"` because all 8 `NOT_CHECKED` items remain open (`NC-0001` POS/PDAU setbacks, `NC-0003` RPA 2024 structural engineering, `NC-0004` Certificat d'Urbanisme / POS extract, `NC-0005` CNERIB DTR primary editions, `NC-0006` daylight simulation, `NC-0007` Neufert corridor advisory verification, `NC-0019` daylight/solar/thermal simulation, `NC-0020` structural engineering review). Human architect and licensed engineer approval is required before permit or construction use.
