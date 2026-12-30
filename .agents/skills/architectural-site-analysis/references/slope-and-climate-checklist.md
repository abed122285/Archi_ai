# Slope, Access & Orientation Checklist

Load when `slope_pct > 5%` or when assigning building zones to parcel edges:

1. **Topography & stepped levels:**
   - Record real `elevation_points_mm` (`x_mm`, `y_mm`, `z_mm`) relative to datum `Z = 0` (street curb or benchmark).
   - Calculate height difference across buildable footprint (`delta_z = span_mm * slope_pct / 100`).
   - Consider split-level / stepped slabs (`elevation_offset_mm`) or partial basement/garage on the downhill side to reduce excavation and retaining wall height.
2. **Retaining walls & waterproofing:**
   - Mark uphill earth-contact walls as `wall_type: "retaining"`.
   - Flag drainage, waterproofing, and structural reinforcement for civil/geotechnical engineer verification.
3. **Orientation & climate (heuristic only):**
   - Document true North using `north_angle_deg`.
   - In northern-hemisphere / Algerian contexts, south-facing living spaces typically benefit from winter sun with shading overhangs against high summer sun; west-facing glazing increases late-afternoon heat gain.
   - **Important:** Do NOT claim thermal comfort or daylight adequacy from geometry alone — recommend dedicated solar/thermal simulation (and check applicable CNERIB DTR thermal guides).
4. **Access & street interface:**
   - Check pedestrian vs vehicle entry separation and driveway ramp slope feasibility (flag ramp code check as requiring local verification).
