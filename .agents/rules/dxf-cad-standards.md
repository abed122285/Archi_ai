---
trigger: glob
globs: "**/*.dxf, scripts/export_dxf.py, src/archi_ai/dxf_export.py"
description: "CAD/DXF layer naming, millimeter units, audit requirements, and DWG/SketchUp scope rules."
---

# CAD / DXF Export Standards

- Export DXF in millimeters (`$INSUNITS = 4`, `$MEASUREMENT = 1` metric).
- Use consistent `A-*` architectural layers (`A-SITE`, `A-SETBACK`, `A-WALL-EXT`, `A-WALL-INT`, `A-WALL-LOAD`, `A-DOOR`, `A-WINDOW`, `A-ROOM-AREA`, `A-FURN`, `A-STAIR`, `A-DIM`, `A-ANNO-TEXT`, `A-GRID`, `A-NORTH`).
- Always run `doc.audit()` on every generated DXF and fail the export if structural DXF errors > 0.
- Refuse export of plans whose validator status is `FAIL` unless the caller explicitly passes `--force-draft` (which stamps a visible `DRAFT - UNVALIDATED` notice).
- Never claim `ezdxf` exports native AutoCAD `.dwg` files. Native `.dwg` requires AutoCAD or an external dedicated converter (e.g. ODA File Converter, not bundled here).
