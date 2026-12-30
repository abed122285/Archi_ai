# Validation Status Semantics

- **`PASS`**: Deterministic check executed on verifiable input and passed.
- **`FAIL`**: Hard geometric, topological, schema, or verified applicable mandatory regulatory rule violated. Must fix before issuing deliverables.
- **`WARNING`**: Soft preference, advisory guideline, or door-swing-vs-door-swing clash requiring architectural judgment.
- **`NOT_CHECKED`**: Check could NOT be deterministically certified (missing POS setbacks, unverified primary source article, specialist RPA 2024 structural analysis, daylight/thermal simulation). **Never treat `NOT_CHECKED` as `PASS`.**

## Compliance Status Levels
- `GEOMETRY_FAILED`: At least one `FAIL` exists.
- `GEOMETRY_VALID_WITH_UNCHECKED`: Zero `FAIL` findings, but one or more `NOT_CHECKED` items remain (normal for schematic designs pending structural/POS/simulation sign-off).
- `VERIFIED_AGAINST_ACTIVE_RULES`: Zero `FAIL` and zero `NOT_CHECKED` (only possible when all declared checks are verified and deterministic).
