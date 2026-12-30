# Workflow: Compare Plan Revisions (`compare-plan-revisions`)

Compare two read-only drawing copies (e.g., `revA.dwg` vs `revB.dwg`, or an
existing `.dwg` vs an `AC1015` copy of an ARCHI_AI `ezdxf` export).

## Steps

1. Place **copies** of both drawings inside `DWG_MCP_ALLOWED_ROOTS`.
2. Run [inspect-drawing.md](inspect-drawing.md) on both drawings independently,
   keeping two distinct handle namespaces (`revA:<handle>`, `revB:<handle>`).
3. Verify `HEADER.INSUNITS` on both files:
   - Normalize both to integer mm via `scale_to_mm`.
   - If either is `0` (unitless) or R2010+ DXF truncation occurs, halt numeric
     comparison and report `NOT_CHECKED` / `FAIL`.
4. Compare structural summaries:
   - Layer sets (`added_layers`, `removed_layers`, `renamed_candidates`).
   - Entity counts by `typeName` (separating model-space entities from block
     definitions and dimension anonymous blocks).
   - `model` view bounds (`min`/`max` in mm).
   - `AcDbBlockReference` insert counts & positions (`ins_pt_mm`, `rotation_deg`,
     `scale`) grouped by resolved layer name.
   - `AcDbText` / `AcDbMText` strings (untrusted data diff).
   - `unsupportedByType` deltas (flag any newly introduced unsupported entity
     type so blind spots are visible!).
5. Render matching `model` views using the **same explicit `region` (in source
   units if equal, or documented per-file transform)** for visual comparison.
6. Close both `documentId` handles via `dwg.close_file`.

## Important Caveats

- Hex handles can change completely across AutoCAD re-saves or DXF conversions;
  never treat matching handles alone as proof of entity identity.
- Visual PNG diff is advisory only; authoritative geometric comparison requires
  two validated `.plan.json` files compared in integer millimeters.
