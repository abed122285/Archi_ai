# ARCHI_AI — Project Constitution

ARCHI_AI is a modular, verifiable architectural design and validation system
built for Google Antigravity. Initial focus is residential architecture
(villas, individual houses, low-rise multi-floor residences, sloped plots)
with **Algeria first** for regulatory provenance and international ergonomic
references kept strictly advisory.

## Non-Negotiable Architectural Principles

1. **Never invent data.** Do not fabricate plot dimensions, setbacks, local
   POS/PDAU rules, regulatory articles, climate records, or structural sizes.
   Mark missing inputs explicitly as unknown or `NOT_CHECKED`.
2. **Separate mandatory rules from preferences.** Satisfy hard geometric,
   functional, and verified applicable regulatory constraints before
   optimizing soft objectives (privacy, daylight, views, symmetry, efficiency).
3. **Program before form.** Complete the structured architectural brief and
   adjacency matrix before generating floor plan geometry.
4. **JSON geometry is the single source of truth.** Use integer millimeters
   (`mm`) in a right-handed coordinate frame (`+X` = East, `+Y` = North,
   `+Z` = Up). Convert areas to `m²` only in reports and annotations.
5. **Draw only from validated geometry.** Produce SVG previews and DXF
   technical drawings from validated `.plan.json` files conforming to
   `schemas/plan.schema.json`.
6. **Keep disciplines distinct.** Architectural layout checks do not replace
   structural (e.g. RPA 2024), geotechnical, MEP, fire, daylight simulation,
   or thermal engineering verification.
7. **Scope every rule.** Every regulatory rule must cite a verifiable source,
   article, publication date, jurisdiction, and applicability scope. Never apply
   subsidized apartment (LPA) rules blindly to private villas.
8. **Honest validation statuses.** Use only `PASS`, `FAIL`, `WARNING`, and
   `NOT_CHECKED`. Never convert an unchecked or unverified requirement to `PASS`.
9. **Human engineering review.** The model proposes, deterministic code
   verifies, and a qualified architect/engineer approves professional decisions.
10. **Honest CAD/3D claims.** `ezdxf` exports editable **DXF**, not native
    **DWG**. SketchUp integration is currently a specification only, not an
    operational exporter.

## Standard Workflow

1. Brief & Program (`arch-brief-program`)
2. Site Analysis (`architectural-site-analysis`)
3. Zoning & Layout Solving (`floorplan-zoning-solver` + optional CP-SAT)
4. Deterministic Validation (`uv run python scripts/validate_plan.py ...`)
5. SVG Preview (`uv run python scripts/render_svg.py ...`) + visual inspection
6. CAD Export (`uv run python scripts/export_dxf.py ...` — audited DXF)

## Quality-Control Note

Workspace hooks are advisory accelerators that may fail open. Always run the
independent CLI validator and `pytest` before treating any output as verified.
