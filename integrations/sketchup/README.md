# SketchUp Ruby API Integration (SPECIFICATION ONLY — UNTESTED)

> **Status: NOT IMPLEMENTED / UNTESTED.** Direct `.skp` export is NOT operational in ARCHI_AI V1.0.

## Planned Architecture
A future SketchUp Ruby extension (`archi_ai_importer.rb`) will consume a **validated** `.plan.json` file (integer `mm`, `+X` East, `+Y` North, `+Z` Up) and construct grouped 3D geometry inside SketchUp using `Sketchup::Model`:

1. Read `units` and assert `"mm"` (`1.mm` helper in SketchUp Ruby API converts accurately to SketchUp's internal inches).
2. Create one `Tag` (Layer) per architectural category (`A-WALL-EXT`, `A-WALL-INT`, `A-SLAB`, `A-DOOR`, `A-WINDOW`, `A-STAIR`, `A-FURN`).
3. Extrude each wall centerline segment buffered by `thickness_mm` to `height_mm` or `level.clear_height_mm`, positioned at `level.elevation_mm`.
4. Subtract hosted `openings[]` bounding prisms using `offset_from_start_mm`, `width_mm`, `sill_height_mm`, and `height_mm`.
5. Build floor slabs from level room envelopes and stair solids from `stairs[]`.

See `sketchup_exporter_spec.rb.template` for the draft interface contract. Testing requires a licensed/local SketchUp desktop installation with Ruby Console access.
