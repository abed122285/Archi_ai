---
trigger: model_decision
description: "Apply when referencing Algerian building regulations, LPA housing rules, JORADP decrees, DTR guides, RPA 2024 seismic code, or POS/PDAU urban planning rules."
---

# Algerian Regulatory Scope Rules

- Always record: regulation name, article/section, publication date, source URL or local document reference, jurisdiction, building type, applicability conditions, mandatory/advisory classification, numeric value + unit (when present), and verification status.
- **LPA scope boundary:** *Arrêté du 30 janvier 2018* (JORADP n° 13, 28 Feb 2018) governs subsidized promotional housing (LPA). Do **NOT** apply its provisions (e.g., Art. 42 bathroom ≥ 4 m², Art. 43 toilet ≥ 1.5 m², Art. 45 circulation ≥ 10%, Art. 49 ceiling height) as mandatory rules to private individual villas unless explicitly opted in as a benchmark reference.
- **RPA 2024 (CGS):** Seismic design, shear wall distribution, structural regularity, and foundation checks require a qualified structural engineer. Architectural JSON validation may flag regularity heuristics as `NOT_CHECKED` / `WARNING` only, never certify seismic compliance.
- **POS / PDAU setbacks and COS/CES:** Vary by municipality and parcel zoning; never assume default values when the local urbanism certificate is missing.
- Never promote an unverified or missing article to `VERIFIED_PRIMARY_SOURCE`.
