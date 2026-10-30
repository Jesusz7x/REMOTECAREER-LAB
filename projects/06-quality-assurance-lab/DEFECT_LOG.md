# Defect log

Only reproducible issues observed during code review/verification are recorded. All listed items have been corrected and have named regression checks.

| ID | Reproduction / impact | Fix | Evidence | Status |
|---|---|---|---|---|
| QA-001 | Python `date.fromisoformat` accepts compact forms beyond the documented `YYYY-MM-DD`; a supposed strict CSV date could pass in another representation. | Require the exact `YYYY-MM-DD` shape and a valid calendar date. Applied to cleaner schemas and tracker dates. | `test_identifier_pattern_numeric_bounds_and_strict_iso_date`; `test_update_fields_and_dates_are_validated` | Fixed |
| QA-002 | A CSV export path identical to the tracker DB path could replace the SQLite database with CSV text. | Reject destination path equal to the active database; export via same-directory temporary file and atomic replace. | `test_export_refuses_database_path` | Fixed |
| QA-003 | A caller could mark a candidate `Applied` without an explicit confirmation/date, blurring discovered versus submitted applications. | Require an explicit confirmation flag and recorded application date when entering `Applied`; imports enforce the same rule. | `test_update_fields_and_dates_are_validated`; `test_import_rejects_unconfirmed_applied_state_atomically` | Fixed |
| QA-004 | Existing CSV export destination could be silently replaced by CLI usage. | Prompt before replacing an existing file; support explicit `--yes`; decline preserves the existing file. | `test_cli_delete_and_export_decline_do_not_modify_files_or_records` | Fixed |
| QA-005 | CSV schema validation had no configurable identifier-pattern or numeric-range rules. | Add `identifier` with an explicit regex pattern and numeric `min`/`max`; invalid schema is rejected. | `test_identifier_pattern_numeric_bounds_and_strict_iso_date` | Fixed |
| QA-006 | Tracker CLI initially exposed only status changes, which prevented correcting other stored fields and lacked record deletion. | Add validated field updates and a deletion command with a confirmation prompt. | `test_update_fields_and_dates_are_validated`; `test_delete_requires_existing_record`; `test_cli_delete_and_export_decline_do_not_modify_files_or_records` | Fixed |

No production customer data was used. These are development findings in this local project, not reports of incidents in a deployed system.
