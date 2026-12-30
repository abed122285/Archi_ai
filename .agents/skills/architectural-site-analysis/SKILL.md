---
name: architectural-site-analysis
description: >-
  Analyzes building plot geometry, street frontages, north orientation, slope
  topography, access points, setbacks, and site data gaps into structured JSON
  parameters. Use when explicitly evaluating a residential land parcel, sloped
  terrain, or urbanism certificate constraints — not for interior-only room
  reorganization.
license: MIT
compatibility: >-
  Basic mode works in any Agent Skills host. Deterministic parcel area and
  orientation calculations use `archi-analyze-site` or MCP `archi.analyze_site`
  (Python 3.12+ and shapely).
metadata:
  author: abed122285
  version: "1.0.0"
  category: architecture
  project: ARCHI_AI
  tiers: "basic,advanced,full"
---

# Architectural Site Analysis (`architectural-site-analysis`)

## Role and Scope
Converts parcel survey data, orientation, topography, access, and verified urban planning constraints into the `site` and `coordinate_system` blocks of `.plan.json` while explicitly exposing data gaps.

## Activation Conditions
- New parcel coordinates, frontage descriptions, or topographic survey received.
- Site has a notable slope requiring stepped levels, basement, or retaining walls.
- Updating setbacks or `buildable_envelope_mm` from a POS/PDAU or urbanism certificate.

## Required Input
- Parcel boundary dimensions/coordinates in mm (or explicit statement if missing).
- Street frontage edge(s), widths, and cardinal orientation (`north_angle_deg`).
- Urbanism certificate / POS/PDAU setback values (nullable if unknown).
- Topographic elevation points or approximate slope notes.

## Step-by-Step Workflow
1. Lock the right-handed coordinate frame (`+X` East, `+Y` North, `+Z` Up) and record `north_angle_deg` and `site_rotation_deg` explicitly.
2. Convert parcel boundary into a closed integer-mm ring `site.boundary_mm` and verify polygon validity and area (`m²`).
3. Map every `street_frontages[]` edge (start/end mm, orientation, street width if documented).
4. Record `site.setbacks_mm` with `source_document`; compute `site.buildable_envelope_mm` **only** when setbacks are verified (otherwise leave `null`).
5. Read [slope-and-climate-checklist.md](references/slope-and-climate-checklist.md) when `slope_pct > 5%` or when evaluating solar/wind exposure.
6. Read [site-data-gaps.md](references/site-data-gaps.md) to report missing survey, soil, drainage, utility, or neighbor-privacy constraints.
7. Flag structural/geotechnical requirements (retaining walls, soil study, RPA 2024 site class) for specialist civil engineers.

## Hard Constraints
- Integer millimeter coordinates for `boundary_mm`, `setbacks_mm`, `elevation_points_mm`, and `buildable_envelope_mm`.
- Never invent setbacks, street widths, prevailing wind directions, or soil bearing capacities.
- Mark unmeasured terrain as `survey_status: "approximate"` or `"unknown"` — never `"measured"`.

## Soft Preferences
- Position vehicle/pedestrian entries safely relative to street frontage and slope.
- Identify favorable daylight/view edges vs privacy-sensitive neighbor boundaries.
- Minimize cut-and-fill volume on sloped terrain by stepping floor levels along contours.

## Common Failure Cases (Gotchas)
- Assuming `+Y` is always true North without storing `north_angle_deg`.
- Computing `buildable_envelope_mm` from guessed default setbacks (e.g., assuming 3 m everywhere without a POS certificate).
- Treating a 2D setback check as a complete urbanism compliance certificate (ignoring prospect/height/COS/CES).
- Ignoring drainage runoff and retaining-wall thickness on sloped plots.

## Validation Checklist
- [ ] `site.boundary_mm` is closed, integer-mm, non-self-intersecting, positive area.
- [ ] `north_angle_deg` and `site_rotation_deg` are explicitly recorded.
- [ ] `survey_status` honestly reflects input provenance.
- [ ] Missing setbacks keep `buildable_envelope_mm: null` and note `NEEDS_LOCAL_POS_INPUT`.
- [ ] Geotechnical/drainage/neighbor-window items listed for human verification.

## Expected Output Format
Structured `coordinate_system` and `site` JSON objects ready for `.plan.json`, plus a short Site Synthesis table (parcel area `m²`, frontages, slope profile, solar/wind notes with provenance, verified setbacks vs unknowns, and specialist follow-ups).

## Relevant References
- [Slope & Climate Checklist](references/slope-and-climate-checklist.md) — load for sloped parcels or orientation planning.
- [Site Data Gaps Guide](references/site-data-gaps.md) — load when client site data is incomplete.

## Evaluation Scenarios
See [evals/evals.json](evals/evals.json).

## Standalone Usage Tiers
- **Basic (Skills only):** Produce structured `site` and `coordinate_system` JSON; flag unknown setbacks, topography, and climate explicitly as `NOT_CHECKED`.
- **Advanced (Python CLI):** Run `uvx --from git+https://github.com/abed122285/Archi_ai.git archi-analyze-site --input site.json` (or `uv run python scripts/validate_plan.py` inside the repo).
- **Full Integration (MCP):** Call tool `archi.analyze_site` from the `archi-mcp` stdio server.
