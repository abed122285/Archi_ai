---
trigger: manual
description: "Manual architectural critique rubric invoked explicitly via @architectural-review-rubric.md."
---

# Architectural Design Review Rubric (Manual)

Use this rubric **only after** deterministic geometric validation returns no `FAIL` findings:

1. **Program fidelity:** Are all requested spaces, approximate sizes, and adjacencies honored? Are missing client inputs explicitly listed?
2. **Public / Private / Service zoning:** Is there a clear gradient from street entry → guest/public living → private sleeping quarters? Are bathrooms visually shielded from main living/entry axes?
3. **Circulation efficiency:** Are corridors direct, well-proportioned, and free of dead-end wasted area? Do doors swing cleanly without collisions?
4. **Site & climate responsiveness:** Are habitable rooms oriented appropriately to the documented north arrow, street frontage, slope, and prevailing constraints? (Note: flag daylight/thermal performance as requiring dedicated simulation.)
5. **Multi-floor & sloped terrain coherence:** Are stairs aligned cleanly between levels? Are wet zones stacked reasonably? Are retaining walls/entry levels realistic?
6. **Regulatory honesty:** Are verified applicable rules separated from advisory references and `NOT_CHECKED` items?
7. **Deliverable readiness:** Is SVG visually legible and DXF audited with 0 errors? List exact open items requiring human architect/engineer sign-off.
