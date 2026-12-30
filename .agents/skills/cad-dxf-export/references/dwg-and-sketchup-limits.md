# Native DWG & SketchUp Integration Status

## AutoCAD DWG
- `ezdxf` creates and audits **editable DXF** files only. AutoCAD opens DXF natively and can save as `.dwg`.
- Automated headless `.dwg` conversion requires AutoCAD Console (`accoreconsole`) or a separately installed external converter (e.g., ODA File Converter), **neither of which is bundled or verified in ARCHI_AI V1.0**.

## SketchUp (3D)
- See `integrations/sketchup/README.md` for the planned SketchUp Ruby API importer interface consuming validated `.plan.json`.
- Status: **SPECIFICATION ONLY — UNTESTED**. Do not report direct `.skp` export as operational.
