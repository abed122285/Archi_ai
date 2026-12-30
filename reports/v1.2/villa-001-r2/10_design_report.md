# ARCHI_AI V1.2 — Villa 001 Round 2 Design Report

> **Provenance Note:** Subagent `c908c089e984094e4940e8367d87a4c2` produced
> artifacts `01_brief.brief.json` through `09_villa_01_r2_f1.dxf` and stopped due
> to quota exhaustion before authoring this summary file. This report was
> compiled directly from those generated artifacts and an independent CLI re-run
> of `scripts/validate_plan.py` and `ezdxf.audit()`.

## 1. Concept Summary

**Bioclimatic West-Core / East-Garden R+1 Private Villa (`villa_001_r2`)** on
the `18,000 × 15,000 mm` (`270.00 m²`) South-frontage parcel.

- **Siting:** Compact `9,300 × 9,000 mm` footprint positioned toward the West
  (`x=[2200, 11500]`, `y=[3000, 12000]`), consolidating a `6,500 mm` East
  garden yard instead of four fragmented moat strips.
- **Climate Orientation Strategy (NOT simulated):**
  - West service/stair/wet buffer core minimizing West glazing (`0.56 m²` per
    floor).
  - East/South habitable spaces (`Guest Salon`, `Kitchen` with terrace/garden
    door, `Master Bedroom`, `Bedroom 2`).
- **Structural Continuity (schematic, NOT RPA 2024 engineered):** Exterior
  perimeter walls (`300 mm`), central spine wall (`200 mm`, `load_bearing`),
  and transverse cross wall (`200 mm`, `load_bearing`) align vertically GF↔F1.
- **Vertical Wet Stack:** `rm_wc_gf` (`2.52 m²`) + `rm_laundry_gf` (`3.78 m²`)
  stack directly beneath `rm_bath_f1` (`6.48 m²`).

## 2. Room Schedule & Metrics (from `05_validation_report.json`)

| Level | Room ID | Name | Type | Habitable | Area (`m²`) |
| --- | --- | --- | --- | :---: | ---: |
| `lvl_gf` | `rm_salon` | Guest Salon | `guest_salon` | `true` | `24.01` |
| `lvl_gf` | `rm_kitchen` | Kitchen | `kitchen` | `true` | `16.17` |
| `lvl_gf` | `rm_foyer` | Entry Foyer | `entry_foyer` | `false` | `2.73` |
| `lvl_gf` | `rm_hall_gf` | Hall (GF) | `hall` | `false` | `8.58` |
| `lvl_gf` | `rm_stair_gf` | Stairwell (GF) | `stairwell` | `false` | `11.22` |
| `lvl_gf` | `rm_wc_gf` | Guest WC | `wc` | `false` | `2.52` |
| `lvl_gf` | `rm_laundry_gf` | Laundry / Utility | `laundry` | `false` | `3.78` |
| `lvl_f1` | `rm_master` | Master Bedroom | `master_bedroom` | `true` | `24.01` |
| `lvl_f1` | `rm_dressing_f1` | Master Dressing | `storage` | `false` | `4.81` |
| `lvl_f1` | `rm_bed2` | Bedroom 2 | `bedroom` | `true` | `16.17` |
| `lvl_f1` | `rm_stair_f1` | Stairwell (F1) | `stairwell` | `false` | `11.22` |
| `lvl_f1` | `rm_hall_f1` | Hall (F1) | `hall` | `false` | `6.50` |
| `lvl_f1` | `rm_bath_f1` | Family Bathroom | `bathroom` | `false` | `6.48` |

- **Total Net Interior Area:** `138.20 m²` (`lvl_gf`: `69.01 m²`, `lvl_f1`: `69.19 m²`)
- **Total Habitable Area (`is_habitable: true`, incl. kitchen):** `80.36 m²`
- **Horizontal Circulation:** `17.81 m²` (**`12.89%`** of net area)
- **Stairwell Area (both levels):** `22.44 m²` (`11.22 m²` per floor)
- **Stair (`st_main`):** U-shape, `20` risers × `160 mm` = `3,200 mm`, `300 mm`
  tread (`2R + T = 620 mm` advisory Blondel), `1,000 mm` flights, `200 mm` well,
  `1,200 mm` N & S landings.

## 3. Deterministic Validation & CAD Export Results

Re-verified independently via `uv run python scripts/validate_plan.py --input reports/v1.2/villa-001-r2/04_villa_01_r2.plan.json`:

- **Overall Status:** `NOT_CHECKED` (`GEOMETRY_VALID_WITH_UNCHECKED`)
- **Summary:** `PASS = 12`, `FAIL = 0`, `WARNING = 0`, `NOT_CHECKED = 8`
- **DXF Structural Audit (`ezdxf`):**
  - `08_villa_01_r2_gf.dxf`: `AC1032`, `$INSUNITS=4` (mm), `$MEASUREMENT=1`,
    `audit_errors=0`, `audit_fixes=0`, font=`arial.ttf`, `non_ascii_text_count=0`,
    parity `rooms=7/7, walls=11/11, furn=20/20, inserts=13/13`, `6` dimensions.
  - `09_villa_01_r2_f1.dxf`: `AC1032`, `$INSUNITS=4` (mm), `$MEASUREMENT=1`,
    `audit_errors=0`, `audit_fixes=0`, font=`arial.ttf`, `non_ascii_text_count=0`,
    parity `rooms=6/6, walls=10/10, furn=15/15, inserts=12/12`, `6` dimensions.
- **Independent Visual Preview Check:** Rendered `AC1015` (R2000) temporary
  copies via `dwg-mcp-server v0.2.6` (`r2_gf`: 140 entities, `r2_f1`: 132 entities,
  `0` unsupported); ASCII hyphenated title rendered cleanly with zero `◆` glyphs.

## 4. Regulatory Scope & Unchecked Engineering Items

- `dz-lpa-2018` (`Arrêté du 30 janvier 2018`, JORADP n° 13): strictly
  `OUT_OF_SCOPE` for this private individual villa (`applied: 0`).
- Remaining `NOT_CHECKED` items (8): `POS/PDAU` setbacks & urbanism certificate
  (`NC-0001`, `NC-0003`), `RPA 2024` seismic & structural sizing (`NC-0002`,
  `NC-0020`), `CNERIB DTR` thermal/envelope editions (`NC-0004`), daylight/solar
  simulation (`NC-0005`, `NC-0019`), and advisory corridor ergonomic edition
  (`NC-0006`).
- Native AutoCAD GUI inspection and SketchUp 3D export remain `NOT_CHECKED`.

*Human review and sign-off by a licensed architect and structural engineer are
required prior to any permit or construction use.*
