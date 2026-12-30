# Workflow: Analyze Existing Plan (`analyze-existing-plan`)

Convert an inspected CAD drawing into an honest architectural & geometric audit
without fabricating missing data or altering the original `.dwg`.

## Steps

1. Complete [inspect-drawing.md](inspect-drawing.md) first.
2. Confirm `INSUNITS != 0` and compute exact `scale_to_mm`. If unitless, stop
   metric analysis and mark dimensional checks `NOT_CHECKED`.
3. Query geometry classes (`AcDbPolyline`, `AcDb2dPolyline`, `AcDbLine`,
   `AcDbArc`, `AcDbBlockReference`, `AcDbText`, `AcDbMText`,
   `AcDbRotatedDimension`) and resolve every `entity.properties.layer` hex handle
   through the `AcDbLayerTableRecord` map.
4. Separate:
   - Model space vs paper-space sheets/titleblocks.
   - Door/window/furniture block references vs `_ARCHTICK` dimension ticks.
   - Distinct floor plans drawn side-by-side in model space.
5. Check candidate readiness against `schemas/plan.schema.json`:
   - Closed room polygons? Known wall thicknesses? Host-wall links? Floor levels?
   - North angle & site boundary verified?
6. **If ready & human-confirmed:** write a candidate `.plan.json`, run
   `uv run python scripts/validate_plan.py <candidate.plan.json>`, and render
   `uv run python scripts/render_svg.py <candidate.plan.json> -o <check.svg>`.
7. **If incomplete:** publish an Incomplete Intake Audit listing exact missing
   parameters (`NOT_CHECKED`) rather than guessing geometry.
8. Close `documentId` via `dwg.close_file`.

## Output

- Layer & entity inventory (with `scale_to_mm`)
- Validation JSON (`PASS`/`FAIL`/`WARNING`/`NOT_CHECKED`) or Incomplete Intake list
- Prioritized correction proposals (new redesign exported via `ezdxf`, never overwriting source `.dwg`)
