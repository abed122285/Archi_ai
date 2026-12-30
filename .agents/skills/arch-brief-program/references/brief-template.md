# Brief Output Template (`*.brief.json`)

```json
{
  "schema_version": "1.0.0",
  "project_id": "villa_example_01",
  "client_summary": "Summary quoting client statements only.",
  "typology": "villa",
  "program_type": "private_villa",
  "jurisdiction": "DZ",
  "floors_target": 2,
  "occupants": null,
  "budget_note": null,
  "spaces": [
    {
      "id": "rm_guest_salon",
      "name": "Guest Salon",
      "type": "guest_salon",
      "zone": "public",
      "count": 1,
      "target_area_m2": null,
      "min_width_mm": null,
      "preferred_level": 0,
      "requires_daylight": true,
      "priority": "hard",
      "source": "client_stated"
    }
  ],
  "adjacencies": [
    {
      "from_id": "rm_entry",
      "to_id": "rm_guest_salon",
      "relation": "required_door",
      "priority": "hard",
      "rationale": "Direct guest access without crossing private family zone."
    }
  ],
  "missing_inputs": [
    "Exact parcel boundary dimensions and north angle",
    "Communal POS/PDAU setbacks, COS, CES, and max building height",
    "Geotechnical/topographic survey status"
  ]
}
```
