# Quality Assurance Lab — CSV Cleaner and Job Tracker

A reproducible manual/automated QA package for two local Python tools in this workspace. It documents scope, positive/negative/boundary cases, resolved defects, and execution results. No defects are claimed without a reproducible behavior and regression check.

## Run

From the repository root:

```sh
python3 scripts/run_checks.py
```

This uses Python's and Node's built-in test support. QA evidence and reproducible cases are in `TEST_PLAN.md`, `TEST_CASES.md`, `DEFECT_LOG.md`, and `TEST_REPORT.md`.

## Applications under test

- `projects/01-data-cleaner/clean_csv.py`: CSV reading, preview, schema validation, duplicate/whitespace cleanup, JSON report, and safe output handling.
- `tools/job_tracker/tracker.py`: SQLite CRUD, state validation, search, filters, date/URL validation, protected Applied state, and CSV interchange.

## Evidence limits

Automated tests exercise the business logic and filesystem behavior using temporary test directories. A local HTTP server could not be started in the managed environment because socket creation was denied. The portfolio's visual review was confirmed by the owner, but this QA package does not claim an independent browser, keyboard, mobile, screen-reader, performance, or cross-browser run. Test results describe only the cases listed, not proof of zero defects.
