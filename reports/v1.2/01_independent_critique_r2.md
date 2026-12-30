# Independent Architectural Evaluation & Critique — `villa-001-r2` (ARCHI_AI V1.2 Round 2)

**Evaluator Role:** Independent Senior Residential Architect & Architectural Evaluation Specialist (NOT the author of `villa-001-r2`)  
**Subject Package (Read-Only):** `/home/antigravity/abed122285/Archi_ai/reports/v1.2/villa-001-r2/` (all 9 files inspected: `01_brief.brief.json`, `02_site_analysis.json`, `03_zoning_bubble.json`, `04_villa_01_r2.plan.json`, `05_validation_report.json`, `06_villa_01_r2_gf.svg`, `07_villa_01_r2_f1.svg`, `08_villa_01_r2_gf.dxf`, `09_villa_01_r2_f1.dxf`)  
**Baseline Rubric Source (Read-Only):** [03_independent_critique.md](../v1.1/03_independent_critique.md) (used strictly for the identical 10-dimension 0–5 rubric and V1.1 baseline scores; zero conclusions copied — every metric below was recomputed fresh via independent read-only Python/Shapely/`ezdxf` audit scripts and verified with `uv run python scripts/validate_plan.py`). Zero files inside `villa-001-r2/` or `reports/v1.1/` were modified.

> [!IMPORTANT]
> **Final Sign-Off & Discipline Disclaimer:** This critique is an independent architectural peer review of a **schematic 2D layout candidate**. It does **NOT** certify building-code compliance, structural adequacy (e.g., Algerian **RPA 2024**), geotechnical safety, MEP engineering, fire/life-safety code compliance, daylight/thermal/airflow simulation, or constructability. Passing deterministic 2D JSON geometry checks (`FAIL: 0`, `WARNING: 0`, `overall_status: NOT_CHECKED`) does **NOT** equate to permit-ready or build-ready architecture. **Final design approval, permit submission, and professional sign-off strictly require a licensed human architect**, supported by a licensed civil/structural engineer, geotechnical engineer, MEP engineer, and environmental simulation specialist.

> [!NOTE]
> **Regulatory Scope & CAD Format Note:** *Arrêté du 30 janvier 2018* (JORADP n° 13, 28 Feb 2018, subsidized promotional housing — **LPA**) is **out of scope** for private individual villas and is **NOT** applied as a mandatory criterion in this critique. Ergonomic ratios and design rules of thumb cited below (Blondel formula, chair push-back, WC centerline gaps, glazing orientation) are strictly **advisory expert heuristic judgment**, never statutory mandates. Exported CAD files (`08_*.dxf`, `09_*.dxf`) are editable **DXF R2018 (`AC1032`)** generated via `ezdxf` — **NOT** native **DWG**.

---

## 1. Executive Verdict

**Overall Score: 35 / 50 (Mean: 3.50 / 5.00 — 70.0%)** *(V1.1 Baseline: **27 / 50**, Mean: 2.70 / 5.00 — 54.0%; **Delta: +8 points**)*  
**Recommendation: TARGETED REVISION (Round 3 Polish) BEFORE SCHEMATIC FREEZE — Do NOT freeze as build-ready.**

`villa-001-r2` represents a **substantial, genuine engineering and spatial upgrade** over V1.1. The author fixed the three most severe V1.1 failures outright:
1. **100.0% Stacked Load-Bearing Structure & Clean Prism Massing:** Every single F1 exterior (`300 mm`) and load-bearing (`200 mm`) wall stacks `100.0%` onto GF exterior/load-bearing walls (`0.00 m²` cantilevers, `0.00 m²` roof step-backs), a conceptual `3×3` RC column grid is introduced, all 9/9 vertical exterior opening pairs align to **`0 mm` centerline offset**, and the NW wet stack aligns `obj_gaine_gf`/`f1` and `obj_wc_gf`/`f1` `100.0%` in XY.
2. **Stair Safety, Clear Archway & Slashed Horizontal Circulation:** `st_main` grows to `5,100 mm` with exact `1,200 mm` flat South and North landings (`op_arch_hall_stair_gf`/`f1` fully clear of risers; Blondel `2R + T = 620 mm`). The foyer console obstruction is gone (`1,100 mm` clear archway). Horizontal circulation plunges `-32.0%` from `26.20 m²` (`20.18%` of net) to **`17.81 m²` (`12.89%` of net)** with **`0.00 m²` dead-end stubs**.
3. **Bioclimatic Siting, Alternate Egress & West Glazing Cut:** SW-corner siting eliminates the four-sided moat and consolidates an East+North shaded outdoor zone (`132.00 m²` raw L-shape; `~86.1 m²` usable terrace+contiguous yard), adds a `23.20 m²` schematic SE parking bay, adds a **second exterior egress door** (`op_door_garden`) directly onto the East terrace, and cuts West glazing from `28.2%` (`8.48 m²`) down to **`4.2%` (`1.12 m²`)**.

However, **strict deterministic auditing uncovered real Round 2 flaws** — several newly introduced while fixing V1.1 — that keep this candidate honestly at **35 / 50** rather than schematic freeze:

1. **Cramped Entry Foyer (`1,300 × 2,100 mm`, Windowless) & Broken Sightline Buffer:** Shrinking `rm_foyer` to `2.73 m²` lets the `1,000 mm` front door sweep `77%` of its width (`150 mm` jamb margins, zero coat storage, `0%` glazing). Aligning `op_door_main` directly with `op_arch_foyer_hall` creates diagonal unoccluded sightlines into **`op_door_laundry` (`8/25` rays)**, **`op_door_kitchen` (`5/25` rays)**, and **`op_arch_hall_stair_gf` (`13/25` rays)** — contradicting `03_zoning_bubble.json` L79 (though `rm_wc_gf` stays `0/25` occluded).
2. **Stair Mid-Landing Window Clash & Central RC Column Squeeze:** `op_win_stair_gf_s` (`Z=[1,000..2,500] mm`) cuts straight across the South mid-landing slab elevation (`Z≈[1,400..1,600] mm`). Meanwhile, central grid column `(6200, 8300)` at `300×300 mm` (`350×350 mm`) protrudes `50 mm` (`75 mm`) into `rm_hall_gf`/`f1` and leaves only **`50 mm` (`25 mm`)** to the `op_door_master` jamb.
3. **Unbuildable Sliding Pocket Door in Load-Bearing Spine & Tight Wet/Kitchen Clearances:** `op_door_dressing` (`800 mm` sliding door) sits inside `200 mm` load-bearing `w_f1_spine` with its North pocket hitting `w_f1_dressing_n` (`Y=7050`) and `op_door_master` (`Y=7200`). Kitchen south chairs sit **`350 mm`** from the wall (`850 mm` table-to-wall), `rm_wc_gf` basin sits **`58.3 mm`** from the door swing arc, `rm_laundry_gf` linen shelf pinches the utility sink to **`200 mm`**, and `rm_kitchen` sink drains **`~4.1 m` horizontally** across two walls to `obj_gaine_gf`.
4. **Lighting & Program Regressions / Gaps:** `rm_kitchen` (`16.17 m²`, `is_habitable: true`) drops to **single-aspect North glazing (`2.16 m²`, `13.4%` floor)** unless `op_door_garden` is explicitly glazed; zero exterior shading is modeled on **`42.73%` (`11.40 m²`) South glazing**; the **formal dining room, family *séjour*, Master en-suite, 3rd bedroom, covered garage, and roof-terrace stair** remain absent despite **`167.40 m²` gross built area** (`+9.62 m²` above V1.1).
5. **DXF Hinge-Side Parity Defect & SVG/Prose Discrepancies:** **`5` of `9` hinged doors** in `08_*.dxf`/`09_*.dxf` render the `DOOR_LEAF_UNIT` hinge at `start` instead of JSON's `hinge_side: "end"`; `op_door_dressing` renders as a plain line indistinguishable from an archway; SVG `Guest WC` and `Laundry / Utility` pills overlap by **`258.0 px²`** (with `Chair`, `Hand Basin`, and `STAIR (20R)` obscured); and cross-doc prose misstates `gaine` size (`400×250` clear vs `300×400` outer) and unboxed garden area (`~88.8 m²` vs exact `83.70 m²`).

---

## 2. Explicit 0–5 Scoring Rubric & V1.1 vs. V1.2 Round 2 Scorecard

| Score | Meaning |
|---:|---|
| **5** | Exceptional schematic quality; zero significant flaws; ready to advance to Design Development pending specialist engineering. |
| **4** | Strong; meets residential expectations cleanly with only minor polish or non-structural refinements required. |
| **3** | Adequate baseline schematic; serviceable concept, but contains notable weaknesses or missed opportunities needing revision. |
| **2** | Weak / flawed; material functional, circulation, siting, compositional, or constructability defects requiring redesign of major elements. |
| **1** | Poor / seriously deficient; fundamental failures undermining usability, safety, or buildability. |
| **0** | Unacceptable / invalid, contradictory, or missing entirely. |

| # | Dimension | V1.1 (`villa-001-e2e`) | V1.2 R2 (`villa-001-r2`) | Delta | Round 2 Key Evidence Summary |
|---:|---|---:|---:|---:|---|
| 1 | Functional Organization | 2 / 5 | **3 / 5** | **+1** | Foyer console fixed, WC right-sized (`2.52 m²`), laundry reclaimed (`3.78 m²`), linear bath (`6.48 m²`), kitchen furnished. Deductions: `1.3 m` foyer squeeze, `350 mm` kitchen S-chair gap, `58.3 mm` WC basin-to-arc, `200 mm` laundry sink pinch, `op_door_dressing` pocket flaw, missing dining/*séjour*/en-suite/3rd bed. |
| 2 | Spatial Hierarchy | 3 / 5 | **3 / 5** | **0** | Horizontal circ (`17.81 m²`) now smaller than salon (`24.01 m²`); WC subordinate to bath (`2.57×`). Offset by squeezed windowless `2.73 m²` foyer, `rm_salon = rm_master` (`24.01 m²`), `2.85:1` dressing sliver, no semi-public *séjour* tier. |
| 3 | Privacy | 4 / 5 | **4 / 5** | **0** | Hard rule satisfied (`6 hops / 7 nodes`); `200 mm` acoustic bed wall; WC `0/25` occluded; `3.0 m` N margin; minimal W openings. Deduction: straight entry-to-hall alignment leaks diagonal sightlines to laundry (`8/25`), kitchen (`5/25`), and stair arch (`13/25`); salon→WC crosses entry. |
| 4 | Circulation | 2 / 5 | **4 / 5** | **+2** | Horizontal circ cut `-32%` (`20.18% → 12.89%` of net; `14.03%` excl. void); `0.00 m²` dead-end stubs; `1,100 mm` clear archway; exact `1,200 mm` flat stair landings (`2R+T=620 mm`); 2nd egress door (`op_door_garden`). Minor flaws: `950 mm` hall console pinch, `1.3 m` foyer, unmodeled tread polygons. |
| 5 | Natural Lighting Potential *(NOT sim)* | 4 / 5 | **3 / 5** | **-1** | West glazing slashed `28.2% → 4.2%` (`1.12 m²`!) + `3/4` main rooms dual-aspect (`26.0–26.2%`). Deductions: `rm_kitchen` dropped to single-aspect N (`13.4%`, garden door unglazed in JSON), windowless `rm_foyer` (`0%`), zero overhangs on `42.7%` South glass (`11.40 m²`), UV window in dressing room, TV faces South window, NOT simulated. |
| 6 | Ventilation Potential *(NOT CFD)* | 3 / 5 | **3 / 5** | **0** | Gains kitchen garden door, dual bath windows (`0.90 m²`), laundry window. Loses V1.1's straight 180° N–S F1 hall breeze tunnel (now single-aspect W). Still no roof stack vent, no VMC specs, `climate: null`, NOT CFD. |
| 7 | Site Integration | 2 / 5 | **4 / 5** | **+2** | Exemplary POS honesty; moat eliminated (SW siting: `W=2.2, S=3.0, N=3.0, E=6.5 m`, CES `31%`); shaded East+North yard (`~86.1 m²` usable terrace+lawn), `23.2 m²` SE parking, direct kitchen→terrace door. Deductions: outdoor zones absent from `.plan.json`/DXF, `88.8` vs `83.7` prose error, salon has no terrace door & views parked car edge. |
| 8 | Geometric Consistency | 3 / 5 | **4 / 5** | **+1** | Independent CLI `FAIL: 0, WARN: 0, PASS: 12`; integer-mm; `21/21` exact wall `room_ids`; `rm_kitchen` `is_habitable: true`; `6 hops / 7 nodes` fixed; DXF `audit()=0`, `0` non-ASCII, `$INSUNITS=4`, area parity. Deductions: **5/9 DXF door hinges flipped** (`end→start`), sliding door = plain line, SVG WC/Laundry pill overlap (`258 px²`), prose mismatches. |
| 9 | Architectural Composition | 2 / 5 | **3 / 5** | **+1** | Pure stacked prism (`0.00 m²` cantilevers, `0.00 m²` roof notches); **9/9 vertical opening pairs aligned to `0 mm` centerline**. Deductions: flat box lost V1.1's South entry canopy, no balconies/shading relief, street-facing closet window, stair slab behind GF window, only 2 bedrooms in `167.4 m²` gross. |
| 10 | Constructability Considerations | 2 / 5 | **4 / 5** | **+2** | **100.0% GF LB/ext support for ALL 6 F1 ext/LB walls**; 3×3 RC column grid; `100%` WC & `gaine` stack; `0` roof step-backs; `2900/300/3200` rhythm. Deductions: `Col (6200,8300)` protrudes `50–75 mm` & `25–50 mm` from Master door, pocket in `200 mm` LB wall, stair mid-landing clashes with `op_win_stair_gf_s`, `~4.1 m` kitchen drain run, small `300×400` gaine, no roof stair. |
| | **TOTAL** | **27 / 50** | **35 / 50** | **+8** | **Mean: 3.50 / 5.00 (70.0%) — Targeted Round 3 Polish Before Freeze** |

---

## 3. Master Independent Audit Metrics (Freshly Computed from `04_villa_01_r2.plan.json`)

> **Disclaimer:** Every figure in Section 3 is **OBJECTIVE MEASURABLE DATA** computed deterministically from integer-millimeter geometry (`m² = mm² / 1_000_000`). Independent execution of `uv run python scripts/validate_plan.py --input reports/v1.2/villa-001-r2/04_villa_01_r2.plan.json` confirmed `overall_status: NOT_CHECKED`, `compliance_status: GEOMETRY_VALID_WITH_UNCHECKED`, `PASS: 12`, `FAIL: 0`, `WARNING: 0`, `NOT_CHECKED: 8` (exact match to `05_validation_report.json`). Zero non-integer geometry coordinates exist.

### 3.1 Room Schedule, Areas, Aspect Ratios & `is_habitable` Audit

| Level | Room ID | Type | Zone | Clear BBox W × D (mm) | Area (`m²`) | AR | Rect? | Brief Target (`m²`) | `is_habitable` | `requires_daylight` | `is_wet_area` |
|---|---|---|---|---|---:|---:|:---:|---:|:---:|:---:|:---:|
| GF | `rm_salon` | `guest_salon` | `public` | `4900 × 4900` | `24.01` | `1.00 : 1` | `True` | `24.0` | **`true`** | `true` | `false` |
| GF | `rm_kitchen` | `kitchen` | `service` | `4900 × 3300` | `16.17` | `1.48 : 1` | `True` | `16.0` | **`true`** ✓ | `true` | `true` |
| GF | `rm_foyer` | `entry_foyer` | `circulation` | `1300 × 2100` | `2.73` | `1.62 : 1` | `True` | `null` | `false` | `false` | `false` |
| GF | `rm_hall_gf` | `hall` | `circulation` | `3600 × 4300` (L) | `8.58` | `1.19 : 1` | `False` | `null` | `false` | `false` | `false` |
| GF | `rm_stair_gf` | `stairwell` | `circulation` | `2200 × 5100` | `11.22` | `2.32 : 1` | `True` | `null` | `false` | `false` | `false` |
| GF | `rm_wc_gf` | `wc` | `service` | `1400 × 1800` | `2.52` | `1.29 : 1` | `True` | `2.4` | `false` | `false` | `true` |
| GF | `rm_laundry_gf` | `laundry` | `service` | `2100 × 1800` | `3.78` | `1.17 : 1` | `True` | `3.8` | `false` | `false` | `true` |
| F1 | `rm_master` | `master_bedroom` | `private` | `4900 × 4900` | `24.01` | `1.00 : 1` | `True` | `20.0` | **`true`** | `true` | `false` |
| F1 | `rm_dressing_f1` | `storage` | `private` | `1300 × 3700` | `4.81` | `2.85 : 1` | `True` | `4.8` | `false` | `false` | `false` |
| F1 | `rm_bed2` | `bedroom` | `private` | `4900 × 3300` | `16.17` | `1.48 : 1` | `True` | `14.0` | **`true`** | `true` | `false` |
| F1 | `rm_stair_f1` | `stairwell` | `circulation` | `2200 × 5100` | `11.22` | `2.32 : 1` | `True` | `null` | `false` | `false` | `false` |
| F1 | `rm_hall_f1` | `hall` | `circulation` | `3600 × 2700` (L) | `6.50` | `1.33 : 1` | `False` | `null` | `false` | `false` | `false` |
| F1 | `rm_bath_f1` | `bathroom` | `service` | `3600 × 1800` | `6.48` | `2.00 : 1` | `True` | `6.0` | `false` | `false` | `true` |

- **L-Shaped Hall Arm Breakdown (both `1,300 mm` clear width):** `rm_hall_gf` = North leg `3,600 × 1,300 mm` (`4.68 m²`) + South stem `1,300 × 3,000 mm` (`3.90 m²`); `rm_hall_f1` = North leg `3,600 × 1,300 mm` (`4.68 m²`) + South stem `1,300 × 1,400 mm` (`1.82 m²`). Dead-end stubs = **`0.00 m²`**.
- **`rm_kitchen` `is_habitable` Audit:** Reclassified to **`is_habitable: true`** (eat-in kitchen, `16.17 m²`, `requires_daylight: true`, `zone: "service"`, `is_wet_area: true`). For strict apples-to-apples comparison against V1.1 (`is_habitable: false`):
  - `is_habitable: true` incl. `rm_kitchen` = **`80.36 m²`** (`58.15%` of total net) *[V1.1 basis: `74.35 m²`, `57.27%`]*.
  - `is_habitable: true` excl. `rm_kitchen` = **`64.19 m²`** (`46.45%` of total net) *[V1.1 basis: `58.35 m²`, `44.94%`]*.
- **Level Net Totals:** `lvl_gf` = **`69.01 m²`** (7 rooms); `lvl_f1` = **`69.19 m²`** (6 rooms); **Total Net Interior** = **`138.20 m²`** (`126.98 m²` excluding the `11.22 m²` F1 stair void). Same-level room overlaps = **`0`**.
- **Level Gross Totals (Shapely union of rooms + walls):** `lvl_gf` = **`83.70 m²`** (`9,300 × 9,000 mm`; wall area `14.69 m²` = `17.55%`, net/gross = `82.45%`); `lvl_f1` = **`83.70 m²`** (wall area `14.51 m²` = `17.34%`, net/gross = `82.66%`); **Total Gross (GF+F1)** = **`167.40 m²`**. F1 cantilever = **`0.00 m²`**; exposed GF roof step-back = **`0.00 m²`**.
- **Zone Shares (of `138.20 m²` total net):** `private` = **`44.99 m²` (`32.55%`)**, `circulation` = **`40.25 m²` (`29.12%`)**, `service` = **`28.95 m²` (`20.95%`)**, `public` = **`24.01 m²` (`17.37%`)**.
- **Site Indicators & Unbuilt Yard Consolidation:** Parcel = `270.00 m²` (`18,000 × 15,000 mm`); **CES** = **`31.00%`**; **COS** = **`0.620`**; **Unbuilt yard** = **`186.30 m²` (`69.00%`)**. Margins: West `2,200 mm`, South `3,000 mm`, North `3,000 mm`, **East `6,500 mm`**.
  - Boxed schematic zones (`02_site_analysis.json`): `ext_parking_driveway_se` = `23.20 m²` (`4.0 × 5.8 m`), `ext_terrace_east` = `20.00 m²` (`4.0 × 5.0 m`), `ext_forecourt_south` = `39.60 m²` (`13.2 × 3.0 m`), `ext_service_passage_west` = `19.80 m²` (`2.2 × 9.0 m`). Subtotal = `102.60 m²`.
  - **Exact unboxed remainder** = `270.00 − 83.70 − 102.60` = **`83.70 m²`** *(prose L93 states `"~88.8 m²"` — **`5.10 m²` overstatement**!)*. That `83.70 m²` breaks down into: North continuous strip `47.40 m²` (`15.8 × 3.0 m`), East-of-terrace strip `13.50 m²` (`2.5 × 5.4 m`), East-North gap `5.20 m²` (`6.5 × 0.8 m`), **plus** marginal slivers: NW corner `6.60 m²` (`2.2 × 3.0 m`), parking–bldg gap `4.76 m²` (`1.7 × 2.8 m`), East-of-parking `4.64 m²` (`0.8 × 5.8 m`), parking–terrace gap `1.60 m²` (`4.0 × 0.4 m`).
  - **Is the East garden usable?** **YES — substantially more usable than V1.1's moat.** The paved terrace (`20.00 m²`) plus contiguous shaded E+N lawn (`47.40 + 13.50 + 5.20 = 66.10 m²`) form **`86.10 m²`** of real connected outdoor space (`132.00 m²` raw East+North L-shape incl. SE corner). Caveat: the largest **single unencumbered rectangular lawn** excluding the terrace is `6.5 × 3.8 m = 24.70 m²` (NE) and `2.5 × 9.2 m = 23.00 m²` (E strip), and the **largest rectangular terrace+yard bay** is `6.5 × 9.2 m = 59.80 m²` (East side north of parking). None of these outdoor polygons exist inside `04_villa_01_r2.plan.json`.

### 3.2 Horizontal Circulation vs. Stairwell Breakdown

| Component | GF (`m²`) | F1 (`m²`) | Total (`m²`) | % of Total Net (`138.20 m²`) | % of Net excl. F1 Void (`126.98 m²`) | % of `is_hab` incl. Kitchen (`80.36 m²`) | % of `is_hab` excl. Kitchen (`64.19 m²`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Halls only** (`rm_hall_gf`, `rm_hall_f1`) | `8.58` | `6.50` | `15.08` | `10.91%` | `11.88%` | `18.77%` | `23.49%` |
| **Entry Foyer** (`rm_foyer`) | `2.73` | — | `2.73` | `1.98%` | `2.15%` | `3.40%` | `4.25%` |
| **Horizontal Circulation Subtotal** | **`11.31`** | **`6.50`** | **`17.81`** | **`12.89%`** | **`14.03%`** | **`22.16%`** | **`27.75%`** |
| **Stairwell** (`rm_stair_gf`, `rm_stair_f1`) | `11.22` | `11.22` | `22.44` | `16.24%` | `17.67%` *(both)* / `8.84%` *(GF only)* | `27.92%` | `34.96%` |
| **Combined `zone="circulation"`** | **`22.53`** | **`17.72`** | **`40.25`** | **`29.12%`** | **`31.70%`** *(excl. void only from denom.)* | **`50.09%`** | **`62.70%`** |

- *(Level shares: Horizontal GF = `16.39%` of GF net `69.01 m²`; Horizontal F1 = `9.39%` of F1 net `69.19 m²`, or `11.21%` of F1 net excl. stair void `57.97 m²`. Note: `total net excl. void` with GF stair only = `29.03 / 126.98 = 22.86%` combined circulation.)*

### 3.3 Exterior Window Inventory, Orientation & Vertical Alignment *(NOT Daylight Simulation)*

| Room | `Hab/Day` | Win Cnt (Faces) | Ext. Wall Len (mm) | Sum Win W (mm) | Win W / Ext. Len | Opening Area (`m²`) | Area / Gross Ext. Wall (`h=2900`) | Area / Floor |
|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| `rm_salon` | `T/T` | `2 (E, S)` | `9,804` | `4,200` (`2200+2000`) | `42.8%` | `6.30` | `22.2%` | `26.2%` |
| `rm_kitchen` | `T/T` | **`1 (N)`** ⚠️ | `8,204` | `1,800` | `21.9%` | **`2.16`** | **`9.1%`** | **`13.4%`** |
| `rm_foyer` | `F/F` | **`0 (-)`** ⚠️ | `1,302` | `0` | `0.0%` | **`0.00`** | `0.0%` | `0.0%` |
| `rm_hall_gf` | `F/F` | `1 (W)` | `1,302` | `800` | `61.4%` | `0.56` | `14.8%` | `6.5%` |
| `rm_stair_gf` | `F/F` | `1 (S)` | `7,304` | `1,200` | `16.4%` | `1.80` | `8.5%` | `16.0%` |
| `rm_wc_gf` | `F/F` | `1 (N)` | `3,204` | `700` | `21.8%` | `0.42` | `4.5%` | `16.7%` |
| `rm_laundry_gf` | `F/F` | `1 (N)` | `2,102` | `800` | `38.1%` | `0.48` | `7.9%` | `12.7%` |
| `rm_master` | `T/T` | `2 (E, S)` | `9,804` | `4,200` (`2200+2000`) | `42.8%` | `6.30` | `22.2%` | `26.2%` |
| `rm_dressing_f1` | `F/F` | `1 (S)` | `1,302` | `1,000` | **`76.8%`** | `1.20` | `31.8%` | `24.9%` |
| `rm_bed2` | `T/T` | `2 (E, N)` | `8,204` | `3,000` (`1200+1800`) | `36.6%` | `4.20` | `17.7%` | `26.0%` |
| `rm_stair_f1` | `F/F` | `1 (S)` | `7,304` | `1,200` | `16.4%` | `1.80` | `8.5%` | `16.0%` |
| `rm_hall_f1` | `F/F` | `1 (W)` | `1,302` | `800` | `61.4%` | `0.56` | `14.8%` | `8.6%` |
| `rm_bath_f1` | `F/F` | `2 (N)` | `5,404` | `1,500` (`700+800`) | `27.8%` | `0.90` | `5.7%` | `13.9%` |

- **Total Exterior Window Area (`16` windows):** **`26.68 m²`** (GF = `11.72 m²`, F1 = `14.96 m²`).
  - **South:** **`11.40 m²` (`42.73%`, 5 windows)** — zero overhangs/shading modeled.
  - **East:** **`7.68 m²` (`28.79%`, 3 windows)**.
  - **North:** **`6.48 m²` (`24.29%`, 6 windows)**.
  - **West:** **`1.12 m²` (`4.20%`, 2 high clerestories, `sill=1,500 mm`)** *(down from V1.1's `8.48 m²` / `28.2%`!)*.
- **Vertical Exterior Opening Alignment (GF vs. F1 — exact mm offsets):**

| Facade | GF Opening (Span, W, Sill–Head) | F1 Opening (Span, W, Sill–Head) | Centerline Offset | Edge Diffs (Start / End) |
|---|---|---|---:|---:|
| **S** | `op_win_stair_gf_s` (`X=3000..4200`, `1200`, `1000–2500`) | `op_win_stair_f1_s` (`X=3000..4200`, `1200`, `1000–2500`) | **`0 mm`** ✓ | `0 / 0 mm` |
| **S** | `op_door_main` (`X=4950..5950`, `1000`, `0–2200`) | `op_win_dressing_s` (`X=4950..5950`, `1000`, `1000–2200`) | **`0 mm`** ✓ | `0 / 0 mm` |
| **S** | `op_win_salon_s` (`X=7650..9850`, `2200`, `900–2400`) | `op_win_master_s` (`X=7650..9850`, `2200`, `900–2400`) | **`0 mm`** ✓ | `0 / 0 mm` |
| **E** | `op_win_salon_e` (`Y=4800..6800`, `2000`, `900–2400`) | `op_win_master_e` (`Y=4800..6800`, `2000`, `900–2400`) | **`0 mm`** ✓ | `0 / 0 mm` |
| **E** | `op_door_garden` (`Y=9550..10550`, `1000`, `0–2150`) | `op_win_bed2_e` (`Y=9450..10650`, `1200`, `900–2300`) | **`0 mm`** ✓ | `-100 / +100 mm` *(symmetrical)* |
| **N** | `op_win_wc_gf_n` (`X=2850..3550`, `700`, `1700–2300`) | `op_win_bath_f1_n1` (`X=2850..3550`, `700`, `1700–2300`) | **`0 mm`** ✓ | `0 / 0 mm` |
| **N** | `op_win_laundry_n` (`X=4650..5450`, `800`, `1700–2300`) | `op_win_bath_f1_n2` (`X=4650..5450`, `800`, `1700–2300`) | **`0 mm`** ✓ | `0 / 0 mm` |
| **N** | `op_win_kitchen_n` (`X=7850..9650`, `1800`, `1100–2300`) | `op_win_bed2_n` (`X=7850..9650`, `1800`, `900–2300`) | **`0 mm`** ✓ | `0 / 0 mm` |
| **W** | `op_win_hall_gf_w` (`Y=8750..9550`, `800`, `1500–2200`) | `op_win_hall_f1_w` (`Y=8750..9550`, `800`, `1500–2200`) | **`0 mm`** ✓ | `0 / 0 mm` |

- **Disclaimer:** Opening areas exclude frames, mullions, VT/SHGC, exterior obstructions, and shading. This is **NOT** a daylight factor, UDI, ASE, or thermal simulation (`NC-0005`, `NC-0019`).

### 3.4 Shortest BFS Hop Distances (Edges vs. Nodes) & Alternate Exterior Egress

| From | To | Hops (Edges) | Nodes | Shortest Path (Merged `exterior`) |
|---|---|---:|---:|---|
| **`rm_salon`** | **`rm_master`** | **`6`** | **`7`** | `rm_salon → rm_foyer → rm_hall_gf → rm_stair_gf → rm_stair_f1 → rm_hall_f1 → rm_master` |
| `rm_salon` | `rm_bed2` | `6` | `7` | `rm_salon → rm_foyer → rm_hall_gf → rm_stair_gf → rm_stair_f1 → rm_hall_f1 → rm_bed2` |
| `rm_salon` | `rm_kitchen` | **`3`** | `4` | `rm_salon → rm_foyer → rm_hall_gf → rm_kitchen` *(or via `exterior` = also `3` hops)* |
| **`rm_salon`** | **`rm_wc_gf`** | **`3`** | **`4`** | `rm_salon → rm_foyer → rm_hall_gf → rm_wc_gf` |
| **`rm_foyer`** | **`rm_hall_gf`** | **`1`** | **`2`** | `rm_foyer → rm_hall_gf` |
| **`rm_master`** | **`rm_dressing_f1`** | **`1`** | **`2`** | `rm_master → rm_dressing_f1` |
| **`rm_master`** | **`rm_bath_f1`** | **`2`** | **`3`** | `rm_master → rm_hall_f1 → rm_bath_f1` |
| `rm_bed2` | `rm_bath_f1` | `2` | `3` | `rm_bed2 → rm_hall_f1 → rm_bath_f1` |
| **`exterior`** | **`rm_kitchen`** | **`1`** | **`2`** | `exterior → rm_kitchen` *(**via `op_door_garden`, East**; **`3 hops / 4 nodes`** via `exterior_south`!)* |
| `exterior_south` | `rm_foyer` / `rm_salon` / `rm_hall_gf` | `1` / `2` / `2` | `2` / `3` / `3` | Via `op_door_main` (`1,000 × 2,200 mm`, `is_egress: true`) |
| `exterior_south` | `rm_wc_gf` / `rm_laundry_gf` | `3` / `3` | `4` / `4` | `exterior_south → rm_foyer → rm_hall_gf → {wc, laundry}` |
| `exterior_east` | `rm_kitchen` / `rm_hall_gf` / `rm_foyer` / `rm_salon` | `1` / `2` / `3` / `4` | `2` / `3` / `4` / `5` | Via `op_door_garden` (`1,000 × 2,150 mm`, `is_egress: true`) |
| `exterior_south` or `east` | `rm_master` / `rm_bed2` / `rm_bath_f1` | `6` / `6` / `6` | `7` / `7` / `7` | Single F1 stair (`rm_stair_f1 → rm_stair_gf`), then **2 independent GF exits** (`S` or `E`) |
| `exterior` | `rm_dressing_f1` | `7` | `8` | Deepest room in villa (`... → rm_master → rm_dressing_f1`) |

- **Alternate Exterior Egress:** **2** GF exterior `is_egress: true` doors (`op_door_main` South, `op_door_garden` East). Direct kitchen egress = ~`5.2–6.5 m` from NW corner; salon-to-main = ~`8.0 m`; F1 bedrooms descend single `st_main` (~`20–24 m` schematic travel to `op_door_main`).
- **2D Occluded Sightline Audit (Exact GF Wall-Cut Ray-Casting):**
  - `op_door_main → op_wc_gf_door`: **`0/25` rays** *(100% occluded ✓)*
  - `op_door_main → op_door_laundry`: **`8/25` rays unoccluded** ⚠️ *(diagonal past `w_gf_stair_e` end `Y=8450`!)*
  - `op_door_main → op_door_kitchen`: **`5/25` rays unoccluded** ⚠️ *(diagonal past `op_arch_foyer_hall` E jamb `X=6000`!)*
  - `op_door_main → op_arch_hall_stair_gf`: **`13/25` rays unoccluded** ⚠️ *(directly visible down corridor!)*
  - `op_door_salon → op_door_kitchen` / `op_door_wc_gf`: **`0/25` rays** *(both occluded ✓)*
  - `op_door_garden → op_door_wc_gf` / `op_door_laundry`: **`0/25` rays** *(occluded ✓)*

### 3.5 Wet-Room Vertical XY Overlap & Fixture Stack Alignment

| GF Entity | Area (`m²`) | F1 Entity | Area (`m²`) | XY Overlap (`m²`) | % of GF | % of F1 |
|---|---:|---|---:|---:|---:|---:|
| `rm_wc_gf` | `2.52` | `rm_bath_f1` | `6.48` | `2.52` | **`100.0%`** | `38.9%` |
| `rm_laundry_gf` | `3.78` | `rm_bath_f1` | `6.48` | `3.78` | **`100.0%`** | `58.3%` |
| `UNION(rm_wc_gf, rm_laundry_gf)` *(net rooms)* | `6.30` | `rm_bath_f1` | `6.48` | **`6.30`** | `100.0%` | **`97.22%`** |
| `UNION(+ w_gf_wc_laundry 100 mm partition)` | `6.48` | `rm_bath_f1` | `6.48` | **`6.48`** | `100.0%` | **`100.00%`** |
| `rm_kitchen` | `16.17` | `rm_bath_f1` | `6.48` | **`0.00`** | **`0.0%`** | **`0.0%`** (`dx=200 mm`) |
| `obj_gaine_gf` (`300×400`) | `0.12` | `obj_gaine_f1` (`300×400`) | `0.12` | **`0.12`** | **`100.0%`** | **`100.0%`** |
| `obj_wc_gf` (`380×650`) | `0.247` | `obj_wc_f1` (`380×650`) | `0.247` | **`0.247`** | **`100.0%`** | **`100.0%`** |
| `obj_basin_gf` (`320×400`) | `0.128` | `obj_vanity_f1` (`680×480`) | `0.326` | `0.000` | `0.0%` | `0.0%` *(East side vs North wall)* |
| `obj_washer_gf` / `obj_utility_sink_gf` | `0.360` / `0.358` | `obj_tub_f1` (`1700×700`) | `1.190` | `0.360` / `0.358` | **`100.0%`** | `30.3%` / `30.0%` |

- **Kitchen Horizontal Drain Run:** `obj_kitchen_counter_n` West edge (`X=6900`, separated from spine by `600 mm` fridge!) to `obj_gaine_gf` East edge (`X=2800`) = **`4,100 mm`** (`4,250 mm` to gaine center), crossing `200 mm` `w_gf_spine`, `2,100 mm` `rm_laundry_gf`, `100 mm` `w_gf_wc_laundry`, and `1,100 mm` `rm_wc_gf`.

### 3.6 F1-to-GF Wall Load-Bearing Continuity (Exact Shapely) & RC Grid Check

| F1 Wall ID | Type | `T` (mm) | Len (mm) | Area (`m²`) | % Over GF Ext/LB | % Over GF Partition | % Over Open Space | GF Room Below / Note |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `w_f1_ext_s` | `exterior` | `300` | `9,300` | `2.790` | **`100.0%`** ✓ | `0.5%` | **`0.0%`** | None |
| `w_f1_ext_e` | `exterior` | `300` | `9,000` | `2.700` | **`100.0%`** ✓ | `0.0%` | **`0.0%`** | None |
| `w_f1_ext_n` | `exterior` | `300` | `9,300` | `2.790` | **`100.0%`** ✓ | `0.5%` | **`0.0%`** | None |
| `w_f1_ext_w` | `exterior` | `300` | `9,000` | `2.700` | **`100.0%`** ✓ | `1.1%` | **`0.0%`** | None |
| `w_f1_spine` | `load_bearing` | `200` | `8,700` | `1.740` | **`100.0%`** ✓ | `1.1%` | **`0.0%`** | None |
| `w_f1_cross_e` | `load_bearing` | `200` | `5,150` | `1.030` | **`100.0%`** ✓ | `0.0%` | **`0.0%`** | None |
| `w_f1_stair_e` | `partition` | `100` | `5,300` | `0.530` | `2.8%` | **`100.0%`** *(+LB ends)* | **`0.0%`** | Stacked over `w_gf_stair_e` |
| `w_f1_stair_n` | `partition` | `100` | `2,450` | `0.245` | `6.1%` | **`100.0%`** *(+LB ends)* | **`0.0%`** | Stacked over `w_gf_stair_n` |
| **`w_f1_dressing_n`** | `partition` | `100` | `1,450` | `0.145` | `6.9%` | `3.4%` | **`89.7%`** | `rm_hall_gf` (`0.130 m²`, non-LB hollow brick on slab) |
| `w_f1_wet_s` | `partition` | `100` | `3,850` | `0.385` | `6.5%` | **`100.0%`** *(+LB ends)* | **`0.0%`** | Stacked over `w_gf_wet_s` |

*(Percentages over GF Ext/LB + Partition slightly exceed 100% at wall T-junctions where two orthogonal GF wall footprints meet under a corner.)*

- **Wall `room_ids` Metadata Audit (all 21 walls):** **`21 / 21` EXACT match** (`0` missing, `0` extra touching rooms within `1 mm`!).
- **Schematic `3×3` RC Column Grid Test** (`grid_x=[2350, 6200, 11350]`, `grid_y=[3150, 8300, 11850]`; bays `3.85 × 5.15 m`, `5.15 × 3.55 m`):
  - At **`300×300 mm`**: 7/9 columns stay inside `300 mm` perimeter walls with zero room intrusion. **`(6200, 3150)`** leaves **`100 mm`** pier to `op_door_main` & `op_win_dressing_s`. **`(6200, 8300)`** protrudes **`50 mm`** past `200 mm` `w_*_spine` into `rm_hall_gf`/`f1` (`15,000 mm²` each) and `2,500 mm²` into `rm_salon`/`rm_kitchen`/`rm_master`/`rm_bed2`, leaving only **`50 mm`** pier to `op_door_master` (`150 mm` to `op_door_kitchen`/`op_door_bed2`)!
  - At **`350×350 mm`** (more realistic minimum under RPA 2024 in higher seismic zones, *to be sized by engineer*): **`(6200, 8300)`** shrinks the `op_door_master` pier to **`25 mm`** and protrudes `75 mm` (`26,250 mm²`) into both halls; **`(2350, 8300)`** intrudes `6,875 mm²` into `rm_stair_gf`/`f1`; **`(6200, 3150)`** drops to **`75 mm`** pier at `op_door_main`.

### 3.7 Stair Geometry, Blondel Formula & 3D Elevation Clash Check

- **Shaft (`st_main`):** `2,200 × 5,100 mm` (`11.22 m²`, `X=[2500..4700], Y=[3300..8400]`).
- **Risers & Treads:** `20R × 160 mm = 3,200 mm` (exact match to `floor_to_floor_mm = 3,200 mm`); `T = 300 mm`; slope = **`28.07°`**; flight width = `1,000 mm × 2` + `200 mm` open well = `2,200 mm`.
- **Blondel Formula *(advisory ergonomics only)*:** `2R + T = 2(160) + 300 =` **`620 mm`** (inside common advisory `600–640 mm` comfort range).
- **Plan-Length & Landing Verification (`10R` / `9T` per flight):**
  - South turn landing (`1,200 mm`): `Y=[3300..4500]` *(building-local `ly=[300..1500]`, exact!)*
  - Flight runs (`9 × 300 = 2,700 mm`): `Y=[4500..7200]` *(`ly=[1500..4200]`)*
  - North arrival/departure landing (`1,200 mm`): `Y=[7200..8400]` *(`ly=[4200..5400]`, exact!)*
  - **Total = `1,200 + 2,700 + 1,200 = 5,100 mm` EXACT!**
  - `op_arch_hall_stair_gf` & `op_arch_hall_stair_f1` (`Y=[7300..8300]`, `1,000 mm` wide) overlap the **flat North landing `Y=[7200..8400]` by `1,000 mm` (`0 mm` overlap onto risers!)**, with `100 mm` side piers on both jambs.
- **Head Height & Well:** Full `2,200 × 5,100 mm` shaft void on F1; flights do not overlap vertically. Under roof soffit (`Z=6,100 mm`), headroom is `6,100 mm` at GF start, `4,500 mm` at mid-landing (`Z=1,600 mm`), and `2,900 mm` at F1 arrival (`Z=3,200 mm`).
- **3D Mid-Landing Window Clash ⚠️:** **`op_win_stair_gf_s`** (`X=[3000..4200]`, `sill=1,000`, `head=2,500`, **`Z=[1,000..2,500] mm`**) spans directly across the **South mid-landing RC slab (`Z≈[1,400..1,600] mm`)**! `op_win_stair_f1_s` (`Z=[4,200..5,700]`) clears cleanly.
- **Metadata Flaw:** No tread/riser/landing polygons exist in JSON; `direction` prose ambiguously says `"down Flight 1 S"` and omits which lane (`E` vs `W`) is Flight 1.

### 3.8 DXF Structural & Parity Audit (`08_villa_01_r2_gf.dxf` & `09_villa_01_r2_f1.dxf`)

| Metric | `08_villa_01_r2_gf.dxf` | `09_villa_01_r2_f1.dxf` | Verdict |
|---|---|---|---|
| DXF Version / Size | `AC1032` (R2018) / `79,976 B` | `AC1032` (R2018) / `78,215 B` | `PASS` *(DXF only, not DWG)* |
| `$INSUNITS` | `4` (millimeters) | `4` (millimeters) | `PASS` |
| `ezdxf` `doc.audit()` | **`0` errors / `0` fixes** | **`0` errors / `0` fixes** | `PASS` |
| `ARCHI_TXT` Text Style Font | `arial.ttf` (used by `9/9` TEXT) | `arial.ttf` (used by `8/8` TEXT) | `PASS` |
| Non-ASCII `TEXT`/`MTEXT` (incl. blocks) | **`0`** | **`0`** | `PASS` |
| Entity Totals (`msp`) | `72` (`40 LWP, 9 TEXT, 13 INS, 3 LINE, 6 DIM, 1 CIR`) | `63` (`33 LWP, 8 TEXT, 12 INS, 3 LINE, 6 DIM, 1 CIR`) | `PASS` |
| Layer Parity vs JSON | `EXT:4, LOAD:2, INT:5, ROOM:7, FURN:20, WIN:7, STAIR:1, SITE:1, DIM:6 (4+2 site)` | `EXT:4, LOAD:2, INT:4, ROOM:6, FURN:15, WIN:9, STAIR:1, SITE:1, DIM:6 (4+2 site)` | `PASS` *(areas match 100%)* |
| Empty Warning/Setback Layers | `A-SETBACK: 0`, `A-DRAFT-WARN: 0` | `A-SETBACK: 0`, `A-DRAFT-WARN: 0` | `PASS` |
| **`A-DOOR` Hinge-Side Parity** ⚠️ | `3/6` doors flipped (`garden`, `kitchen`, `wc_gf`!) | `2/3` doors flipped (`master`, `bath_f1`!) | **`FAIL` (5/9 doors)** |
| Sliding Door Representation | N/A | `op_door_dressing` = plain solid `LINE` (same as archway) | **`WARNING`** |
| Text Heights (modelspace mm) | `180, 220, 260 mm` | `180, 220, 260 mm` | `PASS` |

- **Root Cause Observed in DXF:** `DOOR_LEAF_UNIT` defines hinge at `(0,0)`, leaf along `+X`, arc `0°→90°`. The exporter inserts every hinged door at its `start` offset regardless of JSON `"hinge_side": "end"` (and on the wall centerline rather than inner face). All `DIMENSION` entities carry `<>` associative text (measurements confirmed exact from `defpoint2/defpoint3`: `18000`, `15000`, `9300`, `9000`, `4900`, `5100` GF / `3600` F1).

### 3.9 Furniture/Door-Swing Overlaps & SVG Check-Sheet Audit

- **Same-level overlaps (`04_villa_01_r2.plan.json`):** `0` furniture overlaps, `0` out-of-room objects, `0` same-level door-swing-vs-furniture clashes, `0` same-level door-swing-vs-door clashes, `0` archway/sliding-door throat (`±600 mm`) clashes. *(Closest gap: `op_door_wc_gf` arc ↔ `obj_basin_gf` = **`58.3 mm`**!)*
- **Cross-level door-swing XY overlaps (properly ignored by validator):** `op_door_kitchen × op_door_bed2 = 0.4972 m²`, `op_door_laundry × op_door_bath_f1 = 0.1942 m²`, `op_door_wc_gf × op_door_bath_f1 = 0.0093 m²`.
- **SVG Check Sheets (`06_villa_01_r2_gf.svg`, `07_villa_01_r2_f1.svg`):**
  - Clean sharp `<polygon>` walls (no `stroke-linecap` ears) and zero orange `!` warning markers.
  - **Label Collisions:** GF **`Guest WC` pill overlaps `Laundry / Utility` pill by `258.0 px²`**; `Chair` × 2 obscured under `Kitchen` pill; `Hand Basin` obscured under `Guest WC` pill; `STAIR (20R)` obscured under `Stairwell` pill on **both** GF and F1; `9` GF / `8` F1 furniture labels overflow their polygon widths (e.g., `Gaine Technique` `~72 px` inside `14 px` box, `Storage / Coat Rack` `~91 px` inside `19 px` box); narrow-room pills (`Entry Foyer`, `Master Dressing`, `Guest WC`, `Laundry / Utility`) spill past room walls.

---

## 4. Detailed Evaluation Across All 10 Rubric Dimensions

### 4.1 Functional Organization — **3 / 5** *(V1.1: 2 / 5, +1)*

**OBJECTIVE MEASURABLE DATA**
- All client-stated minimums met/exceeded: `rm_salon` (`24.01 m²`, `4,900 mm`), `rm_kitchen` (`16.17 m²`, `3,300 mm`), `rm_wc_gf` (`2.52 m²`, `2.40 m²` net of `gaine`), `rm_master` (`24.01 m²`, `4,900 mm`), `rm_bed2` (`16.17 m²`, `3,300 mm`), `rm_bath_f1` (`6.48 m²`, `1,800 mm`). Derived spaces: `rm_laundry_gf` (`3.78 m²`), `rm_dressing_f1` (`4.81 m²`).
- `rm_foyer` (`1,300 × 2,100 mm`): `op_door_main` (`1,000 mm` leaf) spans `X=[4950..5950]` leaving `150 mm` W/E jamb margins; open leaf reaches `Y=4300` (`100 mm` south of `op_door_salon` at `Y=4400..5300`, `1,100 mm` south of `op_arch_foyer_hall`). Zero foyer storage.
- `rm_kitchen`: `obj_kitchen_table` (`1,400 × 850 mm`) + `4` chairs (`450 × 450 mm`): `obj_kchair_s1/s2` back-to-South-wall = **`350 mm`** (table edge to wall = **`850 mm`**); `obj_kchair_n1/n2` back-to-counter = **`500 mm`** (table edge to counter = **`1,000 mm`**); table E edge to `op_door_garden` arc = `950 mm`; table W edge to `op_door_kitchen` arc = `650 mm`; fridge (`600×750`) + tall pantry (`500×850`) + counter (`3,600×600`).
- `rm_wc_gf` (`1,400 × 1,800 mm`): `op_door_wc_gf` arc (`Y=10700`) clears `obj_wc_gf` front by **`350 mm`** (`1,150 mm` to S wall) and clears `obj_basin_gf` (`320×400 mm`, `X=3580..3900, Y=10750..11150`) by **`58.3 mm`** (`50 mm` in Y). WC centerline `X=3190` clears `gaine` by `390 mm` and basin by `390 mm`.
- `rm_laundry_gf` (`2,100 × 1,800 mm`): `obj_washer_gf` (`600×600`) clears door arc by **`400 mm`** (`1,200 mm` to S wall); `obj_linen_shelf_gf` (`400×1,000`, `Y=9950..10950`) clears `obj_utility_sink_gf` front (`Y=11150`) by **`200 mm`**; `750 mm` empty gap west of washer.
- `rm_bath_f1` (`3,600 × 1,800 mm`): linear N-wall layout — `gaine` → `200 mm` → `WC` (`390 mm` CL to gaine, `410 mm` CL to vanity) → `220 mm` → `vanity` (`680×480`) → `120 mm` → `bathtub` (`1,700×700`); clear frontages to S wall = `1,100–1,320 mm` (`350 mm` past door arc at WC, `520 mm` at vanity).
- `rm_dressing_f1` (`1,300 × 3,700 mm`): `550 mm` wardrobe leaves **`750 mm`** clear aisle; `1,000 mm` empty South bay (`Y=3300..4300`); `op_door_dressing` (`800 mm` sliding, `Y=5600..6400`) pocket collides with `w_f1_dressing_n` (`Y=7050`) + `op_door_master` (`Y=7200`) to North or cuts `200 mm` LB `w_f1_spine` to South.
- `rm_master` (`4,900×4,900`): `1,800×2,000` bed, `400 mm` gap from `op_door_master` arc to nightstand, `1,750 mm` desk-chair-to-bed-foot; `rm_bed2` (`4,900×3,300`): `400 mm` door-arc-to-wardrobe, `750 mm` desk-chair-to-bed-side (`1,250 mm` desk-to-bed), `100 mm` bed-to-E-wall.
- Absent Algerian villa program spaces: formal dining room, family *séjour*, Master en-suite bathroom, 3rd bedroom, covered garage, roof-terrace stair.

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** Reclaiming the under-bath wet bay into a crisp **`2.52 m²` Guest WC + `3.78 m²` Laundry/Utility** and rearranging `rm_bath_f1` linearly along the `3.6 m` wet wall are textbook residential design improvements. `rm_salon`, `rm_master`, and `rm_bed2` furnish cleanly and generously.
- **Remaining Weaknesses:**
  - **`rm_foyer` (`1.30 m` wide) feels squeezed** for a `167 m²` villa — opening a `1.0 m` entrance door traps guests against the jamb with no room for two people to greet comfortably or hang coats/drop shoes (forced instead into `rm_laundry_gf` across the hall!).
  - **`rm_kitchen` seating** is improved over V1.1 (`4` chairs now modeled), yet `850 mm` table-to-South-wall (`350 mm` behind chairs) is uncomfortable to slide out or pass behind, and sitting on the North side parks people inside the `1,000 mm` counter working aisle.
  - **`rm_wc_gf` (`58.3 mm` basin-to-arc)** and **`rm_laundry_gf` (`200 mm` shelf-to-sink)** show micro-ergonomic crowding that a 5-minute fixture tweak fixes completely (e.g., flip `op_door_wc_gf` outward/pocket or shift basin slightly; move `obj_linen_shelf_gf` to the empty `750 mm` SW corner west of the washer!).
  - **`rm_dressing_f1`** wastes `1,000 mm` at its windowed South end and relies on a geometrically unworkable pocket door inside a `200 mm` load-bearing wall.
  - Programmatically, delivering **zero dining room, zero *séjour*, zero Master en-suite, and only 2 bedrooms inside `167.4 m²` gross** remains below typical Algerian private-villa expectations.

### 4.2 Spatial Hierarchy — **3 / 5** *(V1.1: 3 / 5, 0)*

**OBJECTIVE MEASURABLE DATA**
- Area ladder: `rm_salon` (`24.01`) = `rm_master` (`24.01`) > `rm_kitchen` (`16.17`) = `rm_bed2` (`16.17`) > `rm_bath_f1` (`6.48`) > `rm_dressing_f1` (`4.81`) > `rm_laundry_gf` (`3.78`) > `rm_wc_gf` (`2.52`).
- Horizontal circulation (`17.81 m²`) is now **`6.20 m²` smaller** than `rm_salon` (`24.01 m²`), reversing V1.1 (`26.20 > 24.00 m²`). However, combined `zone="circulation"` (`40.25 m²`) remains the largest zone total on GF+F1.
- `rm_bath_f1` (`6.48 m²`) is **`2.57×`** larger than `rm_wc_gf` (`2.52 m²`).
- Aspect ratios: primary rooms `1.00:1`–`1.48:1`; `rm_dressing_f1` = **`2.85:1`**; `rm_foyer` = `1.62:1` (`1,300 mm` wide, `0%` glazing).

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** Fixing V1.1's bloated corridor dominance and `5.04 m²` powder-room parity restores healthy residential proportion between primary living spaces and utility/support spaces.
- **Weaknesses:** **Entry dignity collapsed.** Walking off the street into a **dark, windowless `1.3 × 2.1 m` chute** undermines the entire architectural arrival hierarchy of a `167 m²` private villa. Further, forcing F1 to mirror GF identically makes `rm_master = rm_salon = 24.01 m²` and leaves `rm_dressing_f1` as a `2.85:1` slot, with no transitional semi-public space (*séjour* / dining) bridging formal reception and service.

### 4.3 Privacy — **4 / 5** *(V1.1: 4 / 5, 0)*

**OBJECTIVE MEASURABLE DATA**
- Hard rule `rm_salon ↔ rm_master = separated`: **`6 hops / 7 nodes`**, cross-floor, zero shared openings.
- `w_f1_cross_e` between `rm_master` headboard (`Y=8200`) and `rm_bed2`: upgraded to **`200 mm` load-bearing wall** (vs V1.1 `100 mm` partition).
- Exact occluded ray-casting from `op_door_main`: **`0/25` to `op_door_wc_gf`** ✓, **`8/25` to `op_door_laundry`** ⚠️, **`5/25` to `op_door_kitchen`** ⚠️, **`13/25` to `op_arch_hall_stair_gf`** ⚠️.
- `op_door_master` (`Y=[7200..8100]`) overlaps `800 mm` directly across the `1,300 mm` hall from `op_arch_hall_stair_f1` (`Y=[7300..8300]`).
- Margins: North rear increased `2.6 m →` **`3.0 m`** (neighbor heights/openings `NOT_CHECKED`); West passage `2.2 m` has only `0.56 m²` high clerestories (`sill=1,500 mm`); East garden side **`6.5 m`**.

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** Thickening the bed headboard wall to `200 mm`, clamping West windows to high hall clerestories, pushing the villa away from the East yard (`6.5 m`), and keeping `rm_wc_gf` 100% hidden (`0/25` rays) preserve Maghrebi/Algerian family privacy expectations very well.
- **Regressions & Minor Flaws:** Removing V1.1's L-turn vestibule sightline stop (`op_door_main` now aligns almost directly through `op_arch_foyer_hall` down the `6.55 m` hall!) leaks diagonal glimpses straight toward the stair opening, laundry door, and kitchen door when the front door is open. Guests heading from `rm_salon` to `rm_wc_gf` still cross the front-door threshold. Adding a modest decorative privacy screen (*moucharabieh* / short baffle) or shifting the foyer arch slightly off-axis would restore V1.1's visual shield effortlessly.

### 4.4 Circulation — **4 / 5** *(V1.1: 2 / 5, +2)*

**OBJECTIVE MEASURABLE DATA**
- Combined `zone="circulation"` = **`40.25 m²` (`29.12%` of net)** vs V1.1 `45.40 m²` (`34.97%`).
- **Horizontal circulation** = **`17.81 m²` (`12.89%` of net; `14.03%` excl. F1 void; `16.39%` GF net; `9.39%` F1 net)** — **`-8.39 m²` (`-32.0%`)** vs V1.1!
- Dead-end corridor stubs = **`0.00 m²`** (vs V1.1 `3.45 m²`).
- `op_arch_foyer_hall` (`1,100 mm` wide) = **100% clear** (vs V1.1 `650 mm` console pinch).
- **`obj_shoe_cab_hall_gf`** (`350 × 900 mm`, `Y=[6250..7150]`) narrows `rm_hall_gf` from `1,300 mm` → **`950 mm` clear** for `900 mm` length (`150 mm` south of `op_arch_hall_stair_gf`).
- `st_main`: `2,200 × 5,100 mm`, `20R × 160 = 3,200 mm`, `T = 300 mm`, `2R + T = 620 mm`, `28.07°`, `1,000 mm` flights, `200 mm` well; exact **`1,200 mm` flat South & North landings**; both side archways (`1,000 mm`) sit strictly inside the flat North landing (`0 mm` riser clash).
- Exterior egress doors = **`2`** (`op_door_main` S, `op_door_garden` E).

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** Cutting horizontal circulation into the `12–14%` advisory sweet spot, wiping out every dead-end stub, opening the foyer archway cleanly, adding a direct East garden exit, and fixing the stair landing crash (`1,200 mm` flat landings, gentle `28.1°` slope, Blondel `620 mm`) transform circulation from one of V1.1's worst liabilities into one of Round 2's strongest achievements.
- **Minor Flaws Keeping It Below 5/5:** `obj_shoe_cab_hall_gf` creates a `950 mm` pinch right before turning onto the stairs (a `200–250 mm` recessed cabinet or removal keeps `≥ 1,050–1,300 mm`); `rm_foyer` feels narrow (`1,300 mm`); stairwell total grew to `22.44 m²` (`16.24%` of net; `1,100 mm` landings would trim `~0.88 m²`); and `st_main` still lacks explicit tread/riser/landing polygons in JSON.

### 4.5 Natural Lighting Potential *(NOT Simulation)* — **3 / 5** *(V1.1: 4 / 5, -1)*

**OBJECTIVE MEASURABLE DATA**
- Orientation split (`26.68 m²` total, `16` windows): **South `11.40 m²` (`42.73%`)**, **East `7.68 m²` (`28.79%`)**, **North `6.48 m²` (`24.29%`)**, **West `1.12 m²` (`4.20%`, 2 high clerestories)**.
- Dual-aspect rooms: `rm_salon` (`S+E`, `26.2%`), `rm_master` (`S+E`, `26.2%`), `rm_bed2` (`N+E`, `26.0%`).
- **Single-aspect / windowless regressions:**
  - `rm_kitchen` (`16.17 m²`, `is_habitable: true`, `requires_daylight: true`) = **`1` North window only (`2.16 m²`, `13.4%` floor, `9.1%` ext. wall)**! *(V1.1 had `2` windows, `3.84 m²`, `24.0%`. `op_door_garden` is NOT flagged/modeled as glazed in JSON.)*
  - `rm_foyer` = **`0` windows (`0.0%`)** *(V1.1 had `1.40 m²` South window)*.
- `rm_dressing_f1` has a `1,000 × 1,200 mm` South window (`76.8%` of wall width, `24.9%` of floor) shining straight down the closet aisle.
- `rm_salon` TV console (`w_gf_cross_e`, North) directly faces `op_win_salon_s` (`2,200 × 1,500 mm`, `3.30 m²` unshaded South window).
- Zero shading devices, brise-soleil, shutters, or horizontal South overhangs modeled anywhere. Daylight simulation = **`NOT_CHECKED`**.

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Major Bioclimatic Win:** Slashing West glazing from **`28.2%` → `4.2%`** while orienting habitable rooms to South, East, and North is **textbook passive solar logic for Algeria** — avoiding punishing late-afternoon summer overheating and West glare.
- **Real Regressions Holding Score to 3/5:** Dropping `rm_kitchen`'s second window without explicitly specifying `op_door_garden` as glazed leaves a `16.17 m²` eat-in kitchen relying on one `2.16 m²` North window (`13.4%` floor). Making `rm_foyer` completely windowless forces daytime electric lighting unless the front door gets side-lights/transom glass. Leaving **`11.40 m²` (`42.7%`) South glass unshaded** without horizontal overhangs risks summer heat gain and daytime TV glare in `rm_salon`, and putting a large clear South window inside `rm_dressing_f1` risks UV fading of garments. *(Confirm glazing + overhangs before running Radiance/EnergyPlus.)*

### 4.6 Ventilation Potential *(Cross-Ventilation — NOT CFD)* — **3 / 5** *(V1.1: 3 / 5, 0)*

**OBJECTIVE MEASURABLE DATA**
- `rm_salon` (`S+E`), `rm_master` (`S+E`), `rm_bed2` (`N+E`): 90° adjacent-wall openings.
- `rm_kitchen`: `N` window + `E` `op_door_garden` (90° path when door/screen open).
- `rm_hall_gf` & `rm_hall_f1`: **single-aspect West** (`800 × 700 mm`, `sill=1,500 mm`). *(V1.1's straight 180° N–S F1 hall breeze tunnel is gone!)*
- Wet rooms: `rm_wc_gf` (`N`, `0.42 m²`), `rm_laundry_gf` (`N`, `0.48 m²`), `rm_bath_f1` (`2 × N`, `0.90 m²` total).
- Zero roof-level operable stairwell clerestory/stack vent; zero mechanical exhaust/VMC specs; `site.climate = null` (prevailing winds unknown).

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** Adding the East kitchen door, dedicated laundry window, and dual F1 bathroom windows strengthens service-zone moisture purge; high West hall clerestories can draw air cross-plan toward East/South/North windows when room doors are ajar.
- **Weaknesses:** Losing the straight 180° N–S F1 hall breeze tunnel trades passive night-purge efficiency for compactness. Without a roof-level operable vent at the stair head, stack buoyancy stalls under the F1 ceiling, and single-aspect North wet rooms (`0.42–0.48 m²`) plus the interior kitchen hob still require ducted mechanical extraction (VMC / range hood) in MEP design. Performance remains unverified (**NOT** CFD).

### 4.7 Site Integration — **4 / 5** *(V1.1: 2 / 5, +2)*

**OBJECTIVE MEASURABLE DATA**
- Parcel `270.00 m²` (`18,000 × 15,000 mm`), South street (`10,000 mm`). `setbacks_mm = all null`, `buildable_envelope_mm = null`, `flat_assumed`, `climate = null`, 8 explicit `data_gaps` (`02_site_analysis.json`).
- Footprint pushed SW: `W=2,200 mm`, `S=3,000 mm`, `N=3,000 mm`, **`E=6,500 mm`** (CES `31.00%`, unbuilt `186.30 m²` = `69.00%`).
- Boxed zones in `02_site_analysis.json`: SE parking bay `23.20 m²` (`4.0 × 5.8 m`, `800 mm` E buffer, `1,700 mm` from East wall, `400 mm` south of terrace), East paved terrace `20.00 m²` (`4.0 × 5.0 m`, directly outside `op_door_garden`), South forecourt `39.60 m²`, West passage `19.80 m²`.
- **Unboxed garden remainder:** exact **`83.70 m²`** *(prose L93 claims `~88.8 m²`, `-5.10 m²` error)*; usable contiguous East+North yard outside slivers = `66.10 m²` (`+ 20.00 m²` terrace = **`86.10 m²`** connected outdoor living zone).
- Exterior doors: **`2`** (`op_door_main` S street, `op_door_garden` E terrace). Zero outdoor terrace/parking/fence/gate entities exist inside `04_villa_01_r2.plan.json` (or DXF/SVG).

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** **Textbook urban-lot strategy** paired with unwavering regulatory honesty (`POS/PDAU` never fabricated). Shifting the mass SW rescues the plot from V1.1's dead moat, self-shades the private East garden from harsh West afternoon sun, creates direct kitchen-to-terrace dining/service flow, and reserves a realistic `4.0 × 5.8 m` off-street car bay — all pending *Certificat d'Urbanisme* verification.
- **Minor Flaws Preventing 5/5:** Outdoor zones (`ext_terrace_east`, `ext_parking_driveway_se`, perimeter wall, curb-cut gate) live only in prose, not `.plan.json`/DXF; `~88.8` vs `83.70 m²` needs arithmetic correction; `op_win_salon_e` (`Y=4800..6800`) faces the edge of the parked car bay (`Y=0..5800`, `1.7 m` away) — adding planting or a patio link from `rm_salon` would elevate indoor–outdoor living markedly; `2.2 m` West / `3.0 m` North overlooking clearances remain `NOT_CHECKED`.

### 4.8 Geometric Consistency — **4 / 5** *(V1.1: 3 / 5, +1)*

**OBJECTIVE MEASURABLE DATA**
- Independent CLI `scripts/validate_plan.py`: **`FAIL: 0`, `WARNING: 0`, `NOT_CHECKED: 8`, `PASS: 12`**. Zero non-integer geometry fields; `0` overlaps; `21/21` exact wall `room_ids` metadata; `rm_kitchen` `is_habitable: true`; `6 hops / 7 nodes` accurate everywhere; `2900+300=3200` exact; `0.00 m²` cantilever/step-back; `100.0%` wet bay incl. partition (`97.22%` net rooms only).
- **DXF (`08_*.dxf`, `09_*.dxf`):** `AC1032`, `$INSUNITS=4`, `audit()=0 errors / 0 fixes`, `ARCHI_TXT` (`arial.ttf`), `0` non-ASCII `TEXT`/`MTEXT`, `A-ROOM-AREA` & `A-FURN` areas match JSON 100%, `A-DIM` measurements exact.
- **Confirmed Discrepancies:**
  1. **DXF Hinge-Side Parity Defect:** `5` of `9` hinged doors (`op_door_garden`, `op_door_kitchen`, `op_door_wc_gf`, `op_door_master`, `op_door_bath_f1`) render `DOOR_LEAF_UNIT` hinged at `start` instead of JSON's `"hinge_side": "end"` (and centered on wall axis rather than inner face). `op_door_dressing` (`sliding_door`) renders as a plain solid `LINE`, identical to an archway.
  2. **Unmodeled 3D / Sub-elements:** `st_main` lacks tread/riser/landing polygons (hiding the `op_win_stair_gf_s` mid-landing slab clash); `op_door_dressing` lacks pocket geometry; site terrace/parking absent from `.plan.json`.
  3. **Cross-Document Prose Mismatches:** `03_zoning_bubble.json` L31 states `400 × 250 mm` clear interior `gaine` (vs `300 × 400 mm` outer `obj_gaine_*`); L79 claims `"zero direct sightlines to laundry, kitchen"` (disproved by `8/25` and `5/25` diagonal rays); `02_site_analysis.json` L93 states `~88.8 m²` garden (vs exact `83.70 m²`); `st_main.direction` says `"down Flight 1 S"` without labeling E vs W lane. *(Note: `ly=300..1500` / `4200..5400` match building-local `Y−3000` accurately.)*
  4. **SVG Check-Sheet Collisions:** GF `Guest WC` pill overlaps `Laundry / Utility` pill (**`258.0 px²`**); `Chair` × 2 under `Kitchen` pill; `Hand Basin` under `Guest WC` pill; `STAIR (20R)` under `Stairwell` pills (GF+F1); `9` GF / `8` F1 furniture labels overflow polygon boxes; narrow-room pills exceed walls. *(Cross-level door-swing overlaps still exist geometrically — `0.4972`, `0.1942`, `0.0093 m²` — and are now properly ignored by `validate_plan.py`.)*

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** Massive hygiene leap — `PASS: 12 / WARN: 0 / FAIL: 0`, `21/21` clean wall metadata, transparent `rm_kitchen` habitability tagging, exact `ezdxf` `audit()=0` with `0` non-ASCII text, and honest `NOT_CHECKED` tracking set a strong engineering baseline.
- **Weaknesses:** The **5/9 reversed DXF door hinges** mean a builder or drafter printing `08_*.dxf`/`09_*.dxf` would hang five doors backward relative to the validated JSON — a textbook reminder that DXF export needs visual/geometric parity QA, not just `audit()=0`! SVG label packing also needs a minor cleanup pass.

### 4.9 Architectural Composition — **3 / 5** *(V1.1: 2 / 5, +1)*

**OBJECTIVE MEASURABLE DATA**
- Pure stacked box: `9,300 × 9,000 mm` (`83.70 m²/floor`), `0.00 m²` cantilevers, `0.00 m²` roof step-backs (no balcony, no loggia, no entry canopy, no shading fins).
- **Vertical opening alignment:** **`9 / 9` pairs aligned to `0 mm` centerline offset** across all four facades (`8` exact width matches + `1` symmetrical `1,000` vs `1,200` on East).
- Program yield: **2 bedrooms, 0 dining room, 0 *séjour*, 0 Master en-suite, 0 roof-terrace stair** in **`167.40 m²` gross** (`+9.62 m²` above V1.1).
- `op_win_dressing_s` (`1,000 × 1,200`) sits centered directly over `op_door_main` on the South street facade; `op_win_stair_gf_s` cuts across mid-landing slab behind the glazing.

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** Snapping **every single facade opening pair (9/9) onto exact vertical datum axes** and scrubbing away V1.1's pointless `6.30 m²` NW roof notch immediately elevate the building from accidental drafting to disciplined modern residential order.
- **Weaknesses:** Strict rectangular stacking over-corrected into **plain boxiness**: losing V1.1's `2.0 m` South entry canopy strips rain/sun shelter from the front door; omitting horizontal brise-soleil, deep reveals, or a Master balcony leaves all four facades flat and unarticulated; placing a clear walk-in-closet window on the prime South street elevation invites drawn curtains/blinds; and delivering only 2 bedrooms without dining/*séjour*/en-suite inside `167.4 m²` gross remains weak program yield per `m²`.

### 4.10 Constructability Considerations — **4 / 5** *(V1.1: 2 / 5, +2)*

**OBJECTIVE MEASURABLE DATA**
- **F1 Wall Support:** **`6 / 6` (`100.0%`)** of F1 exterior (`300 mm`) & load-bearing (`200 mm`) walls bear **`100.0%`** on GF exterior/load-bearing walls (`0` transfer beams). `3 / 4` `100 mm` partitions stack `100.0%`; only `w_f1_dressing_n` (`1.45 m`, `0.145 m²`) sits `89.7%` on GF slab over `rm_hall_gf`.
- **RC Column Grid:** Conceptual `3×3` grid (`3.85 × 5.15 m`, `5.15 × 3.55 m` bays). Tension point: **`(6200, 8300)`** (`300×300` / `350×350 mm`) protrudes `50 mm` (`75 mm`) into both halls, `25 mm` (`75 mm`? `75×75` corner = `5,625 mm²`) into 4 main rooms, leaving **`50 mm` (`25 mm`)** pier at `op_door_master`. **`(6200, 3150)`** leaves **`100 mm` (`75 mm`)** pier to `op_door_main` & `op_win_dressing_s`.
- **Wet Stacks & `gaine`:** `obj_gaine_gf`/`f1` (`300×400 mm` outer) `100.0%` aligned; `obj_wc_gf`/`f1` `100.0%` aligned; washer/utility sink `100.0%` below tub. `rm_kitchen` sink counter requires **`~4.1 m` horizontal drain run** across `w_gf_spine`, `rm_laundry_gf`, `w_gf_wc_laundry`, and `rm_wc_gf`.
- **Stair 3D Clash:** `op_win_stair_gf_s` (`Z=[1,000..2,500]`) intersects South mid-landing RC slab (`Z≈[1,400..1,600]`).
- **Sliding Door Structural Conflict:** `op_door_dressing` (`800 mm`) sits inside `200 mm` load-bearing `w_f1_spine`; pocket cuts into load-bearing masonry/RC and hits `w_f1_dressing_n` / `op_door_master` to the North.
- Consistent `2,900 / 300 / 3,200 mm` floor rhythm (fits Algerian ribbed-slab *plancher corps creux 20+5* + screed/tile); `0.00 m²` exposed GF roof flashing. **No accessible roof-terrace stair/hatch.** `RPA 2024` = **`NOT_CHECKED`**.

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** Eliminating all three V1.1 transfer-beam crises, defining a sensible `3×3` RC grid module, removing roof step-backs, aligning the primary WC + `gaine` riser vertically `100.0%`, and maintaining RPA 2024 honesty turn this into a **genuinely engineer-friendly structural concept**.
- **Defects Preventing 5/5:** Fixing **(a)** the central column/Master-door jamb squeeze (`≥ 150–200 mm` clearance needed for lintel/RC frame), **(b)** the `op_door_dressing` pocket in `w_f1_spine` (change to surface-mounted track door!), **(c)** the `op_win_stair_gf_s` mid-landing slab collision (raise/split window!), **(d)** adding a secondary `rm_laundry_gf` NE wet riser right behind the kitchen wall (eliminating the `4.1 m` run through `rm_wc_gf`!), **(e)** enlarging `obj_gaine_*` slightly (e.g., `400 × 550 mm` outer for realistic PVC stacks + access hatch), and **(f)** confirming roof-terrace access stair/hatch will bring Constructability solidly to Design Development readiness.

---

## 5. Summary: Top Improvements vs. Remaining Defects

### Top 5 Improvements Over V1.1 (`27/50 → 35/50`, `+8`)
1. **100.0% Stacked Load-Bearing Structure & `3×3` RC Grid:** Eliminated all 3 hanging F1 exterior walls, `0.00 m²` cantilevers/roof notches, `100%` WC & `gaine` XY alignment, and `200 mm` acoustic bed wall.
2. **Stair Safety & Slashed Horizontal Circulation:** Fixed landing crash (`1,200 mm` exact flat N & S landings, `2R+T=620 mm`), cleared foyer archway (`650 → 1,100 mm`), cut horizontal circulation **`-32%` (`20.18% → 12.89%`)** with `0.00 m²` dead-end stubs.
3. **SW-Corner Bioclimatic Siting & Alternate Egress:** Eliminated moat siting (`E=6.5 m` yard, `~86.1 m²` connected terrace+lawn, `23.2 m²` SE parking bay), added `op_door_garden` second exit directly to terrace.
4. **West Glazing & Facade Alignment:** Cut West glass **`28.2% → 4.2%`** (`1.12 m²`) and snapped **`9/9` vertical opening pairs to `0 mm` centerline offset**.
5. **Validation & DXF Hygiene:** `PASS: 12 / WARN: 0 / FAIL: 0`, `21/21` exact wall `room_ids`, `rm_kitchen` `is_habitable: true`, DXF `audit()=0` with `0` non-ASCII text and exact area parity.

### Top Remaining Defects & Gaps (Prioritized for Round 3)
- **[P0 — Buildability/Safety]** `op_win_stair_gf_s` (`Z=1,000..2,500`) collides with South mid-landing slab (`Z≈1,400..1,600`); `Col (6200, 8300)` squeezes `op_door_master` jamb to `25–50 mm` and protrudes `50–75 mm` into halls; `op_door_dressing` pocket conflicts with `200 mm` load-bearing `w_f1_spine` + `w_f1_dressing_n`/`op_door_master`.
- **[P0 — CAD Parity Bug]** `5/9` DXF hinged doors (`garden`, `kitchen`, `wc_gf`, `master`, `bath_f1`) flip `hinge_side: "end"` → `"start"`; `op_door_dressing` draws as plain line.
- **[P1 — Entry/Privacy/Lighting]** Cramped windowless `rm_foyer` (`1,300 × 2,100 mm`, no coat storage, `77%` door sweep); diagonal front-door sightlines into laundry (`8/25`), kitchen (`5/25`), and stair (`13/25`); `rm_kitchen` reduced to single-aspect North (`13.4%`) with unglazed `op_door_garden`; zero South overhangs on `11.40 m²` (`42.7%`) South glass; lost N–S F1 hall breeze tunnel; no roof stack vent.
- **[P1 — Ergonomics & Wet Core]** `rm_kitchen` south chairs (`350 mm` to wall); `rm_wc_gf` basin (`58.3 mm` to door arc); `rm_laundry_gf` shelf (`200 mm` to utility sink); `rm_hall_gf` console pinch (`950 mm` clear); `~4.1 m` kitchen horizontal drain run across 2 walls (add NE laundry riser!); tight `300 × 400 mm` outer `gaine`.
- **[P2 — Program, Site Model & Docs]** Still missing formal dining room, family *séjour*, Master en-suite, 3rd bedroom, covered garage, entry canopy, and roof-terrace stair inside `167.4 m²` gross; outdoor zones missing from `.plan.json`/DXF; prose errors (`88.8` vs `83.7 m²`, `400×250` clear `gaine`, `"zero direct sightlines"`); SVG WC/Laundry pill overlap (`258 px²`) + text overflows.

---

## 6. Open Pre-Approval Verification Gate (`NOT_CHECKED` Items)

Before any revision can be claimed permit-ready or code-compliant, the project team **must** obtain:
1. **Municipal POS/PDAU *Certificat d'Urbanisme*** (setbacks, *vue droite*, COS, CES, max height) + *livret foncier* / cadastral survey.
2. **Measured topographic survey & geotechnical soil report** (bearing capacity, water table, RPA 2024 seismic zone & soil site class).
3. **Licensed structural engineer review under RPA 2024** (RC column/beam/shear-wall sizing, foundations, stair & mid-landing slabs, wall lintels).
4. **MEP engineer design** (*gaines techniques*, secondary kitchen riser, drainage slopes, VMC/exhaust fans, potable water, gas, electrical).
5. **Environmental simulation & CNERIB DTR verification** (wilaya/climate zone, Radiance daylight/glare, thermal/shading overhang sizing, CFD/airflow).
6. **Client program confirmation** (occupants, budget, derived laundry/dressing, glazed garden door, parking/garage, dining/*séjour*/en-suite/3rd bedroom, roof-terrace stair).
7. **Licensed human architect final sign-off** across all drawings (SVG/DXF/future DWG conversion), elevations, sections, and permit submissions.
