# Test cases and evidence map

Run all cases with `python3 -m unittest discover -s tests -v`. Test function names map directly to the source.

| ID | Scenario | Expected result | Automated evidence |
|---|---|---|---|
| CSV-01 | Trim values, count missing cells, remove exact duplicate | Separate clean rows and correct counts | `test_trim_missing_and_remove_exact_duplicate` |
| CSV-02 | UTF-8 BOM and Windows-1252 input | Correct decoded headers/values | `test_reads_utf8_bom`, `test_reads_windows_1252` |
| CSV-03 | Extra cells or normalized duplicate headers | Reject with clear error | `test_rejects_extra_columns_and_duplicate_headers` |
| CSV-04 | Schema checks email, integer, ISO date, and possible outlier | Report errors/warnings; retain rows | `test_schema_checks_email_integer_date_and_reports_outlier` |
| CSV-05 | Identifier regex, numeric minimum, strict `YYYY-MM-DD` | Report all invalid values | `test_identifier_pattern_numeric_bounds_and_strict_iso_date` |
| CSV-06 | Destination points at input | Reject; original remains byte-for-byte unchanged | `test_cli_preserves_source_and_rejects_overwrite` |
| CSV-07 | Decline write confirmation when target already exists | No output write; existing target preserved | `test_declined_confirmation_writes_no_output` |
| CSV-08 | Confirm CSV and JSON output | Outputs parse correctly; source is unchanged | `test_confirmed_outputs_are_valid_and_source_is_preserved` |
| JOB-01 | Add minimal candidate listing | New record defaults to `Discovered`; CSV round-trip works | `test_add_defaults_to_discovered_and_export_round_trips` |
| JOB-02 | Missing company/role and invalid state | Reject invalid record | `test_required_fields_and_status_are_validated` |
| JOB-03 | Update date/state and attempt malformed date | Validate; Applied requires confirmation and date | `test_update_fields_and_dates_are_validated` |
| JOB-04 | Delete valid/missing id | Delete existing row; report missing row | `test_delete_requires_existing_record` |
| JOB-05 | Decline delete and export-overwrite prompts | Preserve record and existing export | `test_cli_delete_and_export_decline_do_not_modify_files_or_records` |
| JOB-06 | Export destination equals database path | Reject; database remains queryable | `test_export_refuses_database_path` |
| JOB-07 | Import malformed Applied-state CSV | Reject unless confirmed; insert atomically | `test_import_rejects_unconfirmed_applied_state_atomically` |
| JOB-08 | Missing import headers, invalid row, short/extra/malformed CSV | Actionable error, no partial insert | `test_import_requires_header_and_row_errors_are_reported`, `test_malformed_csv_is_reported_without_partial_import` |
| JOB-09 | Search string contains SQL metacharacters | Treat as literal data, return matching row | `test_user_text_is_parameterized_and_searchable` |

## Additional projects

| Area | Coverage | Evidence |
|---|---|---|
| Automation Toolkit | preview/apply, collision-safe plan, regex path safety, duplicate hashes, folder report/validation, flat CSV↔JSON, declined confirmation, optional error log | `tests/test_automation_toolkit.py` |
| Portfolio | required local HTML references exist, CSS makes no external requests, language/theme controls and pending owner facts remain present | `tests/test_portfolio_assets.py` |
| Dashboard | deterministic dataset, formula totals, empty values, inclusive filters, monthly/product aggregates, stable sorting, CSV quote escaping, translated display labels | `projects/02-business-dashboard/dashboard.test.js` |
| Task API | health/create defaults, filtering/pagination, PATCH/GET/DELETE, validation and size/type guards, SQL parameterization, 404/405 | `projects/04-task-management-api/test_task_api.py` via WSGI in-process client |
| Inventory | atomic receives/issues, no negative stock, positive integer enforcement, unique SKU, update/search/low-stock, CSV export/database path guard | `projects/05-inventory-system/test_inventory.py` |
