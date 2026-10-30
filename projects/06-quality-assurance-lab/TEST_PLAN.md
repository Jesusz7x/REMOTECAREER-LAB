# Test plan

## Objective
Verify core data integrity and failure handling for the CSV Cleaner and job tracker before showing them as portfolio projects.

## Scope

| Area | In scope | Out of scope |
|---|---|---|
| CSV ingestion | UTF-8 BOM, Windows-1252, headers, malformed width, whitespace | Arbitrary terabyte files; every legacy encoding |
| CSV quality | missing cells, exact duplicates, schema types, identifier patterns, numeric bounds, IQR warnings | Business-specific schemas not supplied by caller |
| CSV output | preview confirmation, source preservation, destination collision, valid CSV/JSON, atomic replacement | Power loss between replacing two separate output/report files |
| Tracker | SQLite create/read/update/delete, legal states, required fields, date/URL validation, SQL parameterization | Concurrent multi-user use, web GUI, authentication |
| CSV interchange | headers, width, status/date validation, atomic import, export path protection | Excel workbook/XLSX formatting |
| Portfolio | static local references and language data inspected | browser rendering and assistive-technology validation in this environment |

## Test approach
- Automated functional tests use Python `unittest`, synthetic values, temporary SQLite databases, and temporary files.
- Negative cases assert an actionable error or a safe no-op, and verify original records/files remain unchanged.
- No external service, personal data, or network access is used by the tests.
- CLI examples and static JavaScript/Python syntax are separately checked from the repository root.

## Entry/exit
- Entry: Python 3.10+ and workspace files present.
- Exit for this iteration: all listed automated tests pass; known environment and coverage limits remain in `TEST_REPORT.md`.
