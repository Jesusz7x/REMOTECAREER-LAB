# Office automation tools

## Automation Toolkit

`automation_toolkit.py` is a standard-library Python CLI. Every mutating command previews its plan and requires an apply option plus confirmation; existing output files also require confirmation. It never deletes files.

```sh
python3 tools/automation_toolkit.py organize /path/to/inbox --mode extension
python3 tools/automation_toolkit.py organize /path/to/inbox --mode date --apply
python3 tools/automation_toolkit.py rename /path/to/inbox --pattern 'draft_' --replace '' --apply
python3 tools/automation_toolkit.py duplicates /path/to/inbox
python3 tools/automation_toolkit.py report /path/to/inbox --output /tmp/files.csv
python3 tools/automation_toolkit.py validate /path/to/project --required docs data incoming
python3 tools/automation_toolkit.py convert data.csv --format json --output /tmp/data.json --apply
```

Operations are limited to top-level files for organize/rename and recurse for duplicate scan/report. Date organization uses UTC modification time (`YYYY/MM`). Duplicate detection reports SHA-256 groups and does not remove them. Conversion supports simple CSV and JSON arrays of flat objects only; XLSX, PDF, and rich document conversion are intentionally unsupported because correct structure preservation cannot be assured with installed dependencies. `--yes` explicitly skips the confirmation prompt; use it only after inspecting the preview. `--log /path/errors.jsonl` writes optional JSON Lines errors/validation failures.

Automated tests: `python3 -m unittest discover -s tests -v`.

## CSV List Reconciliation

`csv_reconcile.py` compares two files on a unique key and reports matched records, field-level differences, keys only on the left/right, and columns present in only one file. It rejects empty/duplicate keys and malformed CSV widths; it never modifies either input.

```sh
python3 tools/csv_reconcile.py old.csv new.csv --key order_id --output-dir /tmp/reconciliation
```

The command prints a summary first. If one of its four result filenames already exists, it asks before replacing it; `--yes` explicitly bypasses that prompt. Outputs are `matched.csv`, `left_only.csv`, `right_only.csv`, and `summary.json`.

All examples use local paths; choose an input folder carefully and test on synthetic copies before using business files.
