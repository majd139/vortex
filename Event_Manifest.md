# Vortex - Event Manifest

Status: Draft for team review
Responsible: Majd and Diala

## Event Fields

| Field | Description |
|---|---|
| event_id | Unique event identifier |
| station_id | Vortex station identifier |
| session_id | Recording session identifier |
| scenario_id | Test scenario identifier |
| ts | Event reception time in UTC |
| source | Event source |
| event_type | Type of detected event |
| armed | Monitoring status |
| weight_ref_g | Reference weight in grams |
| weight_now_g | Current weight in grams |

## Proposed Folder Structure

- docs/ : Project documentation
- docs/examples/ : Synthetic event examples
- contracts/ : Data schemas
- benchmark/scenarios/ : Test scenarios
- data/sessions/ : Local session data, excluded from Git
- output/ : Test results

## Data Rules

- Every event must have a unique ID.
- All timestamps use UTC.
- Weight measurements use grams.
- Weight fields are optional.
- Scenario ID can be null outside testing.
- Session IDs must match the vision records.
- Private participant data must not be uploaded to GitHub.

