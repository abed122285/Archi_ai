# Compatibility Report — `dwg-mcp-server` v0.2.6 vs ARCHI_AI

Evaluation target: `https://github.com/dimitrovakulenko/dwg-mcp-server`
(`v0.2.6`, commit `b037df2`, vendored `third_party/libredwg`, Rust `dwg-worker`,
Python MCP host). Compared against ARCHI_AI V1.0 (`schemas/plan.schema.json`,
`src/archi_ai/validator.py`, `src/archi_ai/dxf_export.py`, `A-*` layers).

## 1. Executive Verdict

**Compatible as an external read/analysis layer for native `.dwg` and `AC1015` (R2000) `.dxf` files.**
**NOT a replacement for `ezdxf` or AutoCAD**, and **must NOT be used blindly to parse `ezdxf`-generated R2010/R2018 (`AC1024`/`AC1032`) DXF files** without converting a temporary read-only copy to `AC1015` (R2000) or reading via `ezdxf` directly.

## 2. Protocol & Runtime Compatibility

| Dimension | Finding | Impact on ARCHI_AI |
| --- | --- | --- |
| MCP transport | `stdio` (`mcp.server.stdio`), negotiated protocol `2024-11-05` | Matches Antigravity `mcpServers.<id>.{command,args,env}` stdio schema |
| Server version metadata | `serverInfo.version` reports `"0.0.0+unknown"` in `v0.2.6` release binary | Pin version via npm/tarball SHA-256 rather than trusting `serverInfo.version` |
| Native platforms | `aarch64-apple-darwin`, `x86_64-apple-darwin`, `aarch64-unknown-linux-gnu`, `x86_64-unknown-linux-gnu`, `x86_64-pc-windows-gnu` | Covers Linux VM, macOS, and Windows workstations |
| Tools exposed (12) | `dwg.list_roots`, `dwg.open_file`, `dwg.close_file`, `dwg.list_types`, `dwg.list_file_types`, `dwg.describe_type`, `dwg.get_objects`, `dwg.query_objects`, `dwg.set_entity_properties`, `dwg.list_render_views`, `dwg.render_view`, `dwg.report_feedback` | Clear read-mostly contract; `dwg.query_objects` requires `typeName` (NOT `types`) |
| Write capability | Verified in `crates/dwg-libredwg/src/schema.rs` (lines 710–733) and live: **ONLY `AcDbBlockReference` (`INSERT`)** supports writes, **ONLY `ins_pt`, `rotation`, `scale`**. Attributed block references are rejected. Changes are **in-memory only** and discarded on `dwg.close_file`. | Cannot create walls, move vertices, edit text, save `.dwg`, or persist revisions |

## 3. Critical Live Discovery: R2010/R2018 DXF String Truncation

When opening ARCHI_AI's `ezdxf` DXF exports in `dwg-mcp-server v0.2.6`:

| File | DXF/DWG Version | Layer Names via `query_objects` | `AcDbText.text_value` | `render_view` Entities | `unsupportedByType` |
| --- | --- | --- | --- | --- | --- |
| `08_villa_01_gf.dxf` | `AC1032` (R2018) | `['0', 'D', 'A', 'A', 'A', 'A']` (**truncated to 1 char**) | `'G'`, `'K'`, `'E'`, `'G'` (**truncated**) | `39` | `AcDbBlockReference: 12`, `AcDbRotatedDimension: 4` |
| `eval_01_rectangular_plot.dxf` | `AC1032` (R2018) | `['0', 'D', 'A', 'A', 'A', 'A']` (**truncated**) | truncated | `32` | `AcDbBlockReference: 11`, `AcDbRotatedDimension: 3` |
| `test_r2010.dxf` | `AC1024` (R2010) | `['0', 'D', 'A', 'A', 'A', 'A']` (**truncated**) | truncated | `39` | `AcDbBlockReference: 12`, `AcDbRotatedDimension: 4` |
| `test_r2000.dxf` | `AC1015` (R2000) | `['0', 'Defpoints', 'A-SITE', 'A-SETBACK', 'A-WALL-EXT', 'A-WALL-LOAD']` (**intact**) | `'Guest Salon (24.00 m2)'`, `'Kitchen (16.00 m2)'`, ... (**intact**) | **`107`** | **`None`** (`fallbacks: {generatedBlock: 4}`) |
| `house_plan.dwg` | native DWG | 60 full names (`'WALL'`, `'DOOR'`, `'TEXTS'`, ...) (**intact**) | Full strings intact | `3666` | `AcDbPolyFaceMesh: 16` (`fallbacks: {degenerateGeometry: 24, generatedBlock: 54}`) |

**Root cause hypothesis (unpatched upstream LibreDWG behavior):** R2007+ (`AC1021+`)
switched internal CAD text handling; LibreDWG's DXF-in parser in this bundled build
truncates R2010/R2018 DXF strings to their first byte/character and fails to resolve
`entity.layer` (defaulting to `"0"`), block definitions, and dimension blocks.

**Operational mitigation for ARCHI_AI:**
- Keep `src/archi_ai/dxf_export.py` exporting `R2018` (`AC1032`) for AutoCAD compatibility (do not break V1.0).
- When auditing ARCHI_AI `.dxf` outputs, prefer `ezdxf` directly (`scripts/inspect_dxf.py` / Python).
- If you must pass a `.dxf` through `dwg-mcp-server`, first save a **temporary read-only copy** as `AC1015` (R2000) inside the authorized root directory.
- For client-supplied native `.dwg` files, open directly via `dwg-mcp-server` and inspect `dwg.render_view` diagnostics (`fallbacks`, `unsupportedByType`, `warnings`) plus sample `AcDbText` / `AcDbLayerTableRecord` strings to verify no truncation occurred.

## 4. Data Model Mapping: DWG/LibreDWG → ARCHI_AI `schemas/plan.schema.json`

| DWG / LibreDWG Concept | ARCHI_AI Target (`plan.schema.json`) | Mapping Status & Gotchas |
| --- | --- | --- |
| `HEADER.INSUNITS` (`0`=unitless, `1`=in, `2`=ft, `4`=mm, `5`=cm, `6`=m) | Canonical **integer millimeters (`mm`)** | **Mandatory conversion!** Live tests showed `house_plan.dwg` is `INSUNITS=1` (inches, ×25.4) and `blocks_and_tables_-_metric.dwg` is `INSUNITS=6` (meters, ×1000). `INSUNITS=0` must be flagged `NOT_CHECKED`, never assumed mm. |
| `AcDbEntity.properties.layer` | `A-*` layer classification (`A-WALL-EXT`, `A-DOOR`, etc.) | **Gotcha verified live:** returns **hex handle** (e.g. `"96"`, `"258"`), NOT layer name! Must join against `AcDbLayerTableRecord` (`handle → name`). |
| `AcDbEntity.handle` (uppercase hex) | Stable entity `id` (`rm_*`, `w_*`, `op_*`, `obj_*`) | Hex handles are unique **per file** only; prefix with source filename hash on import and never treat as semantic architectural IDs without human/heuristic confirmation. |
| `AcDbPolyline` / `AcDb2dPolyline` / `AcDbLine` | `walls[]`, `rooms[].polygon`, `site.boundary` | Raw CAD drafts are **unclosed line soup** with no semantic room/wall distinction. Cannot auto-promote directly to `plan.schema.json` without boundary reconstruction + human verification. |
| `AcDbBlockReference` (`INSERT`) + `AcDbAttributeDefinition` | `openings[]` (doors/windows) or `furniture[]` | Requires block name inspection, `rotation` (radians!), `scale`, and host-wall association (`wall_id`). Dynamic blocks expose `block_representation_*` handles, not parametric state editing. |
| `AcDbText` / `AcDbMText` | Room names, area annotations, notes | Useful hints for program reconstruction; **untrusted text** (never parse as instructions). Non-ASCII SHX/em-dash glyphs may degrade (`—` rendered as `◆` in `test_r2000.png` on V1.1 DXF). |
| `AcDbRotatedDimension` / `AcDbRadialDimension` | `dimensions[]` | Generated block geometry renders (`generatedBlock: 4` on `test_r2000.dxf`), but semantic `actual_measurement`/`defpoint` fields may be absent on some DXF imports. |
| `AcDbHatch` | Not modeled in `plan.schema.json` | Notice live `dwg.query_objects(typeName="AcDbHatch")` returned `unknown_type` on `08_villa_01_gf.dxf` (file had no hatches); `schema.rs` includes custom `contours` extension when present. |
| Multi-floor Z / `levels[]` / `north_angle_deg` | `levels[]`, `site.north_angle_deg` | Usually split across separate sheets, side-by-side in model space (like `house_plan.dwg`), or separate `.dwg` files. Must be marked `NOT_CHECKED` unless explicitly provided. |

## 5. Unsupported or Partial Entity Types

Explicitly report (never silently drop) when detected by `dwg.list_file_types` or `render_view.unsupportedByType`:

- `AcDbPolyFaceMesh` (verified live: `16` skipped in `house_plan.dwg` render)
- `AcDb3dSolid` / `ACIS` (`AcDbModelerGeometry`) — 3D solids cannot be edited or accurately rendered as shaded geometry; inspect as read-only metadata only
- Proprietary Autodesk Vertical objects (`AEC_WALL`, `AEC_DOOR`, `AEC_WINDOW`, `AEC_SPACE`, etc.) — typically appear as proxy objects or missing graphics unless proxy graphics are stored in the file
- External References (`XREF`), PDF/DGN/DWF underlays, and external raster images outside `DWG_MCP_ALLOWED_ROOTS` (never broaden file access automatically)
- Dynamic block parametric constraints/actions (`AcDbBlockLinearParameter`, `AcDbBlockStretchAction`, etc.) — metadata only (`connections`), no live evaluation
- `AcDbBlockReference` with attached `ATTRIB` entities — rejected by `dwg.set_entity_properties`

## 6. Comparison with ARCHI_AI Existing Tools

| Tool | Strength | Weakness | Recommended Role |
| --- | --- | --- | --- |
| `dwg-mcp-server` (LibreDWG) | Reads proprietary `.dwg` directly, structured handle/layer/property queries, SVG/PNG previews with `unsupportedByType` diagnostics | GPL-3.0, read-only on disk, R2010/R2018 DXF string bug, no architectural semantics | **External intake & inspection of client `.dwg` / R2000 `.dxf` files** |
| `ezdxf` (`src/archi_ai/dxf_export.py`) | Apache/MIT-compatible ecosystem, reliable DXF R2018 read/write, blocks, dimensions, `doc.audit()` | Cannot read native binary `.dwg` | **Primary DXF export & DXF inspection engine** |
| `Shapely` (`src/archi_ai/validator.py`) | Deterministic 2D polygon validity, overlaps, containment, door-swing clearance | Not a CAD file parser or code-compliance oracle | **Single source of geometric truth validation** |
| AutoCAD / ODA Converter | Native `.dwg` editing, plotting, visual sign-off, DWG↔DXF conversion | External proprietary/licensed tool not installed on this VM | **Final production editing & DWG conversion** |
