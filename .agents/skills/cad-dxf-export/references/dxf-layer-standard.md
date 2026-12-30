# DXF Layer & Block Standard (`ARCHI_AI`)

Units: **Millimeters** (`$INSUNITS = 4`, `$MEASUREMENT = 1`), DXF version **R2018**.

| Layer | Purpose | ACI Color | Linetype | Lineweight (0.01 mm) |
|---|---|---:|---|---:|
| `A-SITE` | Parcel boundary | 8 | `DASHED` | 35 |
| `A-SETBACK` | Verified buildable envelope | 5 | `DASHED` | 18 |
| `A-WALL-EXT` | Exterior & retaining walls | 7 | `CONTINUOUS` | 50 |
| `A-WALL-LOAD` | Load-bearing & shear walls | 1 | `CONTINUOUS` | 50 |
| `A-WALL-INT` | Interior partition walls | 7 | `CONTINUOUS` | 30 |
| `A-DOOR` | Door blocks & swings | 30 | `CONTINUOUS` | 20 |
| `A-WINDOW` | Window blocks | 4 | `CONTINUOUS` | 20 |
| `A-ROOM-AREA` | Net interior room polygons | 3 | `CONTINUOUS` | 13 |
| `A-FURN` | Furniture & fixtures | 8 | `CONTINUOUS` | 15 |
| `A-STAIR` | Stair footprints | 6 | `CONTINUOUS` | 25 |
| `A-DIM` | Linear & aligned dimensions | 2 | `CONTINUOUS` | 13 |
| `A-ANNO-TEXT` | Room labels & title note | 7 | `CONTINUOUS` | 18 |
| `A-NORTH` | North symbol | 7 | `CONTINUOUS` | 25 |
| `A-DRAFT-WARN` | Draft watermark (when `--force-draft`) | 1 | `CONTINUOUS` | 35 |

Reusable Blocks: `DOOR_LEAF_UNIT` (unit width scaled by `width_mm` & mirrored by swing side), `WINDOW_UNIT` (unit width scaled by `width_mm` and wall `thickness_mm`).
