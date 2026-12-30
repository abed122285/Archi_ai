# CAD & 3D Integration (DXF, DWG, SketchUp)

## Editable DXF Export (`ezdxf`) — Operational
Implemented in `src/archi_ai/dxf_export.py` and `scripts/export_dxf.py`:
- Output format: **DXF R2018**, millimeter units (`$INSUNITS = 4`, `$MEASUREMENT = 1`).
- Architectural `A-*` layers (`A-SITE`, `A-SETBACK`, `A-WALL-EXT`, `A-WALL-LOAD`, `A-WALL-INT`, `A-DOOR`, `A-WINDOW`, `A-ROOM-AREA`, `A-FURN`, `A-STAIR`, `A-DIM`, `A-ANNO-TEXT`, `A-NORTH`, `A-DRAFT-WARN`).
- Reusable unit blocks (`DOOR_LEAF_UNIT`, `WINDOW_UNIT`), rendered linear/aligned dimensions, text style `ARCHI_TXT`, North symbol, and title note.
- Validation gate blocks export of `FAIL` plans unless `--force-draft` is passed (adding a `DRAFT - UNVALIDATED` watermark).
- Structural audit via `doc.audit()` runs automatically before reporting success; `audit_errors` must equal `0`.

## Native AutoCAD `.dwg` — Not Bundled
`ezdxf` writes **DXF**, not proprietary binary **DWG**. AutoCAD opens DXF natively and can save as `.dwg`; automated headless `.dwg` conversion requires AutoCAD Console or an external converter (e.g., ODA File Converter), not installed in ARCHI_AI V1.0.

## SketchUp 3D (`.skp`) — Specification Only (Untested)
See `integrations/sketchup/README.md` and `sketchup_exporter_spec.rb.template` for the planned Ruby API interface. No direct `.skp` export is operational yet.
