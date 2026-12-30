# VILLA 001 — End-to-End Architectural Intelligence Report (ARCHI_AI V1.1)

> [!NOTE]
> **Execution Fallback Note (V1.0 BUG-001):** This run executed via the `self` subagent adopting the workflow and principles of [chief-architect.md](../../../.agents/agents/chief-architect.md) because `.agents/agents/chief-architect.md` failed to initialize directly in V1.0 (it declared `read_file` instead of `view_file`). Strict isolation was observed: `examples/`, `outputs/`, and `benchmarks/villa-001/reference_plan.plan.json` were NOT read or inspected, and `src/`, `scripts/`, `schemas/`, `rulepacks/`, and `.agents/` were NOT modified.

> [!IMPORTANT]
> **Human Engineering Review Disclaimer:** This package is a **schematic architectural proposal** with **zero `FAIL` findings** in deterministic 2D geometry validation (`overall_status: NOT_CHECKED`, `compliance_status: GEOMETRY_VALID_WITH_UNCHECKED`). It is **NOT** a building-permit submission, **NOT** certified code compliant, and does **NOT** replace verification and sign-off by a licensed architect, civil/structural engineer (RPA 2024 seismic & foundation analysis), geotechnical engineer, MEP engineer, or environmental simulation specialist.

---

## 1. Project Summary & Provenance

| Attribute | Value | Provenance |
|---|---|---|
| Project ID | `villa_001_e2e` | Run specification |
| Typology / Program | `villa` / `private_villa` (R+1, `floors_count: 2`) | Client-stated |
| Jurisdiction / Municipality | `DZ` / `null` (unspecified) | Client-stated / Missing |
| Parcel Dimensions | `18,000 mm × 15,000 mm` (`270.00 m²`) | Client-stated (unverified deed) |
| Street Frontage | Single South edge (`Y = 0`), `10,000 mm` wide | Client-stated |
| Coordinate Frame | Right-handed Cartesian: `+X` East, `+Y` North, `+Z` Up; `north_angle_deg: 0`, `site_rotation_deg: 0` | Locked |
| Topography | `survey_status: "flat_assumed"`, `slope_pct: null`, `elevation_points_mm: []` | Unmeasured assumption |
| Setbacks / Envelope | All `setbacks_mm` fields `null`; `buildable_envelope_mm: null` | Missing POS/PDAU |
| Occupants / Budget / Garage | `null` / `null` / unconfirmed | Missing client inputs |
| Canonical Units | Integer millimeters (`mm`); areas reported in `m²` (`mm² / 1_000_000`) | Global invariant |

---

## 2. Design Rationale

### 2.1 Siting & Massing Strategy
- Because no communal POS/PDAU extract or *Certificat d'Urbanisme* exists, the building footprint is **conservatively sited** inside the parcel without touching any boundary and **without inventing setbacks**:
  - **GF Outer Shell:** `X: [4100, 13900]` (`9,800 mm`), `Y: [3600, 12400]` (`8,800 mm`), **gross footprint `86.24 m²`** (**31.94%** of `270.00 m²` parcel).
  - **Provisional Margins (NOT verified setbacks):** West `4,100 mm`, East `4,100 mm`, South (street side) `3,600 mm`, North (rear) `2,600 mm`.
- **F1 Massing:** Sits strictly inside the GF footprint (zero cantilevers). Steps back `1,900 mm` above the GF Entry Foyer (forming a flat-roof entrance canopy) and `1,500 mm` at the NW corner over the GF Kitchen to hold Bedroom 2 near the requested `~14 m²` target with comfortable `3,500 mm × 4,100 mm` proportions.

### 2.2 Public-to-Private Gradient & Hard Privacy Rule
- **Hard Privacy Rule (`rm_salon` ↔ `rm_master` = `separated`):** Strictly satisfied both vertically (GF `public` vs F1 `private`) and topologically (zero direct door; minimum 6-node path: `rm_salon → rm_foyer → rm_hall_gf → rm_stair_gf → rm_stair_f1 → rm_hall_f1 → rm_master`).
- **Entry Sightline Buffering:** The main South entrance door (`op_door_main`, `1,000 mm` wide, `X = 12,200..13,200 mm`) sits on the East end of `rm_foyer`, facing directly toward the closed South wall of the stairwell. Visitors entering from the street see neither the Kitchen, nor the Guest WC, nor the private staircase to bedrooms. Turning left gives immediate access to the Guest Salon (`rm_salon`); turning left and continuing North via the offset `1,200 mm` archway reaches the daylit N-S circulation hall (`rm_hall_gf`).
- **Guest WC Discretion:** `rm_wc_gf` opens off the North end of `rm_hall_gf`, orthogonal to and ~6 m north of the front entry threshold.

### 2.3 Vertical Circulation & Wet-Stack Alignment
- **Structural Spine:** Continuous N-S load-bearing spine wall (`200 mm` thick, centerline `X = 9,500 mm`) aligned vertically across GF and F1.
- **Stairwell (`st_main`):** Two-flight U-shaped dog-leg stair (`1,100 mm` flights + `200 mm` open well = `2,400 mm` wide × `4,000 mm` long), identically stacked between GF and F1 with East daylight windows on both floors.
  - Level delta: `3,200 mm` (`clear_height_mm: 2,900 mm` + `slab_thickness_mm: 300 mm`).
  - Geometry: `20 risers × 160 mm = 3,200 mm` exact; `tread_depth_mm = 300 mm` (Blondel `2R + T = 620 mm`). Run per flight = `9 × 300 = 2,700 mm` + `1,100 mm` landing = `3,800 mm` (`≤ 4,000 mm`).
- **Primary Wet Stack:** `rm_bath_f1` (`5.04 m²`, `[11200, 10000]..[13600, 12100]`) is **100.0% vertically aligned** directly above `rm_wc_gf` (`5.04 m²`, identical bounds) for a straight vertical soil/vent riser.
- **Kitchen Drainage Note:** `rm_kitchen` sits in the NW quadrant (`X = 4,400..9,400 mm`), separated from the NE wet stack by `rm_hall_gf` (`1,500 mm`). It requires either a dedicated West vertical stack/vent or a sloped under-slab branch (MEP verification required).

### 2.4 Daylight, Orientation & Furniture Stress-Testing
- Every room requiring daylight has dual-aspect exterior glazing:
  - `rm_salon`: South (`2,400 × 1,500 mm`, sill `800 mm`) + West (`2,000 × 1,500 mm`, sill `900 mm`).
  - `rm_kitchen`: North (`1,800 × 1,200 mm`, sill `1,100 mm`) + West (`1,400 × 1,200 mm`, sill `1,100 mm`).
  - `rm_master`: South (`1,800 × 1,500 mm`, sill `800 mm`) + West (`1,600 × 1,500 mm`, sill `800 mm`).
  - `rm_bed2`: North (`1,600 × 1,400 mm`, sill `900 mm`) + West (`1,000 × 1,400 mm`, sill `900 mm`).
- Both halls have North glazing (plus a South window on `rm_hall_f1` for cross-ventilation); both wet rooms have high frosted North vent windows (`sill = 1,600 mm`).
- **20 representative furniture/fixture polygons** (sofas, coffee table, consoles, L-shaped kitchen counter, breakfast table, master/bed2 beds, nightstands, desks, wardrobes, bathtub, vanities, toilets — all with `blocks_door_swing: true`) were placed and verified with zero collisions against rooms, walls, other furniture, or door-swing arcs.

### 2.5 Design Trade-Offs
1. **Oversized Guest WC (`5.04 m²`):** Sized to match the stacked F1 Family Bathroom footprint (`2,400 × 2,100 mm`) cleanly on the structural grid. If the client prefers a smaller WC (`~2.4 m²`), the remaining `~2.5 m²` can be partitioned as a ground-floor coat/storage closet.
2. **F1 NW Recess / Transfer Beam:** Stepping `rm_bed2` in `1,500 mm` from the West facade yields `14.35 m²` (close to `~14 m²` target vs `~20.5 m²` flush), but places `rm_bed2`'s West exterior wall above GF `rm_kitchen` (`3,200 mm` N-S span), requiring a **transfer beam** verified by the structural engineer under RPA 2024.
3. **West Afternoon Solar Exposure:** Secondary West windows improve daylight and cross-ventilation, but West facades in Algeria receive strong afternoon cooling loads; exterior shading/shutters must be evaluated once municipality climate data is available.
4. **Circulation Ratio Metric (`77.81%`):** The validator counts every room with `zone == "circulation"` (including both stairwells `19.20 m²`) and divides by `is_habitable == true` rooms (`58.35 m²`, which excludes `rm_kitchen` `16.00 m²`). Detailed breakdown below shows horizontal circulation is compact and proportional.

---

## 3. Exact Quantitative Metrics (`m²` from `mm² / 1_000_000`)

### 3.1 Room Schedule

| Level | Room ID | Name | Type | Zone | Clear W × D (mm) | Target (`m²`) | Actual (`m²`) | Min Width Req / Actual (mm) | Daylight Req |
|---|---|---|---|---|---|---:|---:|---|---|
| GF | `rm_salon` | Guest Salon | `guest_salon` | `public` | `5000 × 4800` | `24.00` | **24.00** | `4000` / `4800` ✅ | Yes (`NOT_CHECKED` sim) |
| GF | `rm_kitchen` | Kitchen | `kitchen` | `service` | `5000 × 3200` | `16.00` | **16.00** | `3000` / `3200` ✅ | Yes (`NOT_CHECKED` sim) |
| GF | `rm_foyer` | Entry Foyer | `entry_foyer` | `circulation` | `4000 × 1900` | — | **7.60** | — / `1900` | No |
| GF | `rm_hall_gf` | Ground Floor Hall | `hall` | `circulation` | `1500 × 6200` | — | **9.30** | `1000` / `1500` ✅ | No |
| GF | `rm_stair_gf` | Stairwell (GF) | `stairwell` | `circulation` | `2400 × 4000` | — | **9.60** | — / `2400` | No |
| GF | `rm_wc_gf` | Guest WC | `wc` | `service` | `2400 × 2100` | — | **5.04** | — / `2100` | No |
| F1 | `rm_master` | Master Bedroom | `master_bedroom` | `private` | `5000 × 4000` | `20.00` | **20.00** | `3600` / `4000` ✅ | Yes (`NOT_CHECKED` sim) |
| F1 | `rm_bed2` | Bedroom 2 | `bedroom` | `private` | `3500 × 4100` | `14.00` | **14.35** | `3000` / `3500` ✅ | Yes (`NOT_CHECKED` sim) |
| F1 | `rm_hall_f1` | First Floor Hall | `hall` | `circulation` | `1500 × 6200` | — | **9.30** | `1000` / `1500` ✅ | No |
| F1 | `rm_stair_f1` | Stairwell (F1) | `stairwell` | `circulation` | `2400 × 4000` | — | **9.60** | — / `2400` | No |
| F1 | `rm_bath_f1` | Family Bathroom | `bathroom` | `service` | `2400 × 2100` | — | **5.04** | — / `2100` | No |

### 3.2 Aggregate Area & Circulation Breakdown

| Metric | Value | Notes |
|---|---:|---|
| Site Parcel Area | `270.00 m²` | `18,000 mm × 15,000 mm` |
| GF Gross Footprint (outer wall face) | `86.24 m²` | `9,800 mm × 8,800 mm` (**31.94%** site coverage) |
| GF Net Interior Area | `71.54 m²` | Sum of 6 GF rooms |
| F1 Net Interior Area | `58.29 m²` | Sum of 5 F1 rooms |
| **Total Net Interior Area** | **`129.83 m²`** | GF + F1 |
| Total Habitable Area (`is_habitable: true`) | `58.35 m²` | `rm_salon` + `rm_master` + `rm_bed2` (excludes `rm_kitchen` `16.00 m²`) |
| Validator Circulation Area (`zone == "circulation"`) | `45.40 m²` | `rm_foyer` (7.60) + `rm_hall_gf` (9.30) + `rm_hall_f1` (9.30) + `rm_stair_gf` (9.60) + `rm_stair_f1` (9.60) |
| Validator `circulation_to_habitable_pct` | **`77.81%`** | `45.40 / 58.35` (includes both stairwells & excludes kitchen) |
| Horizontal Circulation Only (Foyer + 2 Halls) | `26.20 m²` | `20.18%` of total net interior (`129.83 m²`) |
| Halls Only (`rm_hall_gf` + `rm_hall_f1`) | `18.60 m²` | `14.33%` of total net interior (`129.83 m²`) |

---

## 4. Iteration History & Validation Summary

- **Brief Schema Check (`schemas/brief.schema.json`):** `0` errors.
- **Pass 0 (Initial candidate):** `FAIL=0`, `WARNING=1`, `NOT_CHECKED=8` (`overall=NOT_CHECKED`, `compliance=GEOMETRY_VALID_WITH_UNCHECKED`).
- **Pass 1 (Visual-Inspection Ergonomic Polish — `0` required for `FAIL`):**
  1. Raised `op_win_salon_w` `sill_height_mm` from `800` → `900 mm` so `obj_sofa_salon_main` (`height_mm: 850`) clears below the window sill.
  2. Shifted `obj_bed_bed2` `200 mm` South (`Y: 9500..10900` → `9300..10700`) to improve desk-chair pull-out clearance behind `obj_desk_bed2` from `550 mm` → `750 mm` (still clear of `op_win_bed2_w` and `op_door_bed2` arc).
- **Final Authoritative Run (`scripts/validate_plan.py` → `05_validation_report.json`):**
  - `overall_status`: **`NOT_CHECKED`**
  - `compliance_status`: **`GEOMETRY_VALID_WITH_UNCHECKED`**
  - `PASS`: **11** | `FAIL`: **0** | `WARNING`: **1** | `NOT_CHECKED`: **8**

### 4.1 Deterministic Checks (`PASS`: 11)
`schema_validity`, `unique_ids`, `polygon_validity`, `level_consistency`, `site_containment`, `room_overlap`, `wall_consistency`, `opening_wall_host`, `door_swing_clearance` (no furniture blocks any door swing), `furniture_obstruction`, `circulation_connectivity` (plus hard/soft adjacencies and program completeness with 0 errors).

### 4.2 Warning (`WARNING`: 1) & Real Tooling Bug Discovered
| ID | Check | Object | Details | Assessment |
|---|---|---|---|---|
| `WARN-0002` | `door_swing_clearance` | `op_door_wc_gf:op_door_bath_f1` | Swing overlap = `0.5 m²` at `[11539, 10489]` | **FALSE POSITIVE (Validator Bug):** `op_door_wc_gf` is on `lvl_gf` (`Z = 0 mm`) and `op_door_bath_f1` is on `lvl_f1` (`Z = 3,200 mm`). In `src/archi_ai/validator.py` lines 655–672, door-swing-vs-door-swing intersection ignores `level_id`. Geometry was **NOT** corrupted to silence the warning; vertical alignment is architecturally intentional. |

### 4.3 Rulepack Scoping Table

| Rulepack ID | Version | `applicability_confirmed` | Status | Applied | Skipped (Out of Scope) | `NOT_CHECKED` |
|---|---|---|---|---:|---:|---:|
| `dz-lpa-2018` | `1.0.0` | `false` | `OUT_OF_SCOPE` | 0 | 4 (`LPA-ART42/43/45/49`) | 0 |
| `dz-rpa-2024-ref` | `1.0.0` | `true` | `CHECKED` | 0 | 0 | 1 (`RPA2024-STRUCT-ENG`) |
| `dz-urbanism-dtr-index` | `1.0.0` | `true` | `CHECKED` | 0 | 0 | 2 (`DZ-POS-SETBACKS`, `DZ-CNERIB-DTR`) |
| `intl-ergonomics-advisory` | `1.0.0` | `true` | `CHECKED` | 0 | 0 | 2 (`INTL-DAYLIGHT-SIM`, `INTL-ERG-CORRIDOR-NOTE`) |

LPA subsidized apartment rules (*Arrêté du 30 janvier 2018*, JORADP n° 13) were **correctly NOT applied** to this private individual villa.

### 4.4 Complete `NOT_CHECKED` Register (8 Items)

| ID | Check / Rule ID | Source | Required Action Before Approval |
|---|---|---|---|
| `NC-0001` | `setback_compliance` | `dz.urbanism.pos_pdau` | Supply verified *Certificat d'Urbanisme* / POS setbacks and populate `site.buildable_envelope_mm`. |
| `NC-0003` | `RPA2024-STRUCT-ENG` | RPA 2024 (CGS) | Civil/structural engineer seismic zone, soil site class, transfer beam, shear wall/frame & foundation analysis. |
| `NC-0004` | `DZ-POS-SETBACKS` | Communal POS / PDAU | Attach parcel POS extract covering setbacks, prospect, COS, CES, and max building height. |
| `NC-0005` | `DZ-CNERIB-DTR` | CNERIB DTR Guides | Verify applicable official DTR thermal, envelope, and ventilation editions for project climate zone. |
| `NC-0006` | `INTL-DAYLIGHT-SIM` | Daylight Reference (advisory) | Run Radiance/daylight factor & solar glare simulation; 2D windows do not prove daylight adequacy. |
| `NC-0007` | `INTL-ERG-CORRIDOR-NOTE` | Neufert (advisory) | Confirm target corridor width against client accessibility brief (`1,500 mm` provided in halls). |
| `NC-0019` | `daylight_simulation` | `discipline.environmental_simulation` | Dedicated daylight/solar/thermal simulation (e.g., Radiance / EnergyPlus). |
| `NC-0020` | `structural_engineering` | `discipline.structural_rpa2024` | Licensed structural engineer review including F1 NW transfer beam and geotechnical soil report. |

---

## 5. Additional V1.1 Tooling & Renderer Observations (Not Modified)

1. **`src/archi_ai/validator.py` (L655–672):** Door-swing-vs-door-swing collision omits `level_id` equality check, causing false positive `WARN-0002` on vertically stacked doors across floors.
2. **`src/archi_ai/svg_renderer.py` (L155):** `stroke-linecap="square"` on exterior wall centerlines drawn from outer face to outer face produces cosmetic `150 mm` corner ears in the SVG preview (DXF closed polylines do not share this artifact).
3. **`src/archi_ai/svg_renderer.py` (L210–216):** Orange `!` markers do not carry `level_id`, so `WARN-0002` renders on both GF and F1 sheets.
4. **`src/archi_ai/svg_renderer.py` (L129–132, L188–198):** Centered room labels overlap centered furniture/stair labels in compact rooms (purely cosmetic annotation crowding).

---

## 6. CAD / DXF & Visual Deliverables Audit

| File | Type | Verification / Audit Result |
|---|---|---|
| `01_brief.brief.json` | Architectural Brief | Valid vs `schemas/brief.schema.json` (`0` errors) |
| `02_site_analysis.json` | Site Analysis | Parcel `270.00 m²`, `buildable_envelope_mm: null`, 8 explicit data gaps |
| `03_zoning_bubble.json` | Zoning & Bubble Graph | Public/private/service/circulation zones, privacy & wet-stack alignment |
| `04_villa_01_candidate.plan.json` | Canonical Geometry (`mm`) | Integer mm, valid vs `schemas/plan.schema.json` |
| `05_validation_report.json` | Validator Output | Exact stdout from `scripts/validate_plan.py` (`FAIL=0, WARN=1, NOT_CHECKED=8`) |
| `06_villa_01_gf.svg` | GF Visual Check Sheet | Rendered via `scripts/render_svg.py --level lvl_gf`, visually inspected via Chrome PNG |
| `07_villa_01_f1.svg` | F1 Visual Check Sheet | Rendered via `scripts/render_svg.py --level lvl_f1`, visually inspected via Chrome PNG |
| `08_villa_01_gf.dxf` | GF CAD Export (**DXF R2018**) | `AC1032`, `mm ($INSUNITS=4)`, `16` layers, `55` entities, **`audit_errors: 0`**, `audit_fixes: 0`, `draft_watermark: false` |
| `09_villa_01_f1.dxf` | F1 CAD Export (**DXF R2018**) | `AC1032`, `mm ($INSUNITS=4)`, `16` layers, `54` entities, **`audit_errors: 0`**, `audit_fixes: 0`, `draft_watermark: false` |

> **CAD / 3D Honesty Notice:** `ezdxf` exports editable **DXF R2018** only (`native_dwg_supported: false`). Native binary `.dwg` conversion requires AutoCAD or an external converter (e.g., ODA File Converter), not bundled in ARCHI_AI. SketchUp `.skp` integration remains a specification only, not an operational exporter.

---

## 7. Open Questions Requiring Client / Specialist Confirmation Before Next Phase
1. Municipality / wilaya, *livret foncier* / cadastral deed, and communal POS/PDAU *Certificat d'Urbanisme* (setbacks, COS, CES, prospect, max height).
2. Measured topographic contour survey and geotechnical investigation (bearing capacity, groundwater table, RPA 2024 seismic zone & site class).
3. Occupant count, budget envelope, and whether a **garage / off-street parking bay** is required.
4. Whether additional unrequested spaces should be added in a subsequent iteration (family living room, dining area, laundry/utility room, GF cloakroom/storage inside the `5.04 m²` WC bay, outdoor terrace/veranda, or rooftop terrace stair access).
5. Neighboring building heights, boundary overlooking windows (*vues droites / obliques*), perimeter fence/gate alignment, and utility connection inverts.
