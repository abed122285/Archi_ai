# Workflow: Inspect Drawing (`inspect-drawing`)

Use this read-only workflow when receiving a client `.dwg` (or `AC1015` `.dxf`).

## Prerequisites

- External `dwg-mcp-server v0.2.6` configured in Antigravity (`mcp_config.json`).
- A **copy** of the drawing placed inside `DWG_MCP_ALLOWED_ROOTS` (never the original).
- If source is an `AC1024`/`AC1032` (R2010/R2018) `.dxf`, convert a temporary
  copy to `AC1015` (R2000) first or inspect directly with `ezdxf`.

## Steps

1. `dwg.list_roots` → select authorized `rootUri`.
2. `dwg.open_file({rootUri, relativePath})` → obtain `documentId`.
3. `dwg.query_objects({documentId, typeName: "HEADER", select: ["ACADVER", "INSUNITS", "MEASUREMENT", "LUNITS"]})` → verify units.
4. `dwg.query_objects({documentId, typeName: "AcDbLayerTableRecord", select: ["name", "color"], limit: 100})` → build `handle → name` map.
5. Sample `AcDbText` (`text_value`, `layer`) → verify strings are NOT truncated to 1 char.
6. `dwg.list_file_types({documentId, limit: 100})` (paginate until `nextCursor` is null) → record unsupported/proxy/3D types.
7. `dwg.list_render_views({documentId})` → identify `model`, `layout`, `viewport` IDs.
8. `dwg.render_view({documentId, target: {kind: "model"}, width: 1200, height: 900, format: "png", background: "paper"})` → inspect image + `fallbacks` + `unsupportedByType` + `warnings`.
9. `dwg.close_file({documentId})` → release worker subprocess.

## Exit Criteria

- Units, layer map, entity type inventory, and render diagnostics recorded.
- All unsupported entities reported explicitly (never omitted).
- Source file SHA-256 unchanged.
