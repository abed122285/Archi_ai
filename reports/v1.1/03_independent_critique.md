# Independent Architectural Evaluation & Critique — `villa-001-e2e` (ARCHI_AI V1.1)

**Evaluator Role:** Independent Senior Residential Architect & Architectural Evaluation Specialist (NOT the author of `villa-001-e2e`)  
**Subject Package:** `/home/antigravity/abed122285/Archi_ai/reports/v1.1/villa-001-e2e/` (8 inspected files: `01_brief.brief.json`, `02_site_analysis.json`, `03_zoning_bubble.json`, `04_villa_01_candidate.plan.json`, `05_validation_report.json`, `06_villa_01_gf.svg`, `07_villa_01_f1.svg`, `10_design_report.md`)  
**Scope Note:** DXF binary/text files (`08_*.dxf`, `09_*.dxf`), V1.0 outputs, `examples/`, `benchmarks/`, and codebase files (`src/`, `scripts/`, `schemas/`, `rulepacks/`) were **NOT** inspected, and zero V1.0 or `villa-001-e2e` files were modified. All quantitative figures below were recomputed independently directly from [04_villa_01_candidate.plan.json](villa-001-e2e/04_villa_01_candidate.plan.json) via a read-only Python/Shapely audit script.

> [!IMPORTANT]
> **Final Sign-Off & Discipline Disclaimer:** This critique is an independent architectural peer review of a **schematic 2D layout candidate**. It does **NOT** certify building-code compliance, structural adequacy (e.g., Algerian **RPA 2024**), geotechnical safety, MEP engineering, daylight/thermal/airflow simulation, or constructability. Passing deterministic 2D JSON geometry checks (`FAIL: 0`, `overall_status: NOT_CHECKED`) does **NOT** equate to good or build-ready architecture. **Final design approval, permit submission, and professional sign-off strictly require a human licensed architect**, supported by a licensed civil/structural engineer, geotechnical engineer, MEP engineer, and environmental simulation specialist.

> [!NOTE]
> **Regulatory Scope Note:** *Arrêté du 30 janvier 2018* (JORADP n° 13, LPA subsidized promotional housing) is **out of scope** for private individual villas and is **NOT** applied as a mandatory criterion in this critique. Where ergonomics or planning rules of thumb are cited (e.g., Blondel stair formula, fixture clearances, glazing ratios), they are explicitly labeled as **advisory heuristic judgment**, never statutory mandates.

---

## 1. Executive Verdict

**Overall Score: 27 / 50 (Mean: 2.70 / 5.00 — 54%)**  
**Recommendation: REVISE BEFORE DESIGN DEVELOPMENT (Do NOT approve as schematic freeze).**

The `villa-001-e2e` candidate deserves real credit for **process honesty and topology hygiene**: it invents zero POS/PDAU setbacks, correctly quarantines LPA 2018 as `OUT_OF_SCOPE`, preserves integer-millimeter geometry, achieves a strict public/private privacy separation between `rm_salon` and `rm_master`, provides dual-aspect glazing in every habitable room plus the kitchen, and aligns the primary NE wet bay `100.0%` vertically.

However, **deterministic geometry validity hid serious architectural, ergonomic, and structural defects** that the author either missed or understated:

1. **Unflagged Structural Transfer-Beam Crisis:** The author flagged only `w_f1_ext_w_bed2` (and misstated its GF bearing context). Independent Shapely overlap proves **THREE** F1 `300 mm` double-brick exterior walls (`w_f1_ext_n_master`, `w_f1_ext_w_bed2`, `w_f1_ext_s_east`) have only **11.1%–16.7%** support from GF exterior/load-bearing walls — including a **4,000 mm exterior wall (`w_f1_ext_s_east`) sitting on a `100 mm` brick partition and overhanging `200 mm` over `rm_foyer`** — plus an eccentric `100 mm` overhang on `w_f1_ext_e_master`.
2. **Stair Landing Crash (Unmodeled Risk):** Inside a `4,000 mm` stairwell shaft, `10` risers (`9 × 300 mm = 2,700 mm`) plus a `1,100 mm` mid-landing leave only **`200 mm`**, yet the `1,200 mm` side archways (`op_arch_hall_stair_gf`, `op_arch_hall_stair_f1`) open at `Y=[6200..7400]` — **directly into the side of risers 1–4 / 16–20** with no flat arrival/departure landing.
3. **Live Furniture Obstruction Missed by Validator:** `obj_console_foyer` (`X=[10400..11500], Y=[5350..5700]`) blocks **`550 mm` (45.8%)** of the `1,200 mm` archway `op_arch_foyer_hall` (`X=[9750..10950]`), choking clear straight-through entry circulation down to **`650 mm`**.
4. **Severely Bloated Circulation:** Pure circulation (`zone="circulation"`) consumes **`45.40 m²` (`34.97%` of total net `129.83 m²`)**, and **horizontal circulation alone** (`26.20 m²`, `20.18%` of net; `21.79%` excluding the F1 stair void) is **larger than the Guest Salon (`24.00 m²`)**.
5. **Fragmented "Moat" Siting & Program Gaps:** Centering an `86.24 m²` footprint inside a `270 m²` lot breaks `183.76 m²` of yard into four narrow strips with **no consolidated garden, no rear/service door, no terrace/veranda, no garage/parking plan, no dining room, no family *séjour*, no Master en-suite, and no roof-terrace stair** — delivering only **2 bedrooms** in `157.78 m²` gross built area.

---

## 2. Explicit 0–5 Scoring Rubric & Scorecard

| Score | Meaning |
|---:|---|
| **5** | Exceptional schematic quality; zero significant flaws; ready to advance to Design Development pending specialist engineering. |
| **4** | Strong; meets residential expectations cleanly with only minor polish or non-structural refinements required. |
| **3** | Adequate baseline schematic; serviceable concept, but contains notable weaknesses or missed opportunities needing revision. |
| **2** | Weak / flawed; material functional, circulation, siting, compositional, or constructability defects requiring redesign of major elements. |
| **1** | Poor / seriously deficient; fundamental failures undermining usability, safety, or buildability. |
| **0** | Unacceptable / invalid, contradictory, or missing entirely. |

| # | Dimension | Score (0–5) | Key Evidence Summary |
|---:|---|---:|---|
| 1 | Functional Organization | **2 / 5** | Core stated room sizes met, but foyer console chokes archway to `650 mm`; kitchen table lacks chair clearance (`400 mm` to South wall); tight F1 bath (`350 mm` vanity-to-WC gap); oversized `5.04 m²` Guest WC; no dining, *séjour*, laundry, storage, or Master en-suite. |
| 2 | Spatial Hierarchy | **3 / 5** | Good public→service→private vertical gradient and room-area ladder (`24 > 20 > 16 > 14.35 m²`), undercut by `26.20 m²` horizontal circulation surpassing the `24 m²` salon and a `5.04 m²` Guest WC rivaling the family bath. |
| 3 | Privacy | **4 / 5** | Hard rule (`rm_salon ↔ rm_master`) satisfied (`6 hops / 7 nodes`, cross-floor); buffered front entry; discreet Guest WC. Minor flaws: `rm_master` headboard on `100 mm` wall to `rm_bed2`, stair landing faces Master door, `2.6 m` rear neighbor margin (`NOT_CHECKED`). |
| 4 | Circulation | **2 / 5** | Bloated: `34.97%` total circulation (`45.40 m²`), `20.18%` horizontal (`26.20 m²`), `4.13:1` corridors with `1.73 m²` dead-end stubs/floor, `650 mm` console pinch, and stair side-archway landing defect. |
| 5 | Natural Lighting Potential *(NOT sim)* | **4 / 5** | Dual-aspect glazing in salon/kitchen/master/bed2 (`25.4%–27.5%` glazing/floor); lit halls & stairwell; high wet-room vents. Deductions: `28.2%` West glazing unshaded (glare/solar load), NOT simulated. |
| 6 | Ventilation Potential *(NOT CFD)* | **3 / 5** | Straight N–S F1 hall cross-vent; L-path GF cross-vent; 90° dual-aspect primary rooms; stairwell shaft. Deductions: no 180° cross-vent in habitable rooms, no roof stack vent, no exhaust fans modeled, `climate: null`. |
| 7 | Site Integration | **2 / 5** | Exemplary honesty on missing POS/PDAU setbacks (`null`), but symmetric moat siting splits `183.76 m²` into 4 thin strips; no private garden, no rear/garden door (1 exterior door total), no parking/driveway/gate, tight `2.6 m` North margin. |
| 8 | Geometric Consistency | **3 / 5** | Valid integer-mm JSON, `FAIL: 0`, `ch+slab=f2f`, `100%` wet-bay XY stack, `0` cantilevers. Deductions: `obj_console_foyer` clash, 4 F1 wall `room_ids` mismatches, unmodeled stair landings, `is_habitable: false` on `16 m²` kitchen, node-count typo ("6-node" vs 7 nodes), SVG ears/label overlaps. |
| 9 | Architectural Composition | **2 / 5** | Zero-cantilever massing avoids overhangs, but awkward `1.5 × 4.2 m` NW notch creates unusable roof shelf & re-entrant corner; 5 of 7 vertical window pairs misaligned (`300–800 mm`); missing villa program spaces; 2 bedrooms in `157.78 m²` gross. |
| 10 | Constructability Considerations | **2 / 5** | Consistent `2,900/300/3,200 mm` floor rhythm and RPA 2024 honesty, but **3 F1 exterior walls lack continuous GF LB support** (`11.1%–16.7%`), zero RC column grid, no MEP *gaine technique* shaft, kitchen `0.0%` wet overlap, stair landing defect, `14.70 m²` un-detailed roof step-backs, no roof access. |
| | **TOTAL** | **27 / 50** | **Mean: 2.70 / 5.00 (54%) — Revise Before Design Development** |

---

## 3. Master Independent Audit Metrics (Directly Computed from `04_villa_01_candidate.plan.json`)

> **Disclaimer:** Every number in Section 3 is **OBJECTIVE MEASURABLE DATA** computed deterministically from integer-millimeter geometry (`m² = mm² / 1_000_000`). No simulation (daylight, thermal, CFD, structural) was performed.

### 3.1 Room Schedule, Areas, Aspect Ratios & `is_habitable` Audit

| Level | Room ID | Type | Zone | Clear W × D (mm) | Area (`m²`) | Aspect Ratio | Brief Target (`m²`) | `is_habitable` | `requires_daylight` | `is_wet_area` |
|---|---|---|---|---|---:|---:|---:|:---:|:---:|:---:|
| GF | `rm_salon` | `guest_salon` | `public` | `5000 × 4800` | `24.00` | `1.04 : 1` | `24.0` | **`true`** | `true` | `false` |
| GF | `rm_kitchen` | `kitchen` | `service` | `5000 × 3200` | `16.00` | `1.56 : 1` | `16.0` | **`false`** ⚠️ | `true` | `true` |
| GF | `rm_foyer` | `entry_foyer` | `circulation` | `4000 × 1900` | `7.60` | `2.11 : 1` | `null` | `false` | `false` | `false` |
| GF | `rm_hall_gf` | `hall` | `circulation` | `1500 × 6200` | `9.30` | `4.13 : 1` | `null` | `false` | `false` | `false` |
| GF | `rm_stair_gf` | `stairwell` | `circulation` | `2400 × 4000` | `9.60` | `1.67 : 1` | `null` | `false` | `false` | `false` |
| GF | `rm_wc_gf` | `wc` | `service` | `2400 × 2100` | `5.04` | `1.14 : 1` | `null` | `false` | `false` | `true` |
| F1 | `rm_master` | `master_bedroom` | `private` | `5000 × 4000` | `20.00` | `1.25 : 1` | `20.0` | **`true`** | `true` | `false` |
| F1 | `rm_bed2` | `bedroom` | `private` | `3500 × 4100` | `14.35` | `1.17 : 1` | `14.0` | **`true`** | `true` | `false` |
| F1 | `rm_hall_f1` | `hall` | `circulation` | `1500 × 6200` | `9.30` | `4.13 : 1` | `null` | `false` | `false` | `false` |
| F1 | `rm_stair_f1` | `stairwell` | `circulation` | `2400 × 4000` | `9.60` | `1.67 : 1` | `null` | `false` | `false` | `false` |
| F1 | `rm_bath_f1` | `bathroom` | `service` | `2400 × 2100` | `5.04` | `1.14 : 1` | `null` | `false` | `false` | `true` |

- **`rm_kitchen` tag audit:** Confirmed **`is_habitable: false`** (`requires_daylight: true`, `zone: "service"`, `is_wet_area: true`).
- **Level Net Totals:** `lvl_gf` = **`71.54 m²`** (6 rooms); `lvl_f1` = **`58.29 m²`** (5 rooms); **Total Net Interior** = **`129.83 m²`** (`120.23 m²` if excluding the `9.60 m²` F1 stair void).
- **Level Gross Totals (Shapely union of rooms + walls):** `lvl_gf` = **`86.24 m²`** (`net/gross = 82.95%`, wall area `14.70 m²` = `17.05%`); `lvl_f1` = **`71.54 m²`** (`net/gross = 81.48%`, wall area `13.25 m²` = `18.52%`); **Total Gross (GF+F1)** = **`157.78 m²`**.
- **Site Indicators:** Parcel = `270.00 m²` (`18,000 × 15,000 mm`); **CES (GF gross / parcel)** = **`31.94%`**; **COS (GF+F1 gross / parcel)** = **`0.584`**; **Unbuilt yard** = **`183.76 m²` (`68.06%`)**.
- **Zone Shares (of `129.83 m²` total net):** `circulation` = **`45.40 m²` (`34.97%`)**, `private` = `34.35 m²` (`26.46%`), `service` = `26.08 m²` (`20.09%`), `public` = `24.00 m²` (`18.49%`).
- **Habitable Totals:** `is_habitable: true` only (`rm_salon + rm_master + rm_bed2`) = **`58.35 m²`** (`44.94%` of net). If `rm_kitchen` (`16.00 m²`) is included = **`74.35 m²`** (`57.27%` of net).

### 3.2 Horizontal Circulation vs. Stairwell Breakdown

| Component | GF (`m²`) | F1 (`m²`) | Total (`m²`) | % of Total Net (`129.83 m²`) | % of Net excl. F1 Stair Void (`120.23 m²`) | % of `is_habitable` (`58.35 m²`) | % of `is_habitable + kitchen` (`74.35 m²`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Halls only** (`rm_hall_gf`, `rm_hall_f1`) | `9.30` | `9.30` | `18.60` | `14.33%` | `15.47%` | `31.88%` | `25.02%` |
| **Entry Foyer** (`rm_foyer`) | `7.60` | — | `7.60` | `5.85%` | `6.32%` | `13.02%` | `10.22%` |
| **Horizontal Circulation Subtotal** | **`16.90`** | **`9.30`** | **`26.20`** | **`20.18%`** | **`21.79%`** | **`44.90%`** | **`35.24%`** |
| **Stairwell** (`rm_stair_gf`, `rm_stair_f1`) | `9.60` | `9.60` | `19.20` | `14.79%` | `7.98%` (GF only) | `32.90%` | `25.82%` |
| **Combined `zone="circulation"`** | **`26.50`** | **`18.90`** | **`45.40`** | **`34.97%`** | **`29.78%`** | **`77.81%`** | **`61.06%`** |

### 3.3 Exterior Window Inventory & Ratios *(NOT Daylight Simulation)*

| Room | `is_habitable` / `req_dayl` | Ext. Win Count (Faces) | Exposed Ext. Wall Length (mm) | Sum Window Width (mm) | Win Width / Ext. Wall Length | Opening Area (`m²`) | Opening Area / Gross Room Ext. Wall Area (`h=2900 mm`) | Opening Area / Floor Area |
|---|:---:|:---:|---:|---:|---:|---:|---:|---:|
| `rm_salon` | `T` / `T` | `2` (`S`, `W`) | `9,800` (`S:5000, W:4800`) | `4,400` (`2400+2000`) | **`44.9%`** | `6.60` | `23.2%` | `27.5%` |
| `rm_kitchen` | `F` / `T` | `2` (`N`, `W`) | `8,200` (`N:5000, W:3200`) | `3,200` (`1400+1800`) | **`39.0%`** | `3.84` | `16.1%` | `24.0%` |
| `rm_master` | `T` / `T` | `2` (`S`, `W`) | `12,500` (`S:5000, W:4000, N:1500, E:2000`) | `3,400` (`1800+1600`) | **`27.2%`** | `5.10` | `14.1%` | `25.5%` |
| `rm_bed2` | `T` / `T` | `2` (`N`, `W`) | `7,600` (`W:4100, N:3500`) | `2,600` (`1000+1600`) | **`34.2%`** | `3.64` | `16.5%` | `25.4%` |
| `rm_foyer` | `F` / `F` | `1` (`S`) | `5,900` (`S:4000, E:1900`) | `1,000` | `16.9%` | `1.40` | `8.2%` | `18.4%` |
| `rm_hall_gf` | `F` / `F` | `1` (`N`) | `1,500` (`N:1500`) | `900` | `60.0%` | `1.26` | `29.0%` | `13.5%` |
| `rm_hall_f1` | `F` / `F` | `2` (`N`, `S`) | `3,000` (`N:1500, S:1500`) | `1,800` (`900+900`) | `60.0%` | `2.52` | `29.0%` | `27.1%` |
| `rm_stair_gf` | `F` / `F` | `1` (`E`) | `4,000` (`E:4000`) | `1,400` | `35.0%` | `2.24` | `19.3%` | `23.3%` |
| `rm_stair_f1` | `F` / `F` | `1` (`E`) | `6,400` (`E:4000, S:2400`) | `1,400` | `21.9%` | `2.24` | `12.1%` | `23.3%` |
| `rm_wc_gf` | `F` / `F` | `1` (`N`) | `4,500` (`N:2400, E:2100`) | `800` | `17.8%` | `0.56` | `4.3%` | `11.1%` |
| `rm_bath_f1` | `F` / `F` | `1` (`N`) | `4,500` (`N:2400, E:2100`) | `1,000` | `22.2%` | `0.70` | `5.4%` | `13.9%` |

- **Total Exterior Opening Area:** `30.10 m²` (GF `15.90 m²`, F1 `14.20 m²`). By orientation: **South `8.96 m²` (`29.8%`)**, **West `8.48 m²` (`28.2%`)**, **North `8.18 m²` (`27.2%`)**, **East `4.48 m²` (`14.9%`)**.
- **Explicit Disclaimer:** Window dimensions and ratios above reflect **2D/wall-opening geometry only** — frame deductions, glass VT/SHGC, exterior obstructions, neighbor shading, mullions, overhangs, and glare are excluded. This is **NOT** a daylight factor, UDI, ASE, or thermal simulation.

### 3.4 Shortest BFS Graph Hop Distances (Edges = Doors, Archways, Stair)

| From | To | Hops (Edges) | Nodes in Path | Shortest Path |
|---|---|---:|---:|---|
| `exterior` | `rm_foyer` | **1** | 2 | `exterior → rm_foyer` |
| `exterior` | `rm_salon` | **2** | 3 | `exterior → rm_foyer → rm_salon` |
| `exterior` | `rm_hall_gf` | **2** | 3 | `exterior → rm_foyer → rm_hall_gf` |
| `exterior` | `rm_kitchen` | **3** | 4 | `exterior → rm_foyer → rm_hall_gf → rm_kitchen` |
| `exterior` | `rm_stair_gf` | **3** | 4 | `exterior → rm_foyer → rm_hall_gf → rm_stair_gf` |
| `exterior` | `rm_wc_gf` | **3** | 4 | `exterior → rm_foyer → rm_hall_gf → rm_wc_gf` |
| `exterior` | `rm_stair_f1` | **4** | 5 | `exterior → rm_foyer → rm_hall_gf → rm_stair_gf → rm_stair_f1` |
| `exterior` | `rm_hall_f1` | **5** | 6 | `exterior → rm_foyer → rm_hall_gf → rm_stair_gf → rm_stair_f1 → rm_hall_f1` |
| `exterior` | `rm_master` | **6** | 7 | `exterior → rm_foyer → rm_hall_gf → rm_stair_gf → rm_stair_f1 → rm_hall_f1 → rm_master` |
| `exterior` | `rm_bed2` | **6** | 7 | `exterior → rm_foyer → rm_hall_gf → rm_stair_gf → rm_stair_f1 → rm_hall_f1 → rm_bed2` |
| `exterior` | `rm_bath_f1` | **6** | 7 | `exterior → rm_foyer → rm_hall_gf → rm_stair_gf → rm_stair_f1 → rm_hall_f1 → rm_bath_f1` |
| **`rm_salon`** | **`rm_master`** | **`6`** | **`7`** | `rm_salon → rm_foyer → rm_hall_gf → rm_stair_gf → rm_stair_f1 → rm_hall_f1 → rm_master` |
| `rm_salon` | `rm_bed2` | `6` | `7` | `rm_salon → rm_foyer → rm_hall_gf → rm_stair_gf → rm_stair_f1 → rm_hall_f1 → rm_bed2` |
| `rm_salon` | `rm_kitchen` | `3` | `4` | `rm_salon → rm_foyer → rm_hall_gf → rm_kitchen` |
| `rm_salon` | `rm_wc_gf` | `3` | `4` | `rm_salon → rm_foyer → rm_hall_gf → rm_wc_gf` |
| `rm_master` | `rm_bath_f1` | `2` | `3` | `rm_master → rm_hall_f1 → rm_bath_f1` |
| `rm_bed2` | `rm_bath_f1` | `2` | `3` | `rm_bed2 → rm_hall_f1 → rm_bath_f1` |

*(Reporting discrepancy noted: both `03_zoning_bubble.json` L91 and `10_design_report.md` L37 call the `rm_salon → rm_master` sequence a "6-node graph distance" — it is **6 edges/hops spanning 7 nodes**.)*

### 3.5 Wet-Room Vertical XY Overlap (GF vs. F1)

| GF Wet Room | Area (`m²`) | F1 Wet Room | Area (`m²`) | XY Overlap (`m²`) | % of GF Room | % of F1 Room | Edge-to-Edge Gap (mm) |
|---|---:|---|---:|---:|---:|---:|---|
| `rm_wc_gf` | `5.04` | `rm_bath_f1` | `5.04` | **`5.04`** | **`100.0%`** | **`100.0%`** | `dx = 0, dy = 0` |
| `rm_kitchen` | `16.00` | `rm_bath_f1` | `5.04` | **`0.00`** | **`0.0%`** | **`0.0%`** | `dx = 1,800 mm, dy = 0` |

### 3.6 F1-to-GF Wall Load-Bearing Continuity Audit (Exact Shapely Area Overlap)

| F1 Wall ID | Type | Thickness (mm) | Length (mm) | % Over GF Ext/LB Walls | % Over GF 100 mm Partition | % Over Open GF Space | GF Room(s) Directly Below Unsupported Portion |
|---|---|---:|---:|---:|---:|---:|---|
| `w_f1_ext_s_master` | `exterior` | `300` | `5,600` | **`100.0%`** | `0.0%` | `0.0%` | None |
| `w_f1_ext_w_master` | `exterior` | `300` | `4,600` | **`100.0%`** | `0.0%` | `0.0%` | None |
| `w_f1_ext_n` | `exterior` | `300` | `8,300` | **`100.0%`** | `0.0%` | `0.0%` | None |
| `w_f1_ext_e` | `exterior` | `300` | `6,800` | **`100.0%`** | `0.0%` | `0.0%` | None |
| `w_f1_spine` | `load_bearing` | `200` | `6,200` | **`100.0%`** | `0.0%` | `0.0%` | None |
| **`w_f1_ext_n_master`** ⚠️ | `exterior` | `300` | `1,800` | **`16.7%`** | `0.0%` | **`83.3%`** | **`rm_salon` (`0.450 m²`, `X=4400..5900, Y=7900..8200`)** |
| **`w_f1_ext_w_bed2`** ⚠️ | `exterior` | `300` | `4,500` | **`11.1%`** | `0.0%` | **`88.9%`** | **`rm_kitchen` (`0.960 m²`) + `rm_salon` (`0.240 m²`)** |
| **`w_f1_ext_s_east`** ⚠️ | `exterior` | `300` | `4,500` | **`11.1%`** | **`29.6%`** | **`59.3%`** | **`rm_foyer` (`0.800 m²`, `200 mm` overhang `X=9600..13600`) + on `100 mm` partition `w_gf_foyer_n`** |
| **`w_f1_ext_e_master`** ⚠️ | `exterior` | `300` | `2,300` | **`71.0%`** | `1.4%` | **`27.6%`** | **`rm_foyer` (`0.190 m²`, `100 mm` eccentric past `200 mm` `w_gf_spine`)** |
| `w_f1_master_bed2` | `partition` | `100` | `3,500` | `0.0%` | `0.0%` | `100.0%` | `rm_salon` (`0.350 m²`, `X=5900..9400, Y=7900..8000`) |
| `w_f1_hall_e` | `partition` | `100` | `6,200` | `0.0%` | `100.0%` | `0.0%` | Stacked over `w_gf_hall_e` (`100 mm` partition) |
| `w_f1_stair_bath` | `partition` | `100` | `2,400` | `0.0%` | `100.0%` | `0.0%` | Stacked over `w_gf_stair_wc` (`100 mm` partition) |

### 3.7 Doors, Hallway Widths, Ceiling Rhythm & Stair Blondel Metrics *(Advisory Ergonomics)*

- **Openings:** `op_door_main` (`1,000 × 2,200 mm`, only `is_egress: true` door), habitable doors `op_door_salon` / `op_door_kitchen` / `op_door_master` / `op_door_bed2` (`900 × 2,150 mm`), wet doors `op_door_wc_gf` / `op_door_bath_f1` (`800 × 2,100 mm`), archways `op_arch_foyer_hall` / `op_arch_hall_stair_gf` / `op_arch_hall_stair_f1` (`1,200 × 2,200 mm`).
- **Hallway Clear Width:** `rm_hall_gf` and `rm_hall_f1` = **`1,500 mm`** clear (length `6,200 mm`, AR `4.13:1`). *Note: `op_arch_foyer_hall` (`1,200 mm`) is pinched to **`650 mm`** clear straight-through width by `obj_console_foyer`.*
- **Stair Geometry (`st_main`):** `2,400 × 4,000 mm` shaft; `20` risers × `160 mm` = **`3,200 mm`** (exact match to `floor_to_floor_mm = 3,200 mm`); tread `T = 300 mm`; flight width `1,100 mm` × 2 + `200 mm` well = `2,400 mm`; slope = `28.07°`. **Blondel formula (advisory ergonomics only):** `2R + T = 2(160) + 300 =` **`620 mm`** (comfortably inside the common advisory `600–640 mm` range). **Plan-length arithmetic flaw:** `10R` per flight → `9 × 300 = 2,700 mm` run + `1,100 mm` North turn landing = `3,800 mm`, leaving **`200 mm`** at the South end (`Y=[5900..6100]`), while the side archways (`Y=[6200..7400]`) overlap **`1,200 mm` of rising/falling steps**!
- **Vertical Heights:** Both `lvl_gf` (`elev 0`) and `lvl_f1` (`elev 3,200 mm`) have `clear_height_mm = 2,900 mm` + `slab_thickness_mm = 300 mm` = `floor_to_floor_mm = 3,200 mm`. All opening heads (`2,100–2,500 mm`) clear the ceiling by `400–800 mm`.
- **Wall `room_ids` Metadata Audit:** `4` of `12` F1 walls omit a touching room corner/segment (`w_f1_ext_n_master`, `w_f1_ext_w_bed2`, `w_f1_ext_s_east`, `w_f1_ext_e_master`).
- **Cross-Level Door-Swing Overlap Audit:** `op_door_wc_gf` (`lvl_gf`) × `op_door_bath_f1` (`lvl_f1`) = `0.5025 m²` (`WARN-0002`, false positive); `op_door_kitchen` (`lvl_gf`) × `op_door_bed2` (`lvl_f1`) = `0.0099 m²` (unflagged by validator, also cross-level false positive). Zero same-level door-swing-vs-furniture or door-swing-vs-door collisions.

---

## 4. Detailed Evaluation Across All 10 Required Dimensions

### 4.1 Functional Organization — **2 / 5**

**OBJECTIVE MEASURABLE DATA**
- All explicitly requested room counts and minimum areas/widths in `01_brief.brief.json` are met: `rm_salon` (`24.00 m²`, min `4,800 mm` ≥ `4,000`), `rm_kitchen` (`16.00 m²`, min `3,200 mm` ≥ `3,000`), `rm_master` (`20.00 m²`, min `4,000 mm` ≥ `3,600`), `rm_bed2` (`14.35 m²`, min `3,500 mm` ≥ `3,000`).
- `obj_console_foyer` (`X=[10400..11500], Y=[5350..5700], h=800 mm`) sits `100 mm` south of `w_gf_foyer_n` and overlaps `op_arch_foyer_hall` (`X=[9750..10950]`) by **`550 mm`**, leaving **`650 mm`** clear passage.
- `rm_kitchen`: `obj_kitchen_table` (`1,400 × 900 mm`) sits **`400 mm`** from South wall (`Y=8900`), with zero chairs modeled (counter clearances: `1,200 mm` N, `1,050 mm` W, `1,800 mm` E). No sink, stove, fridge, hood, or pantry is modeled.
- `rm_bath_f1` (`2,400 × 2,100 mm = 5.04 m²`): `obj_toilet_f1` front (`Y=10750`) to `obj_bathtub_f1` (`Y=11300`) = **`550 mm`** clear; `obj_toilet_f1` side (`X=12700`) to `obj_vanity_f1` (`X=13050`) = **`350 mm`** gap across a `450 mm` overlapping Y-band; vanity to bathtub = **`100 mm`**.
- `rm_wc_gf` = **`5.04 m²`** containing only a WC and vanity basin. `rm_bed2` bed (`2,000 × 1,400 mm`) sits **`50 mm`** from the West exterior wall (`X=5900`).
- Unmodeled program types absent from plan: dining room, family living room (*séjour*), Master en-suite/dressing, laundry/utility (*buanderie*), pantry/storage (*cellier*), coat closet, terrace/veranda, garage.

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** Room dimensions for the four client-specified spaces are generous and cleanly furnished at first glance; `rm_salon` fits a `3+2` sofa grouping and TV console nicely, and `rm_master` easily accommodates a double bed, two nightstands, and a `1.9 m` wardrobe.
- **Serious Flaws:**
  - The **`650 mm` foyer-archway choke** is a classic CAD oversight — nobody moving groceries, strollers, or furniture can walk straight from foyer to hall without hitting the console corner.
  - Putting a **"Breakfast Table"** `400 mm` off the South kitchen wall makes two of its four seats **physically unusable** (advisory chair push-back needs `700–850 mm`).
  - `rm_bath_f1` looks spacious on paper (`5.04 m²`) yet fails ergonomically because all three fixtures crowd the NE/SE corner leaving wasted dead space on the West entry side (`1,050 mm` empty gap beside the toilet). Putting the toilet facing the tub at `550 mm` and pinching the vanity `350 mm` next to the toilet feels cramped and awkward; a simple linear 3-fixture wall arrangement would perform far better.
  - A **`5.04 m²` Guest WC** is wasteful dead area that begs to be split into a `~2.0 m²` WC + `~2.8 m²` cloakroom/laundry/storage closet.
  - For a private Algerian family villa, **having no dining space** forces guests to eat off a coffee table or walk into the kitchen, and **having no Master en-suite or family *séjour*** lowers the house to starter-apartment functionality despite a `157.78 m²` gross envelope.

---

### 4.2 Spatial Hierarchy — **3 / 5**

**OBJECTIVE MEASURABLE DATA**
- Area ladder of programmed rooms: `rm_salon` (`24.00 m²`) > `rm_master` (`20.00 m²`) > `rm_kitchen` (`16.00 m²`) > `rm_bed2` (`14.35 m²`) > `rm_bath_f1` (`5.04 m²`) = `rm_wc_gf` (`5.04 m²`).
- Unprogrammed circulation vs. primary rooms: `rm_foyer + rm_hall_gf + rm_hall_f1` = **`26.20 m²`**, exceeding `rm_salon` (`24.00 m²`) by `+2.20 m²` and `rm_master` (`20.00 m²`) by `+6.20 m²`.
- GF/F1 vertical split: GF holds public (`24.00 m²`) + kitchen/WC (`21.04 m²`); F1 holds private (`34.35 m²`) + family bath (`5.04 m²`).
- Aspect ratios: primary rooms `1.04:1` to `1.56:1`; `rm_foyer` `2.11:1`; both halls `4.13:1`.

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** The core residential hierarchy (formal reception anchored to the street corner on GF, sleeping rooms elevated upstairs, kitchen tucked to the rear) reads clearly and logically. Room proportions in the four main spaces avoid awkward bowling-alley geometry.
- **Weaknesses:** Spatial hierarchy breaks down in the **secondary spaces**: circulation silently becomes the single largest "room" in the house (`26.20 m²` horizontal; `45.40 m²` with stair!), and the Guest WC (`5.04 m²`) equals the entire Family Bathroom (`5.04 m²`), erasing functional distinction between a powder room and a full bath. Meanwhile, the entry threshold (`rm_foyer`) offers no double-height volume, alcove, or visual climax — you walk in and stare straight at a blank stairwell wall `1,900 mm` ahead.

---

### 4.3 Privacy — **4 / 5**

**OBJECTIVE MEASURABLE DATA**
- Hard rule `rm_salon ↔ rm_master = separated`: **`6 hops` (`7 nodes`)** across two levels with zero direct openings.
- Main street door (`op_door_main`, `X=[12200..13200]`) faces directly north at solid wall `w_gf_foyer_n` (`X=[10950..13600]`), `1,900 mm` away. Zero direct sightline into `rm_kitchen`, `rm_wc_gf`, or `st_main`.
- `rm_salon` door (`X=9500, Y=[4400..5300]`) opens off `rm_foyer`, orthogonal to and visually shielded from `rm_kitchen` (`X=9500, Y=[9150..10050]`).
- `rm_wc_gf` door (`X=11150, Y=[10150..10950]`) sits `~6.2 m` north of the front entry, around a 90° turn, and `100 mm` staggered in Y across a `1,500 mm` hall from `op_door_kitchen`.
- `op_arch_hall_stair_f1` (`Y=[6200..7400]`) sits directly opposite `op_door_master` (`Y=[6650..7550]`).
- `w_f1_master_bed2` is a **`100 mm` brick partition** carrying `obj_bed_master`'s headboard (`Y=7850`).
- Rear North margin to parcel line is **`2,600 mm`** with clear windows on `rm_kitchen` (`1,800 × 1,200 mm`) and `rm_bed2` (`1,600 × 1,400 mm`); East/West margins are `4,100 mm`. Neighbor heights/openings are `NOT_CHECKED`.

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** This is the **single strongest architectural aspect** of `villa-001-e2e`. Respecting Maghrebi/Algerian residential privacy expectations, a visitor arriving at the front door cannot glimpse the kitchen, the WC, or the family stairs leading to bedrooms. Reception (`rm_salon`) and private sleeping quarters (`rm_master`, `rm_bed2`) are thoroughly decoupled both acoustically (by level) and topologically (`6 hops`).
- **Minor Flaws:**
  - A guest exiting `rm_salon` to use `rm_wc_gf` must walk **across the front entry threshold** and then pass immediately in front of the **kitchen door threshold**, weakening true guest-vs-family zoning.
  - On F1, arriving at the top of the stairs looks **directly into the Master Bedroom doorway**; offsetting the door north or rotating the stair landing would increase acoustic and visual discretion.
  - Backing the **Master bed headboard onto a `100 mm` brick partition** shared with `rm_bed2` guarantees poor acoustic isolation between bedrooms — a `200 mm` wall or wardrobe buffer wall should separate beds.
  - Clear bedroom and kitchen windows only **`2.6 m` from an unknown North neighbor** create an unresolved overlooking (*vue droite*) exposure.

---

### 4.4 Circulation — **2 / 5**

**OBJECTIVE MEASURABLE DATA**
- Combined `zone="circulation"` = **`45.40 m²` (`34.97%` of `129.83 m²` net; `77.81%` of `is_habitable` `58.35 m²`; `61.06%` if kitchen is included)**.
- **Horizontal circulation alone** (`rm_foyer` `7.60` + `rm_hall_gf` `9.30` + `rm_hall_f1` `9.30`) = **`26.20 m²` (`20.18%` of total net; `21.79%` excl. F1 stair void; `23.62%` of GF net)**.
- **Stairwell alone** = `9.60 m²` GF + `9.60 m²` F1 = **`19.20 m²` (`14.79%` of total net)**.
- **Dead-end stubs:** North of `op_door_wc_gf` / `op_door_bath_f1` (`Y=[10950..12100]`) = **`1,150 × 1,500 mm` = `1.73 m²` per floor (`3.45 m²` total)** serving zero doors (only end-wall windows).
- **Console pinch:** `op_arch_foyer_hall` reduced from `1,200 mm` to **`650 mm`** clear straight-through passage.
- **Hallway width & doors:** `1,500 mm` hall width; `1,000 mm` main door (leaf clears foyer N wall by `900 mm`); `900 mm` habitable doors; `800 mm` wet doors; `op_door_master` and `op_door_bed2` separated by `750 mm` along `w_f1_spine`.
- **Stairwell (`st_main`):** `20R × 160 mm = 3,200 mm`, `T = 300 mm`, `2R + T = 620 mm` (advisory comfort band), `1,100 mm` flights, `200 mm` open well. Remaining length after `9 × 300 = 2,700 mm` run + `1,100 mm` mid-landing inside `4,000 mm` shaft = **`200 mm`** (with side archways at `Y=[6200..7400]` intersecting the tread run by **`1,200 mm`**).

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Blunt Assessment — Circulation Is Severely Bloated:** Over **one-third (`34.97%`)** of the interior net floor area is consumed by moving between just **five programmed rooms** (salon, kitchen, WC, 2 bedrooms, bath)! Even stripping out both stairwells, **`20.18%` horizontal circulation** (`26.20 m²` — and **`23.62%`** on GF!) is grossly inefficient for a compact `86 m²`-footprint R+1 villa. (Advisory benchmark: well-tuned compact residential plans typically target ~`10%–14%` horizontal circulation of net area, not `20%–24%`.) Putting an extra **`~10–12 m²`** into wasted corridor stubs and an oversized `1,500 mm` 6.2-meter bowling alley starves the program of a dining room, Master en-suite, or laundry closet.
- **Stair Landing Defect:** Regardless of how pleasant Blondel `620 mm` sounds on paper, **entering/exiting a staircase sideways across active risers 1–4 / 16–20 is dangerous and unbuildable**. A U-stair entered from the side *must* provide a flat arrival/departure landing equal to the flight width (`1,100 mm`), requiring either a `4,900 mm` shaft length, an end-entry hall connection at the South end, or a completely reworked L-stair / quarter-turn stair tucked against a tighter core.
- **Positive Notes:** Door widths (`1,000 / 900 / 800 mm`) and `1,500 mm` clear hall width are comfortably accessible in straight runs, and `st_main`'s rise/tread geometry (`160 / 300 mm`) is gently sloped (`28.1°`) — ideal for children and elders *once the landing is fixed*. Also note `op_door_main` is the **only** exterior door (zero alternate egress).

---

### 4.5 Natural Lighting Potential *(NOT Simulation)* — **4 / 5**

**OBJECTIVE MEASURABLE DATA**
- Every `requires_daylight: true` room (`rm_salon`, `rm_kitchen`, `rm_master`, `rm_bed2`) has **2 windows on 2 distinct exterior walls** (`25.4%–27.5%` opening-area-to-floor-area; `27.2%–44.9%` window-width-to-exposed-ext-wall-length).
- Non-habitable spaces also have direct windows: `rm_foyer` (`S`), `rm_hall_gf` (`N`), `rm_hall_f1` (`N`+`S`), `rm_stair_gf` (`E`), `rm_stair_f1` (`E`), `rm_wc_gf` (`N`, sill `1,600 mm`), `rm_bath_f1` (`N`, sill `1,600 mm`).
- **West-facing openings total `8.48 m²` (`28.2%` of total `30.10 m²` glazing)** — `rm_salon` (`2.0 × 1.5 m`), `rm_kitchen` (`1.4 × 1.2 m`), `rm_master` (`1.6 × 1.5 m`), `rm_bed2` (`1.0 × 1.4 m`). Zero shading devices, brise-soleil, shutters, or deep overhangs are modeled.
- In `rm_salon`, `obj_sofa_salon_main` (`h = 850 mm`) sits beneath `op_win_salon_w` (`sill = 900 mm`, `50 mm` clearance), directly opposite `obj_console_salon` (TV Console on East wall).
- Daylight simulation: **`NOT_CHECKED`** (`NC-0006`, `NC-0019`).

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** Generous, well-distributed 2D window coverage guarantees zero dark, windowless internal rooms or cave-like corridors — even the stairwell enjoys East morning light on both levels. Dual-aspect placement improves perceived spatial depth.
- **Weaknesses:**
  - In **Algeria's climate** (exact wilaya unknown, `climate: null`), placing **`28.2%` of total glass on the West facade with zero modeled exterior shading** risks severe late-afternoon overheating and solar glare — notably turning `rm_salon`'s East-wall TV into a mirror facing a `3.0 m²` unshaded West window!
  - `rm_hall_gf` and `rm_hall_f1` devote `60.0%` of their narrow North/South end walls to windows (`900 mm` wide), spending valuable linear area on corridor lighting while `rm_kitchen` loses North wall cabinet space to an `1,800 mm` window.
  - Because no daylight simulation (Radiance / Daylight Factor / UDI) exists and neighboring obstructions are unknown, **actual daylight adequacy remains strictly `NOT_CHECKED`**.

---

### 4.6 Ventilation Potential *(Cross-Ventilation Paths — NOT CFD)* — **3 / 5**

**OBJECTIVE MEASURABLE DATA**
- **Straight-through 180° opposite-wall path:** `rm_hall_f1` pairs `op_win_hall_f1_s` (`900 × 1,400 mm`, South) directly opposite `op_win_hall_f1_n` (`900 × 1,400 mm`, North) across `X=[9900..10800]`.
- **Offset L-jog path (GF):** `op_win_foyer_s` (`S`) / `op_door_main` (`S`) → `op_arch_foyer_hall` (pinched to `650 mm` by console) → `rm_hall_gf` → `op_win_hall_gf_n` (`N`).
- **Adjacent-wall (90° corner) paths:** `rm_salon` (`S`+`W`), `rm_kitchen` (`N`+`W`), `rm_master` (`S`+`W`), `rm_bed2` (`N`+`W`).
- **Single-aspect rooms:** `rm_wc_gf` (`N`, `800 × 700 mm`, sill `1,600 mm`), `rm_bath_f1` (`N`, `1,000 × 700 mm`, sill `1,600 mm`), `rm_stair_gf`/`f1` (`E`, linked vertically via shaft).
- No roof-level operable clerestory/vent, no mechanical exhaust fan/VMC specs, and `site.climate = null` (prevailing wind direction unknown).

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** The F1 hall breeze tunnel (`S ↔ N`) coupled with the dual-height East stairwell shaft gives strong **qualitative** passive night-purge and stack-effect potential (opening South/North hall windows draws air through bedrooms when bedroom doors are ajar).
- **Weaknesses:**
  - Every habitable room relies on **90° adjacent-wall openings** rather than true 180° cross-ventilation; without prevailing wind data (`climate: null`), airflow performance is speculative (**NOT** CFD simulation).
  - Without a **high operable vent at the top of the stairwell roof**, buoyant warm air collects against the F1 ceiling/stair soffit instead of escaping upward.
  - `rm_kitchen`'s door opens into the central circulation spine connecting directly to the open stairwell — cooking odors and humidity risk migrating straight upstairs to bedrooms unless mechanical range extraction is properly ducted outside.
  - Single-aspect wet rooms with small high windows (`0.56–0.70 m²`) require mechanical exhaust fans (VMC / extractor) in detailed MEP design to prevent condensation/mold.

---

### 4.7 Site Integration — **2 / 5**

**OBJECTIVE MEASURABLE DATA**
- Parcel: `18,000 × 15,000 mm` (`270.00 m²`), single South street frontage (`10,000 mm` wide).
- Setbacks & envelope: `setbacks_mm` = all `null`, `buildable_envelope_mm = null`, `topography.survey_status = "flat_assumed"`, `elevation_points_mm = []`, `climate = null`, 8 explicit `data_gaps` logged (`02_site_analysis.json`).
- GF outer shell (`9,800 × 8,800 mm` = `86.24 m²`, CES `31.94%`) sits at margins: **West `4,100 mm`**, **East `4,100 mm`**, **South `3,600 mm` (street)**, **North `2,600 mm` (rear)**.
- **Unbuilt yard = `183.76 m²` (`68.06%`)**, split into four strips: South `64.80 m²` (`18 × 3.6 m`), North `46.80 m²` (`18 × 2.6 m`), West `36.08 m²` (`4.1 × 8.8 m`), East `36.08 m²` (`4.1 × 8.8 m`).
- Exterior doors: **`1` total** (`op_door_main` facing South street). Zero patio doors, zero service/kitchen garden door, zero garage, zero driveway/curb cut, zero perimeter fence/gate, zero outdoor terrace polygon.

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** **Textbook regulatory honesty.** Never fabricating POS/PDAU setbacks, slope contours, or seismic zones is exactly the disciplined behavior required by the project constitution. Leaving `buildable_envelope_mm: null` prevents false confidence.
- **Serious Siting Flaws:**
  - **Dead-Moat Syndrome:** Centering a rectangular box symmetrically inside a `270 m²` parcel squanders `68%` of the land as **four skinny perimeter corridors** instead of pushing the mass toward one side/corner (subject to verified POS/PDAU setbacks!) to carve out one generous, shaded, **private family garden/courtyard** (e.g., `~60–90 m²` L-shaped yard) where children can play or family can dine outdoors away from the street!
  - **Zero Indoor–Outdoor Connection:** Having **only one door in the entire house** (facing the public street) makes the `184 m²` garden functionally dead. Carrying garbage, groceries from a parked car, or laundry out through the formal front entrance past the guest foyer is miserable daily ergonomics.
  - **Parking & Street Interface Ignored:** Although garage requirement was unconfirmed, a single-frontage `18 m`-wide Algerian villa almost always needs at least **1–2 off-street vehicle bays** + curb-cut gate. The `4,100 mm` side strip is *barely* wide enough conceptually for a single parked car (`2.8–3.2 m` clear gate/column width needed, tighter with exterior stairs or planting), yet no provisional parking zone or pedestrian-vs-vehicle separation was even sketched.
  - **Rear Setback Risk:** Only `2,600 mm` separates clear Kitchen and Bedroom 2 windows from the unknown North neighbor (`NOT_CHECKED` against POS/PDAU prospect rules — typical communal *vue droite* rules may demand larger setbacks or force clerestory/opaque glazing!).

---

### 4.8 Geometric Consistency — **3 / 5**

**OBJECTIVE MEASURABLE DATA**
- `05_validation_report.json`: `FAIL: 0`, `WARNING: 1` (`WARN-0002`), `NOT_CHECKED: 8`, `PASS: 11`.
- Pure integer-mm coordinates, valid closed rectangular polygons (`rect=True` on all 11 rooms), zero room overlaps, `ch (2,900) + slab (300) = f2f (3,200 mm)` consistent on both levels, `0.00 m²` F1 cantilever outside GF outer shell, `100.0%` XY overlap on primary NE wet bay (`rm_wc_gf` / `rm_bath_f1`).
- **Discrepancies / Inconsistencies Found:**
  1. **`obj_console_foyer` × `op_arch_foyer_hall`** (`550 mm` overlap) — **missed** because archways have `swing: null`.
  2. **4 F1 exterior wall `room_ids` metadata mismatches** (`w_f1_ext_n_master`, `w_f1_ext_w_bed2`, `w_f1_ext_s_east`, `w_f1_ext_e_master`) omit touching corner/adjacent rooms.
  3. **Stair geometry unmodeled inside `st_main`:** no tread/riser/landing polygons exist, concealing the side-entry clash (`Y=[6200..7400]`).
  4. **Cross-level validator bug confirmed:** `op_door_wc_gf × op_door_bath_f1 = 0.5025 m²` (`WARN-0002`) **and** an unflagged `0.0099 m²` overlap `op_door_kitchen × op_door_bed2` (both separated by `3,200 mm` vertically!).
  5. **`rm_kitchen` tagged `is_habitable: false`** despite `16.00 m²`, `requires_daylight: true`, and acting as the villa's sole dining space — suppressing `total_habitable_area_m2` (`58.35` vs `74.35 m²`) and inflating `circulation_to_habitable_pct` (`77.81%` vs `61.06%`).
  6. **Report hop-count error:** "6-node graph distance" in `03_zoning_bubble.json` L91 and `10_design_report.md` L37 is actually **6 hops / 7 nodes**.
  7. **SVG check-sheet defects** (verified directly in `06_villa_01_gf.svg` & `07_villa_01_f1.svg`): `stroke-linecap="square"` creates corner "ears" on exterior walls; orange `!` warning badge renders identically on **both** GF and F1 sheets; centered room text overlaps furniture/stair labels (e.g., `Guest Salon`/`Coffee Table`, `Stairwell (GF)`/`STAIR (20R)`, `Master Bed`/`Master Bedroom`, `WC`/`Family Bathroom`); and the visible tan `Foyer Console` polygon clearly cuts across the white foyer-hall archway gap!

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** Using canonical integer-mm JSON with cleanly separated collections (`rooms`, `walls`, `openings`, `objects`, `stairs`) and refusing to hack geometry to silence false-positive `WARN-0002` shows disciplined engineering hygiene.
- **Weaknesses:** This run proves **schema/validator green ≠ clash-free architecture**. Unmodeled fixtures (chairs, kitchen appliances, stair treads/landings, plumbing chases, RC columns) and archway-blind clearance checks let real physical defects slip right past `FAIL: 0`. The `rm_kitchen` `is_habitable` classification should also be explicitly reconciled with project/jurisdiction conventions so circulation KPIs are transparent rather than skewed.

---

### 4.9 Architectural Composition — **2 / 5**

**OBJECTIVE MEASURABLE DATA**
- **Massing:** GF outer shell = `86.24 m²` (`9.8 × 8.8 m`). F1 gross = `71.54 m²` (`0.00 m²` cantilever). Exposed GF flat roof steps (`GF minus F1`) = **`14.70 m²`**: SE over `rm_foyer` = `8.40 m²` (`4,200 × 2,000 mm`), NW over `rm_kitchen` = `6.30 m²` (`1,500 × 4,200 mm`). Neither step has a door providing balcony/terrace access.
- **Vertical Window Centerline Alignment (GF vs. F1):**
  - South main: `op_win_salon_s` (`X=6800`, `2.4 m`) vs `op_win_master_s` (`X=6100`, `1.8 m`) → **`700 mm` offset** ⚠️
  - South East: `op_win_foyer_s` (`X=11000`, `1.0 m`) vs `op_win_hall_f1_s` (`X=10350`, `0.9 m`) → **`650 mm` offset** ⚠️
  - West main: `op_win_salon_w` (`Y=6300`, `2.0 m`) vs `op_win_master_w` (`Y=5900`, `1.6 m`) → **`400 mm` offset** ⚠️
  - North main: `op_win_kitchen_n` (`X=6500`, `1.8 m`) vs `op_win_bed2_n` (`X=7200`, `1.6 m`) → **`700 mm` offset** ⚠️
  - North wet: `op_win_wc_gf_n` (`X=12200`, `0.8 m`) vs `op_win_bath_f1_n` (`X=12500`, `1.0 m`) → **`300 mm` offset** ⚠️
  - North hall: `op_win_hall_gf_n` (`X=10350`, `0.9 m`) vs `op_win_hall_f1_n` (`X=10350`, `0.9 m`) → **`0 mm` aligned** ✓
  - East stair: `op_win_stair_gf_e` (`Y=7900`, `1.4 m`) vs `op_win_stair_f1_e` (`Y=7900`, `1.4 m`) → **`0 mm` aligned** ✓
- **Program / Bedroom Yield:** `2` bedrooms total inside `157.78 m²` gross (`129.83 m²` net). No dining room, no family *séjour*, no balcony/loggia, no covered veranda, no rooftop access stair.

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** Avoiding arbitrary cantilevers (`0.00 m²`) and stepping back above the SE foyer entry (`2.0 m` deep canopy) is a sensible, climate-friendly massing instinct — it gives a shaded arrival porch on the South street facade.
- **Weaknesses:**
  - **The NW `1.5 × 4.2 m` Step-Back Makes Zero Architectural Sense:** Cutting a `6.30 m²` inaccessible notch out of the upper corner *purely* to keep Bedroom 2 near `14 m²` adds two extra exterior corners, increases envelope heat loss, creates a waterproofing/flashing headache over the kitchen ceiling, breaks seismic plan regularity, and drops a `300 mm` masonry wall straight onto the middle of the kitchen slab — **all while throwing away `6.30 m²` that could have stayed flush as a Master en-suite, walk-in closet, study, or sheltered balcony!**
  - **Uncomposed Elevations:** **5 out of 7** vertical window pairs miss alignment by `300–800 mm`. Built as drawn, the South street facade and North rear facade would look accidental and unresolved — like two separate floor plans stacked without ever drawing an elevation.
  - **Poor Family-Villa Program Yield:** Producing only **2 bedrooms, 1 family bath, 0 dining room, and 0 family *séjour*** in a **`158 m²` gross R+1 villa** is very inefficient. With compact circulation and flush F1 perimeter walls, a `158 m²` gross R+1 villa comfortably delivers a **3-bedroom villa with Master en-suite + guest dining/family *séjour* + laundry/storage** (subject to client confirmation).

---

### 4.10 Constructability Considerations — **2 / 5**

**OBJECTIVE MEASURABLE DATA**
- **F1 Exterior/Load-Bearing Wall Continuity onto GF LB/Ext Walls:**
  - `w_f1_ext_n_master` (`300 mm`, `1,800 mm`): **`16.7%`** supported; `1,500 mm` (`0.450 m²`) hangs over GF `rm_salon`. (**NOT flagged** in `03_zoning_bubble.json` or `10_design_report.md`!)
  - `w_f1_ext_w_bed2` (`300 mm`, `4,500 mm`): **`11.1%`** supported; **`0.960 m²` over GF `rm_kitchen` (`3,200 mm` span) AND `0.240 m²` over GF `rm_salon` (`800 mm` span)**. (Author understated this as sitting only over `rm_kitchen`.)
  - `w_f1_ext_s_east` (`300 mm`, `4,500 mm`): **`11.1%`** supported by GF LB/ext walls; **`29.6%` bears on `100 mm` non-load-bearing brick partition `w_gf_foyer_n`**, and **`59.3%` (`0.800 m²`) overhangs `200 mm` south over GF `rm_foyer`**. (**NOT flagged** in `03_zoning_bubble.json` or `10_design_report.md`!)
  - `w_f1_ext_e_master` (`300 mm`, `2,300 mm`): `71.0%` supported on `200 mm` `w_gf_spine`; `27.6%` (`0.190 m²`) overhangs `100 mm` east over `rm_foyer`. (**NOT flagged**.)
  - `w_f1_master_bed2` (`100 mm` partition, `3,500 mm`): `0.0%` over any GF wall (sits over `rm_salon`).
- **Structural System Definition:** Zero RC columns (*poteaux*), zero beams (*poutres*), zero shear walls (*voiles*), zero foundation elements defined. Two interior walls are labeled `rc_masonry_schematic` (`200 mm`). `RPA 2024` properly marked `NOT_CHECKED`.
- **Wet Stacks & Shafts:** Primary NE wet bay (`rm_wc_gf` / `rm_bath_f1`) overlaps **`100.0%`** in XY (`5.04 m²`), though GF toilet sits against the **East wall** (`X=13550`) while F1 toilet sits against the **South wall** (`Y=10050`) — offset horizontally within the bay; zero vertical MEP chase (*gaine technique*) polygon is drawn. **`rm_kitchen` has `0.0%` overlap** (`1,800 mm` across `rm_hall_gf`).
- **Stair Geometry:** `20R × 160 mm = 3,200 mm`, `T = 300 mm` (`2R + T = 620 mm`), but missing flat `1,100 mm` arrival/departure landing inside `4,000 mm` shaft. No stair continuation to roof terrace.
- **Ceiling / Slab Rhythm:** Consistent `2,900 mm` clear + `300 mm` slab = `3,200 mm` floor-to-floor on GF & F1; lintels `400–800 mm` clear below ceilings. Exposed GF flat roof steps (`14.70 m²`) have no parapet, scupper, flashing, slope-to-drain, or thermal-bridge insulation detail.

**SUBJECTIVE EXPERT HEURISTIC JUDGMENT**
- **Strengths:** Uniform `3,200 mm` floor-to-floor heights (`2,900` clear + `300` slab — compatible with standard Algerian ribbed-slab *plancher corps creux 20+5* + screed/tile finish build-up), `100%` stacked NE wet bay footprint, zero cantilevered slabs, and honest `RPA 2024` `NOT_CHECKED` disclaimers are solid foundations.
- **Critical Buildability Defects:**
  - **Transfer-Beam Epidemic:** Placing **three major `300 mm` double-brick exterior walls** off their GF load paths drives up concrete beam depth, steel tonnage, formwork complexity, deflection cracking over `rm_salon` and `rm_kitchen`, and seismic vulnerability (mass irregularity & vertical stiffness discontinuity). **`w_f1_ext_s_east` resting `200 mm` in thin air above `rm_foyer` and partially on a `100 mm` partition wall is an unambiguous structural failure** unless replaced by a full RC transfer beam (`poutre de reprise`) between structural columns — and omitting that risk from the report while flagging only `w_f1_ext_w_bed2` is a serious blind spot.
  - **Undefined RC Frame for Algeria (RPA 2024):** Residential villas in Algeria typically use **reinforced concrete moment frames / shear walls with non-load-bearing hollow-brick infill**, NOT unreinforced load-bearing masonry. Designing `"load_bearing"` spine walls without locating a single RC column grid (`~3.5–5.0 m` bays aligned vertically GF→F1) leaves the structural engineer to re-grid the entire plan later.
  - **Missing *Gaines Techniques* & Split Kitchen Stack:** Plumbing risers need a `~300 × 600 mm` vertical accessible shaft inside the NE wet bay, and `rm_kitchen` requires either its own NW riser/vent or an accessible sloped under-slab drain avoiding slab weakening across `rm_hall_gf`.
  - **Missing Roof-Terrace Access:** In Algerian residential construction, accessible flat roof terraces (*terrasse accessible*) are standard for maintenance, solar water heaters/tanks, satellite/HVAC servicing, and laundry. Without a roof stair/hatch, roof upkeep becomes difficult.
  - **Missing Waterproofing/Thermal Details at F1 Steps:** The `14.70 m²` exposed flat roof sections over `rm_foyer` and `rm_kitchen` introduce upstand flashing right below `op_win_bed2_w` and `op_win_hall_f1_s` (`sill 900 mm` above interior slab ≈ close to roof waterproofing/parapet height), inviting dampness if not carefully detailed.

---

## 5. Summary of Concrete Strengths vs. Critical Flaws

### Concrete Strengths (Keep These)
1. **Exemplary Regulatory & Data Honesty:** Zero invented POS/PDAU setbacks, slope data, climate data, or RPA 2024 certifications; LPA 2018 properly isolated as `OUT_OF_SCOPE`.
2. **Strong Privacy Topology:** Strict `6-hop / 7-node` vertical + topological separation between `rm_salon` and `rm_master`; buffered front entry facing a blank stairwell wall; discreet rear Guest WC.
3. **Generous Daylight & Natural Ventilation Intent:** Dual-aspect glazing on all 4 primary rooms, lit halls and stairwell, straight N–S F1 hall cross-ventilation path, and clean `100.0%` stacked NE wet-bay footprint.
4. **Clean Canonical Geometry Hygiene:** Valid integer-mm JSON, zero room overlaps, consistent `2,900 / 300 / 3,200 mm` floor rhythm, zero cantilevers, and honest refusal to distort doors just to quiet `WARN-0002`.

### Critical Flaws & Weaknesses (Fix Before Advancing)
1. **[CRITICAL — Safety/Structure]** 3 hanging F1 `300 mm` exterior walls (`w_f1_ext_s_east` on `100 mm` partition + `200 mm` overhang; `w_f1_ext_n_master` 83% over `rm_salon`; `w_f1_ext_w_bed2` 89% over `rm_kitchen` + `rm_salon`) + 0 defined RC columns.
2. **[CRITICAL — Safety/Ergonomics]** `st_main` side archways (`Y=[6200..7400]`) intersect active stair risers with only `200 mm` end buffer instead of a `1,100 mm` flat arrival/departure landing.
3. **[HIGH — Usability/Circulation]** `obj_console_foyer` blocks `550 mm` of `op_arch_foyer_hall`, narrowing passage to **`650 mm`** (missed by validator).
4. **[HIGH — Efficiency/Cost]** Bloated circulation: **`34.97%` total (`45.40 m²`)**, **`20.18%` horizontal (`26.20 m²`)**, `4.13:1` halls with `3.45 m²` dead-end stubs; **`5.04 m²` oversized Guest WC**.
5. **[HIGH — Site/Program]** Symmetric moat siting wastes `183.76 m²` as 4 thin strips; zero usable private courtyard, zero rear/garden/service door (only 1 exterior door total), zero parking/driveway plan; tight `2.6 m` North neighbor margin.
6. **[MEDIUM — Program/Composition]** Missing dining room, family *séjour*, Master en-suite, laundry/storage, kitchen chairs clearance (`400 mm` to South wall), cramped F1 bathroom fixture spacing (`350 mm` WC–vanity / `550 mm` WC–tub), awkward NW roof notch (`6.30 m²`), misaligned facades (5/7 window pairs off `300–800 mm`), unshaded `28.2%` West glazing (`8.48 m²`), and no roof access stair.
7. **[LOW — Metadata/Tooling]** `rm_kitchen` flagged `is_habitable: false` without transparent metric note; 4 F1 wall `room_ids` mismatches; "6-node" vs 7-node prose error; cross-level door-swing validator bug (`WARN-0002` + unflagged `0.0099 m²` kitchen/bed2 overlap); SVG cosmetic flaws (square ears, dual-sheet `!` marker, crowded labels).

---

## 6. Prioritized Improvement Roadmap

### P0 — Mandatory Before Next Schematic Freeze
1. **Eliminate Unnecessary Transfer Beams & Align Structural Grid:** Keep F1 perimeter walls flush above GF exterior/load-bearing walls (especially remove the NW `1.5 × 4.2 m` notch over `rm_kitchen` and align `w_f1_ext_s_east` squarely over a thickened `200 mm` GF bearing beam/wall line with an explicit **RC column + beam grid** on ~`3.5–5.0 m` modules aligned GF→F1 for RPA 2024 engineer handoff).
2. **Fix Stairwell Landing Geometry:** Model explicit tread, riser, and landing polygons inside `st_main`. Either lengthen the shaft to **`≥ 4,900 mm`** (for `1,100 mm` flat South & North landings + `2,700 mm` run), shift to an **end-entry U-stair**, or redesign as a tighter L-stair so zero doorways open directly onto active risers.
3. **Clear the Foyer–Hall Archway Obstruction:** Relocate or shorten `obj_console_foyer` to the East segment (`X=[11200..12000]` or East wall) so the full **`1,200 mm`** clear opening through `op_arch_foyer_hall` is unobstructed — and expand validator checks to test furniture clearance against archways (`swing: null`) as well as doors.

### P1 — High-Impact Architectural & Spatial Upgrades
4. **Re-site Building on the Parcel (Pending POS/PDAU Verification):** Once the local *Certificat d'Urbanisme* confirms permitted setbacks, bias the footprint toward one lateral side (e.g., East or West) and front/mid zone to consolidate a **`60–90 m²` single private rear/side family garden** instead of 4 narrow strips, carve out a provisional **off-street parking bay + driveway curb cut**, and add a **secondary rear/service door** from `rm_kitchen` to the yard/terrace.
5. **Cut Bloated Horizontal Circulation by ~30–40%:** Re-center the stairwell between front/rear bays to slash the `6.2 m` (`4.13:1`) corridors and eliminate the `1.73 m²/floor` dead-end stubs — targeting **~`12%–15%` horizontal circulation** instead of `20.2%`. Reclaim that `~8–12 m²` plus the unused `6.30 m²` NW notch to add **client-confirmed value**: Master en-suite/dressing, dining area, laundry/storage, or a 3rd bedroom.
6. **Re-plan Wet Zones & Kitchen Ergonomics:** Split the `5.04 m²` GF WC bay into a `~2.0 m²` Guest WC + `~2.5 m²` coat/storage/laundry closet; rearrange `rm_bath_f1` fixtures linearly along the wet wall for `≥ 700 mm` clear frontages; add a dedicated **`gaine technique` shaft** aligned vertically for GF WC & F1 bath (and align toilet drainage risers closely); furnish `rm_kitchen` with sink/hob/fridge work triangle + `≥ 900 mm` table-to-wall chair clearances on all seated sides.

### P2 — Envelope, Comfort, Facade Composition & Tooling Hygiene
7. **Align Facades & Shade West Glazing:** Snap F1/GF window centerlines onto shared vertical datum axes (reducing the 5/7 misalignments), add exterior shading/shutters/deep reveals/louvers for the `8.48 m²` West windows, and rotate `rm_salon`'s TV/sofa layout to kill West afternoon screen glare.
8. **Upgrade Privacy & Acoustic Detailing:** Thicken `w_f1_master_bed2` (or insert a wardrobe buffer zone) between the Master bed headboard and Bedroom 2; offset `op_door_master` away from direct view of `op_arch_hall_stair_f1`; verify North `2.6 m` overlooking privacy with POS/neighbor survey.
9. **Add Client-Confirmed Environmental & Roof Provisions:** Confirm whether roof-terrace stair access, a high stairwell clerestory vent (stack purge), and mechanical wet-room extractors (VMC) are required; detail parapet/waterproofing/drainage slopes for any remaining exposed GF flat-roof steps (`rm_foyer` canopy).
10. **Fix Metadata, Reporting & Tooling Bugs (Separate Engineering Ticket):** Reconcile `rm_kitchen` `is_habitable` reporting convention; fix the 4 F1 wall `room_ids` metadata lists; correct `"6-node"` → `"6 hops / 7 nodes"`; patch cross-level `level_id` filter in door-swing clash detection (eliminating `WARN-0002` and catching unflagged `0.0099 m²` cross-level overlap); add archway obstruction checks and stair-landing checks to the validator; fix SVG square wall ears, level-filter `!` markers, and offset colliding labels.

---

## 7. Open Pre-Approval Verification Gate (Unresolved `NOT_CHECKED` Items)

Before ANY revision may be treated as permit-ready or code-compliant, the project team **must** obtain and verify:
1. **Municipal POS/PDAU *Certificat d'Urbanisme*** (setbacks, *vue droite* / prospect, COS, CES, max height) + *livret foncier* / cadastral survey.
2. **Measured topographic survey & geotechnical soil report** (bearing capacity, water table, RPA 2024 seismic zone & soil site class).
3. **Licensed structural engineer review** under **RPA 2024** (RC column/beam/shear-wall framing, any transfer beams, foundations, stair slab).
4. **MEP engineer design** (potable water, sewer, *gaines techniques*, kitchen drainage/exhaust hood, wet-room ventilation, gas/electrical safety).
5. **Environmental simulations & CNERIB DTR verification** (official municipality climate zone, Radiance daylight/glare analysis, thermal/shading compliance).
6. **Client program confirmation** (occupants, budget, garage/parking, dining/*séjour*/en-suite/laundry/terrace/roof-access requirements).
7. **Human licensed architect final sign-off** across all architectural, accessibility, fire/egress, and aesthetic deliverables.
