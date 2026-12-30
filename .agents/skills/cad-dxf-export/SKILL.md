---
name: cad-dxf-export
description: >-
  Exports validated ARCHI_AI `.plan.json` layouts to editable AutoCAD DXF R2018
  files (millimeter units, A-* layers, door/window blocks, linear dimensions)
  using ezdxf and runs structural DXF audits. Use when generating CAD drawings,
  SVG companion sheets, or planning DWG/SketchUp deliverable handoffs — not for
  simple yes/no questions already answered in AGENTS.md.
license: MIT
compatibility: >-
  Requires Python 3.12+, ezdxf, shapely, and jsonschema via the `archi-ai`
  package (`archi-export-dxf` / `archi-render-svg`) or MCP `archi.export_dxf`.
metadata:
  author: abed122285
  version: "1.0.0"
  category: architecture
  project: ARCHI_AI
  tiers: "basic,advanced,full"
---

# CAD / DXF Export (`cad-dxf-export`)

## Role and Scope
Transforms validated `.plan.json` geometry into clean, editable AutoCAD-compatible **DXF** drawings (`scripts/export_dxf.py`) accompanied by SVG previews and explicit structural audit metrics.

## Activation Conditions
- A validated `.plan.json` needs technical CAD output for AutoCAD or downstream drafting.
- User requests DXF layers, blocks, dimensions, or a SketchUp handoff specification.

## Required Input
- Validated `.plan.json` (zero `FAIL` findings unless `--force-draft` is explicitly requested).
- Target `level_id` (defaults to lowest level index) and output `.dxf` path.

## Step-by-Step Workflow
1. Verify plan status via `uv run python scripts/validate_plan.py --input path/to/plan.plan.json`.
2. Read [dxf-layer-standard.md](references/dxf-layer-standard.md) if customizing layers, lineweights, or blocks.
3. Run DXF export (automatically runs validation gate + `doc.audit()`):
   `uv run python scripts/export_dxf.py --input path/to/plan.plan.json --output outputs/plan.dxf`
4. Confirm JSON stdout reports `"audit_errors": 0`. If `audit_errors > 0`, diagnose and fix before delivering.
5. Generate parallel visual SVG preview:
   `uv run python scripts/render_svg.py --input path/to/plan.plan.json --output outputs/plan.svg`
6. Read [dwg-and-sketchup-limits.md](references/dwg-and-sketchup-limits.md) whenever the user asks about native `.dwg` or SketchUp 3D generation.

## Hard Constraints
- Export in **millimeters** (`$INSUNITS = 4`, `$MEASUREMENT = 1`).
- Never suppress the validation gate silently; `--force-draft` stamps a visible `DRAFT - UNVALIDATED` watermark.
- Require `audit_errors == 0` from `ezdxf` `doc.audit()` before claiming a clean DXF deliverable.
- **Never promise native `.dwg` export from `ezdxf` alone**, and never claim SketchUp Ruby integration is operational until implemented and tested.

## Soft Preferences
- Pair every DXF export with a parallel SVG visual check sheet.
- Keep text heights legible relative to typical residential print scales (e.g., 1:50 / 1:100 in mm modelspace).

## Common Failure Cases (Gotchas)
- Confusing DXF with proprietary binary DWG format.
- Mixing meters and millimeters in modelspace (`$INSUNITS` mismatch in AutoCAD).
- Forgetting to call `dim.render()` in `ezdxf` (causes missing dimension graphics in some viewers).
- Exporting an unvalidated plan without a draft warning.

## Validation Checklist
- [ ] Pre-export validator passed (or `--force-draft` explicitly authorized).
- [ ] DXF generated in `$INSUNITS = 4` (mm) with `A-*` layers.
- [ ] `ezdxf` `doc.audit()` reported `audit_errors: 0`.
- [ ] Companion SVG preview rendered.
- [ ] Native DWG and SketchUp status stated honestly.

## Expected Output Format
Audited `.dxf` file, parallel `.svg` preview, and export summary JSON containing `dxf_version`, `units`, `layers_count`, `entity_count`, `audit_errors`, `audit_fixes`, `draft_watermark`, and `native_dwg_supported: false`.

## Relevant References
- [DXF Layer Standard](references/dxf-layer-standard.md) — load when inspecting or extending layers/blocks.
- [DWG & SketchUp Integration Limits](references/dwg-and-sketchup-limits.md) — load when asked about `.dwg` or `.skp` output.

## Evaluation Scenarios
See [evals/evals.json](evals/evals.json).

## Standalone Usage Tiers
- **Basic (Skills only):** Specify `A-*` layers, units (`$INSUNITS=4`), block mappings, and honest DXF-vs-DWG handoff caveats (never claim native `.dwg` export without AutoCAD/ODA).
- **Advanced (Python CLI):** Run `uvx --from git+https://github.com/abed122285/Archi_ai.git archi-export-dxf --input plan.json --output out.dxf` and `archi-render-svg` (or `scripts/export_dxf.py` inside the repo).
- **Full Integration (MCP):** Call `archi.render_svg` and `archi.export_dxf` via `archi-mcp`.
