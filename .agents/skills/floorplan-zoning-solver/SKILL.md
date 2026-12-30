---
name: floorplan-zoning-solver
description: >-
  Converts a structured architectural brief and site analysis into bubble
  diagrams, zoning layouts, optional OR-Tools CP-SAT constraint-solved room
  bounding boxes, and canonical `.plan.json` geometry in integer millimeters.
  Use when designing or revising floor plan layouts, multi-floor zoning, or
  solving room placement conflicts.
license: MIT
compatibility: >-
  Basic zoning works in any Agent Skills host. Constraint solving uses Python
  3.12+ and ortools (`archi-solve`) or MCP `archi.solve_floorplan`.
metadata:
  author: abed122285
  version: "1.0.0"
  category: architecture
  project: ARCHI_AI
  tiers: "basic,advanced,full"
---

# Floor Plan Zoning & Layout Solver (`floorplan-zoning-solver`)

## Role and Scope
Synthesizes functional zoning, bubble diagrams, circulation graphs, and canonical `.plan.json` geometry (rooms, walls, openings, furniture, stairs) strictly separated into hard feasibility constraints first and soft architectural objectives second.

## Activation Conditions
- Valid `*.brief.json` and analyzed `site` parameters are ready.
- User requests a residential floor plan candidate, alternative zoning, or space-allocation fix.
- Resolving room overlap, site overflow, or disconnected circulation issues.

## Required Input
- Structured brief (`*.brief.json` or explicit `program.required_rooms` & `adjacencies`).
- Site boundary (and `buildable_envelope_mm` if verified), `north_angle_deg`, street frontages, and slope notes.
- Applicable `rulepacks[]` list with honest `applicability_confirmed` flags.

## Step-by-Step Workflow (Plan -> Solve -> Author -> Validate)
1. Confirm hard constraints vs soft preferences before placing any polygon.
2. Read [zoning-privacy-heuristics.md](references/zoning-privacy-heuristics.md) to organize public/semi-public/private/service/circulation zones and privacy buffers.
3. Sketch a logical bubble diagram (graph of rooms + passable links + level assignments) and verify every room reaches the exterior entry.
4. For tightly constrained rectangular layouts, read [cpsat-modeling-guide.md](references/cpsat-modeling-guide.md) and run the optional solver:
   `uv run python scripts/solve_layout.py --input solver_input.json --output solved_boxes.json`
5. Author the complete `.plan.json` conforming to `schemas/plan.schema.json`:
   - Integer `mm` coordinates (`+X` East, `+Y` North, `+Z` Up).
   - Net interior room polygons separated by wall thickness.
   - Walls as centerline segments + `thickness_mm`.
   - Openings hosted parametrically by `wall_id` and `offset_from_start_mm` with explicit door `swing`.
   - Representative furniture polygons (`objects`) to test door swing clearance and functional usability.
6. Immediately hand off to `floorplan-code-validator` (`uv run python scripts/validate_plan.py --input <plan>`).

## Hard Constraints
- Strict integer millimeter coordinates; closed valid polygons.
- Zero room overlap, site boundary containment, valid opening host bounds, zero furniture blocking door swings.
- Every interior room connected to an exterior entry door (and upper levels connected by stairs matching elevation delta).
- Never claim CP-SAT solved geometry is "code compliant" until validated and reviewed.

## Soft Preferences
- **Site massing over "moat" centering:** Place the villa footprint toward one or two parcel edges (L-shape or offset siting) to consolidate a **usable primary garden/terrace + vehicle parking/driveway zone**, rather than slicing the yard into four narrow unusable strips.
- **Lean circulation & consistent tagging:** Keep horizontal circulation compact (`~12–18%` of total net interior area as an advisory target; eliminate dead-end hall stubs). Tag `kitchen` consistently (`is_habitable: true` or justify explicitly).
- **Load-bearing continuity:** Align upper-floor exterior and load-bearing walls directly over lower-floor exterior/load-bearing walls (>= 70% overlap) to avoid unnecessary transfer beams.
- **Rear/garden access & facade discipline:** Provide a secondary exterior/service/garden door where feasible, align upper/lower windows vertically on street facades, and keep unshaded West glazing controlled (note shading overhangs; daylight/thermal simulation still required).
- Shield private zones and bathrooms from direct guest/entry sightlines; group wet rooms vertically over lower wet zones with realistic fixture clearances (`>= 600 mm` front clearance at WC/vanity/tub as advisory target) and note plumbing shaft (`gaine technique`).

## Common Failure Cases (Gotchas)
- Forgetting wall thickness between adjacent net room polygons (causes overlap errors or misplaced centerlines).
- Placing upper-floor `300 mm` exterior walls over open lower rooms without flagging transfer beams for the structural engineer (RPA 2024).
- Sizing U-shaped stairwells too tightly so arrival/departure landings are `< 600 mm` (side archways dumping straight onto risers).
- Placing consoles/furniture inside `archway` or `sliding_door` passage throats (`>= 650 mm` clear zone past each wall face).
- Creating bloated foyers/hallways larger than the living room or dead-end stubs serving no door.
- Placing windows/doors whose `offset_from_start_mm + width_mm` exceeds the wall centerline length.
- Ignoring stair rise check (`risers * riser_height_mm` must match `|elev_to - elev_from|`).
- Leaving oversized guest WCs (`~5 m²`) while cramming family bathrooms with `< 400 mm` fixture gaps.
- Treating a `solver` result of `INFEASIBLE` as a soft error instead of diagnosing conflicting area/envelope constraints.

## Validation Checklist
- [ ] All `program.required_rooms` present on valid levels.
- [ ] Bubble diagram / adjacency matrix matches authored `openings`.
- [ ] `walls`, `rooms`, `openings`, and `objects` separated cleanly.
- [ ] `uv run python scripts/validate_plan.py` exits with zero `FAIL` findings.

## Expected Output Format
A complete `*.plan.json` file (plus optional `solved_boxes.json` if CP-SAT was used), zone summary, and explicit explanation of any trade-offs made between soft objectives and hard constraints.

## Relevant References
- [Zoning & Privacy Heuristics](references/zoning-privacy-heuristics.md) — load when organizing spaces and sightlines.
- [OR-Tools CP-SAT Modeling Guide](references/cpsat-modeling-guide.md) — load when invoking `scripts/solve_layout.py`.

## Evaluation Scenarios
See [evals/evals.json](evals/evals.json).

## Standalone Usage Tiers
- **Basic (Skills only):** Produce bubble diagrams, zoning graphs, and integer-mm `.plan.json` layouts separating hard constraints from soft preferences.
- **Advanced (Python CLI):** Run `uvx --from git+https://github.com/abed122285/Archi_ai.git archi-solve --input zoning.json` (or `uv run python scripts/solve_layout.py` inside the repo).
- **Full Integration (MCP):** Call `archi.solve_floorplan` via `archi-mcp`.
