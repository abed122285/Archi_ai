---
trigger: always_on
description: "Core ARCHI_AI invariants for units, truthfulness, validation statuses, and discipline boundaries."
---

# Global Invariants

- Canonical geometry unit: **integer millimeters (`mm`)**. Report areas in `m²` rounded to 2 decimal places computed from `mm² / 1_000_000`.
- Coordinate frame: right-handed Cartesian with `+X` = East, `+Y` = North, `+Z` = Up. Store `north_angle_deg` and `site_rotation_deg` explicitly.
- Allowed validation statuses: `PASS`, `FAIL`, `WARNING`, `NOT_CHECKED`.
- Never claim a design is "code compliant" when any applicable mandatory rule is `NOT_CHECKED` or unverified.
- Never extrapolate missing provisions from Algerian Official Journal texts or DTR documents.
- `scripts/validate_plan.py` is the authoritative verification command. Workspace hooks do not replace running it directly.
