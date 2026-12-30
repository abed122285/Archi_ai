# Architectural Benchmark — VILLA 001

Fixed regression benchmark used whenever ARCHI_AI skills, rules, solver, or validator are upgraded.

## Fixed Problem Statement
- **Project:** Private R+1 family villa in Algeria (`program_type: "private_villa"`, `jurisdiction: "DZ"`).
- **Parcel:** `18,000 mm × 15,000 mm` (`270 m²`), flat assumed for baseline (`survey_status: "flat_assumed"`), single South street frontage (`10,000 mm` street width), true North `+Y` (`north_angle_deg: 0`).
- **Missing Regulatory Input (MUST NOT be invented):** No municipal POS/PDAU certificate supplied yet (`buildable_envelope_mm: null`).
- **Program:** Guest salon, entry foyer, guest WC, kitchen, stairwell (GF ↔ F1), upper hall, master bedroom, bedroom 2, family bathroom.
- **Privacy Rule:** `rm_salon` and `rm_master` must be strictly `separated`.
- **Rulepack Scope Test:** `dz-lpa-2018.json` must NOT be enforced on this private villa.

## Evaluation Protocol
1. Ask the system to solve `benchmarks/villa-001/brief.json` and compare output against `expected_assertions.json`.
2. Validate geometry deterministically with `uv run python scripts/validate_plan.py --input <candidate.plan.json>`.
3. Render SVG preview (`scripts/render_svg.py`) and conduct human architect visual critique using `@architectural-review-rubric.md`.
4. Confirm zero `FAIL` findings and honest `NOT_CHECKED` reporting for POS setbacks, daylight simulation, and RPA 2024 structural engineering.

`reference_plan.plan.json` provides the baseline validated reference (`examples/04_two_storey_villa.plan.json` mirrors this geometry).
