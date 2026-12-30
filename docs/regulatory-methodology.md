# Regulatory Methodology (Algeria First)

Every rule in `rulepacks/*.json` conforms to `schemas/rulepack.schema.json` and records provenance metadata: `regulation_name`, `article_or_section`, `publication_date`, `source_url`, `jurisdiction`, `building_types`, `program_types`, `applicability_conditions`, `classification` (`mandatory` | `advisory`), `check_type`, `numeric_value`, `unit`, and `verification_status`.

## Scope Enforcement (Critical Rule)
`src/archi_ai/rulepacks.py` enforces strict matching against `project.jurisdiction`, `project.typology`, `project.program_type`, and `applicability_confirmed`.

### Confirmed LPA Example (`rulepacks/dz-lpa-2018.json`)
Based on **Arrêté du 30 janvier 2018** (*Journal Officiel* n° 13, 28 February 2018) and the official FGCMP LPA compendium:
- `LPA-ART42`: Bathroom minimum **4.0 m²** (`VERIFIED_PRIMARY_SOURCE`).
- `LPA-ART43`: WC minimum **1.5 m²** (`VERIFIED_PRIMARY_SOURCE`).
- `LPA-ART45`: Circulation (`dégagements`) ≥ **10%** of habitable surface (`VERIFIED_PRIMARY_SOURCE`).
- `LPA-ART49`: Clear ceiling height **2900 mm** — currently marked **`NEEDS_PRIMARY_VERIFICATION`** pending verbatim PDF extraction in this repository, so it emits `NOT_CHECKED` instead of claiming primary verification.

**Important:** These provisions apply **solely** to subsidized LPA promotional housing (`subsidized_apartment_lpa`). They are **never** automatically applied to private family villas (`private_villa`).

## Specialist & Municipal Inputs
- **RPA 2024 (`dz-rpa-2024-ref.json`):** Seismic zoning, soil class, shear wall layout, and dynamic design require a structural engineer (`REQUIRES_SPECIALIST_SIMULATION`).
- **POS / PDAU (`dz-urbanism-dtr-index.json`):** Setbacks, prospect, COS/CES, and heights come from the parcel's urbanism certificate (`NEEDS_LOCAL_POS_INPUT`).
- **CNERIB DTR / Fire / PMR:** Kept as explicit unverified placeholders until official text is attached.
- **International ergonomics (`intl-ergonomics-advisory.json`):** Advisory reference only, never cited as Algerian statutory law.
