---
name: arch-brief-program
description: >-
  Extracts a structured residential architectural brief, room schedule, zone
  hierarchy, and adjacency matrix conforming to schemas/brief.schema.json. Use
  when starting a villa, house, or residential project from client requirements,
  before site zoning or floor plan generation.
license: MIT
compatibility: >-
  Basic mode works in any Agent Skills host. Full schema verification uses
  Python 3.12+ and jsonschema (`archi-ai` package).
metadata:
  author: abed122285
  version: "1.0.0"
  category: architecture
  project: ARCHI_AI
  tiers: "basic,advanced"
---

# Architectural Brief & Program (`arch-brief-program`)

## Role and Scope
Translates unstructured client requests into a verified, source-tagged architectural program (`*.brief.json`) before any geometry is drawn. Initial scope covers Algerian and international residential typologies (villas, individual houses, duplexes, low-rise residences).

## Activation Conditions
- New residential design request lacking a structured brief.
- Client modifies room counts, household size, privacy needs, or target areas.
- Before invoking `floorplan-zoning-solver`.

## Required Input
- Client prompt or notes (typology, rooms, approximate floor count, lifestyle/privacy preferences).
- Project jurisdiction and `program_type` (e.g., `private_villa` vs `subsidized_apartment_lpa`).
- Optional site area/budget/accessibility notes.

## Step-by-Step Workflow
1. Identify `typology`, `jurisdiction`, and `program_type`. Never default a private villa to `subsidized_apartment_lpa`.
2. Enumerate every requested space with `zone` (`public`, `semi_public`, `private`, `service`, `circulation`, `exterior`), `count`, `requires_daylight`, and `source` (`client_stated`, `derived_assumption`, or `regulatory_rulepack`).
3. Build the adjacency matrix (`required_door`, `direct_open`, `preferred_adjacent`, `separated`, `avoid_visual`) tagged `hard` or `soft`.
4. Read [villa-typology-dz.md](references/villa-typology-dz.md) when designing Algerian villas/houses with guest-reception privacy expectations.
5. Read [brief-template.md](references/brief-template.md) for the exact output structure and JSON fields.
6. Record every missing parameter (exact plot size, setbacks, slope, budget, parking count) in `missing_inputs`.
7. Validate the produced `*.brief.json` against `schemas/brief.schema.json`.

## Hard Constraints
- Conform strictly to `schemas/brief.schema.json`.
- Tag every unstated assumption as `derived_assumption`; never pass assumptions off as client facts.
- Record all missing inputs explicitly in `missing_inputs`.
- Use `target_area_m2` in `m²` and `min_width_mm` in integer `mm`.

## Soft Preferences
- Separate public/guest reception (`guest_salon`, guest `wc`) from family private bedrooms (`private` zone).
- Group wet rooms (`kitchen`, `bathroom`, `wc`, `laundry`) for efficient plumbing stacks when compatible with privacy and daylight.
- Distinguish indoor circulation from habitable spaces.

## Common Failure Cases (Gotchas)
- Jumping directly to coordinates without capturing an adjacency matrix and missing inputs.
- Silently applying Algerian LPA housing minimums to a private family villa.
- Inventing lot sizes, room counts, or client budgets when unspecified.
- Confusing `avoid_visual` (privacy screen/vestibule) with `separated` (no direct door).

## Validation Checklist
- [ ] `*.brief.json` validates against `schemas/brief.schema.json`.
- [ ] Every room has an explicit `zone`, `priority`, and `source`.
- [ ] Hard vs soft adjacencies are separated cleanly.
- [ ] `missing_inputs` lists all unknown plot/POS/client details.

## Expected Output Format
A valid `*.brief.json` file plus a concise Arabic/English summary table listing: space schedule, total target net area range (if stated), key privacy/adjacency constraints, and open questions requiring client confirmation.

## Relevant References
- [Brief Output Template](references/brief-template.md) — load when formatting `*.brief.json` and client summary tables.
- [Algerian Villa Typology & Privacy Notes](references/villa-typology-dz.md) — load for residential villas/houses in Algeria.

## Evaluation Scenarios
See [evals/evals.json](evals/evals.json) for prompt tests covering private villa briefs, narrow-plot constraints, and incomplete client requests.

## Standalone Usage Tiers
- **Basic (Skills only):** Follow the workflow above to draft `*.brief.json` and list missing client inputs as `null` / `NOT_CHECKED`.
- **Advanced (with Python engine):** Install `archi-ai` via `pip install git+https://github.com/abed122285/Archi_ai.git` (or `uvx --from git+https://github.com/abed122285/Archi_ai.git`) and verify downstream `.plan.json` outputs using `archi-validate`.
