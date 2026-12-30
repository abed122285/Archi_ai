# Phase 5 — Independent CAD / DXF Delivery Inspection Report

## Verification Scope Distinction (Critical)
- **Structural & Parity Verification (`ezdxf` Python reader + `doc.audit()`):** **EXECUTED (`PASS`)**.
- **Visual Application Verification (opening inside AutoCAD desktop GUI):** **`NOT_CHECKED`** — AutoCAD / `accoreconsole` is **NOT installed** on this remote Linux VM. AutoCAD compatibility is **NOT** claimed as GUI-verified.
- **Native `.dwg` export:** **NOT SUPPORTED** (`ezdxf` outputs editable DXF R2018 only).
- **SketchUp `.skp` export:** **NOT IMPLEMENTED** (specification only).

## Exact Structural Audit & Parity Table
Raw JSON evidence: [artifacts/dxf_inspect_gf.json](artifacts/dxf_inspect_gf.json) and [artifacts/dxf_inspect_f1.json](artifacts/dxf_inspect_f1.json).

| Inspection Criterion | Ground Floor (`08_villa_01_gf.dxf`) | First Floor (`09_villa_01_f1.dxf`) | Status |
|---|---|---|---|
| DXF Version | `AC1032` (R2018) | `AC1032` (R2018) | `PASS` |
| Units (`$INSUNITS` / `$MEASUREMENT`) | `4` (mm) / `1` (metric) | `4` (mm) / `1` (metric) | `PASS` |
| `doc.audit()` errors / fixes | `0` / `0` | `0` / `0` | `PASS` |
| Defined Layers | 16 (`A-*` + `0` + `Defpoints`) | 16 (`A-*` + `0` + `Defpoints`) | `PASS` |
| Site BBox Parity (plan vs DXF) | `18000 × 15000 mm` = `18000 × 15000 mm` | `18000 × 15000 mm` = `18000 × 15000 mm` | `PASS` |
| Room Polylines Parity | `6` / `6` (`A-ROOM-AREA`) | `5` / `5` (`A-ROOM-AREA`) | `PASS` |
| Wall Polylines Parity | `9` / `9` (ext 4 + load 2 + int 3) | `12` / `12` (ext 8 + load 1 + int 3) | `PASS` |
| Opening Blocks Parity (`INSERT`) | `12` / `12` (`WINDOW_UNIT` + `DOOR_LEAF_UNIT`) | `11` / `11` (`WINDOW_UNIT` + `DOOR_LEAF_UNIT`) | `PASS` |
| Furniture Polylines Parity | `10` / `10` (`A-FURN`) | `10` / `10` (`A-FURN`) | `PASS` |
| Linear/Aligned Dimensions | 4 (`18000`, `15000`, `9800`, `8800 mm`) | 4 (`18000`, `15000`, `5600`, `8300 mm`) | `PASS` |
| Non-ASCII `TEXT` entities | `1` (em-dash `—` in title text, SHX `txt` font) | `1` (em-dash `—` in title text, SHX `txt` font) | `WARNING` |
| Opening inside AutoCAD Desktop | Not installed on VM | Not installed on VM | `NOT_CHECKED` |

## Findings for CAD Hardening (V1.1 → V1.2)
1. **BUG-004 (SHX `txt` font & non-ASCII text):** `dxf_export.py` defines text style `ARCHI_TXT` with classic SHX `txt` font, which can turn em-dashes (`—`), `m²` superscripts, or future Arabic labels into `?` glyphs in some AutoCAD installations. Recommend switching to a Unicode TrueType style (e.g., `Arial`/`DejaVu Sans`) or sanitizing title ASCII strings and verifying visually in AutoCAD.
2. **Dimensioning depth:** Current DXF includes overall site and main outer-wall dimensions (4 per floor). Expert permit drawings will also benefit from chained interior room dimensions and window/door centerline ticks.
3. **Human AutoCAD checklist (to perform locally):** Open both DXFs in AutoCAD, verify `UNITS` = mm, plot preview lineweights (`0.50 mm` ext wall vs `0.13 mm` dim), inspect `DOOR_LEAF_UNIT` swing direction parity against SVGs, check `ARCHI_TXT` glyph rendering, and test `Save As .dwg`.
