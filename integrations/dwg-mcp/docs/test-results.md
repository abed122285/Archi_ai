# Phase 6 Live Test Results — `dwg-mcp-server` v0.2.6

Tested on Linux `x86_64` VM using the official GitHub Release binary
`dwg-mcp-server-0.2.6-x86_64-unknown-linux-gnu.tar.gz` (SHA-256 verified:
`0f26f7b5e59f011f671760d6d4a97733f707709dfe2e1543c3bbeef96a7221c1`). All runs
operated exclusively in an isolated scratch directory (`dwg-test-root/`) on
**copies** of upstream `testData/` DWGs/DXF and ARCHI_AI DXF exports.

## 1. Summary Table

| Test Case | Status | Observed Result |
| --- | --- | --- |
| Binary integrity (`sha256sum`) | `PASS` | Exact match with GitHub release digest |
| MCP stdio handshake (`initialize` / `tools/list`) | `PASS` | `protocolVersion: "2024-11-05"`, 12 tools discovered (`serverInfo.version: "0.0.0+unknown"`) |
| Root discovery (`dwg.list_roots`) | `PASS` | Returned single authorized root `file:///.../dwg-test-root` |
| Security: traversal `../outside_secret.dxf` | `PASS` | Rejected (`relativePath escapes the selected MCP root`) |
| Security: absolute path `/.../outside_secret.dxf` | `PASS` | Rejected (`relativePath must be relative to the selected MCP root`) |
| Security: non-CAD file `notes.txt` | `PASS` | Rejected (`relativePath must point to a .dwg or .dxf file`) |
| Security: missing file `does_not_exist.dwg` | `PASS` | Rejected (`failed to resolve relativePath...`) |
| `dwg.describe_type` write-flag audit | `PASS` | `AcDbBlockReference`: 61 props, writable=`["ins_pt", "scale", "rotation"]`; `AcDbLine` (50), `AcDbLayerTableRecord` (28), `AcDb3dSolid` (44): writable=`[]` |
| Open/inspect/render `house_plan.dwg` | `PASS` | `INSUNITS=1` (in), `LUNITS=4`, `MEASUREMENT=0`; 60 layers intact; 52 entity types; SVG (788 KB) & PNG (185 KB) rendered `3,666` entities |
| Unsupported entity detection (`house_plan.dwg`) | `PASS` | Explicitly reported `unsupportedByType: {"AcDbPolyFaceMesh": 16}`, `fallbacks: {"degenerateGeometry": 24, "generatedBlock": 54}` |
| Open/inspect/render `dyn-blocks.dwg` | `PASS` | `INSUNITS=1`; 51 types including `AcDbBlockLinearParameter`, `AcDbBlockMoveAction`, `AcDbBlockStretchAction`; rendered 32 entities (`0` unsupported) |
| Open/inspect/render `blocks_and_tables_-_metric.dwg` | `PASS` | `INSUNITS=6` (meters!), `MEASUREMENT=1`; 17 layers intact; 65 types; rendered `2,159` entities (`fallbacks: {degenerateGeometry: 284}`) |
| Open/inspect/render `render-smoke.dxf` (`AC1015`) | `PASS` | `INSUNITS=0` (unitless); full text `'DXF render smoke test'`; rendered 4 entities (`0` unsupported) |
| Open/inspect/render `08_villa_01_gf.dxf` (`AC1032` R2018) | `FAIL` | Header `INSUNITS=4` intact, **but** layer names truncated (`['0','D','A','A','A','A']`), `AcDbText` truncated to 1 char (`'G'`, `'K'`, `'E'`, `'S'`, `'A'`), `entity.layer` returned `'0'`, render dropped `AcDbBlockReference: 12` & `AcDbRotatedDimension: 4` (`39` entities rendered) |
| Open/inspect/render `eval_01_rectangular_plot.dxf` (`AC1032`) | `FAIL` | Same R2018 truncation; `unsupportedByType: {"AcDbBlockReference": 11, "AcDbRotatedDimension": 3}` (`32` entities rendered) |
| Probe `test_r2010.dxf` (`AC1024` R2010 copy) | `FAIL` | Identical R2010+ truncation and missing blocks/dimensions (`39` entities rendered) |
| Probe `test_r2000.dxf` (`AC1015` R2000 copy of Villa 001 GF) | `PASS` | All 16 layers intact, full room texts intact, **107 entities rendered**, `unsupportedByType: None`, `fallbacks: {"generatedBlock": 4}`; em-dash `—` in V1.1 title rendered as `◆` |
| In-memory write isolation (`dwg.set_entity_properties`) | `PASS` | `house_plan.dwg` handle `130` `ins_pt`: `[-97, 0, 0]` → `[3, 0, 0]` in session → reverted to `[-97, 0, 0]` after close & reopen (`persistedToDisk: false`) |
| Source file SHA-256 unchanged (all 6 copies) | `PASS` | `allHashesUnchanged: true` |
| Native AutoCAD GUI visual verification | `NOT_CHECKED` | AutoCAD / `accoreconsole` not available on this VM |
| Real client `.dwg` with `AEC_*` / `AcDb3dSolid` / Arabic SHX | `NOT_CHECKED` | No client Algeria project `.dwg` supplied yet |

## 2. Entity Parity Comparison: `08_villa_01_gf.dxf` (ezdxf vs dwg-mcp on R2000 copy)

Comparing `reports/v1.1/artifacts/dxf_inspect_gf.json` (modelspace-only `ezdxf` audit)
against `dwg.query_objects` on `test_r2000.dxf` (document-wide LibreDWG index):

| Entity Type | `ezdxf` Modelspace Count | `dwg-mcp` R2000 Total Count | Explanation of Difference |
| --- | --- | --- | --- |
| `LWPOLYLINE` / `AcDbPolyline` | `27` | `29` | `+2` polyline definitions inside `DOOR_LEAF_UNIT` / `WINDOW_UNIT` blocks |
| `LINE` / `AcDbLine` | `3` | `19` | `+16` internal lines inside block/anonymous dimension blocks |
| `ARC` / `AcDbArc` | `0` | `1` | `+1` door-swing arc inside `DOOR_LEAF_UNIT` block definition |
| `CIRCLE` / `AcDbCircle` | `1` | `1` | Exact match (north arrow) |
| `TEXT` / `AcDbText` | `8` | `8` | Exact match (6 room labels + `N` + title) |
| `MTEXT` / `AcDbMText` | `0` | `4` | `+4` dimension text entities inside anonymous `DIMENSION` blocks |
| `INSERT` / `AcDbBlockReference` | `12` | `20` | `+8` `_ARCHTICK` arrowhead block inserts on layer `A-DIM` (handle `95`) |
| `DIMENSION` / `AcDbRotatedDimension` | `4` | `4` | Exact match (all 4 linear dimensions) |

Layer-handle join verified live on `test_r2000.dxf`:
`AcDbLayerTableRecord` maps hex handles to exact `A-*` names (e.g., `8B→A-SITE`,
`8D→A-WALL-EXT`, `8E→A-WALL-LOAD`, `8F→A-WALL-INT`, `90→A-DOOR`, `91→A-WINDOW`,
`95→A-DIM`, `96→A-ANNO-TEXT`).

## 3. Visual Inspection Notes

- `house_plan.png`: legible architectural floor plan, roof framing plan, and reflected ceiling plan; minor rendering artifacts (curved arcs / offset floating double-door graphics) confirm preview-only quality, not AutoCAD parity.
- `08_villa_01_gf.png` (`AC1032`): visibly broken (single-letter labels `'K'`, `'G'`, `'E'`, `'S'`, `'A'`, missing doors/windows/dimensions).
- `test_r2000.png` (`AC1015`): clean wall/door/window/furniture geometry and full room labels; confirms V1.1 title em-dash `—` rendered as `◆` (already fixed in V1.2 `dxf_export.py` via ASCII `-` normalization and `arial.ttf`). Dimension numeric text was not visibly legible in LibreDWG's fallback block render.

## 4. Minor Runtime Observation

`dwg-mcp-server` printed one benign stderr traceback on EOF stdin shutdown
(`ValueError: I/O operation on closed file`), exiting cleanly after all tool calls
and file closes completed.

## 5. Reproduction Note

The raw live harness and generated artifacts (`phase6_live_results.json`,
`house_plan.png`, `08_villa_01_gf.png`, `test_r2000.png`) were executed strictly
inside the conversation's isolated scratch workspace so zero third-party `.dwg`
files or GPL binaries were added to the `Archi_ai` repository.
