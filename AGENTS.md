# Project instructions

## Objective
Build a lightweight, honest, privacy-conscious portfolio and job-search lab for a remote-work candidate based in El Salvador. Never invent personal details, employment, qualifications, results, or job listings.

## Structure
- `portfolio/frontend/`: static bilingual portfolio; no build step.
- `projects/01-data-cleaner/`: standalone Python CSV quality tool.
- `tools/job_tracker/`: local SQLite application tracker.
- `tests/`: repository-level regression tests.
- `docs/`: audit, architecture, decisions, security, publication, roadmap, and current status.
- `job_search/`, `resumes/`: truthful job-search and resume materials.
- `EMPLOYMENT-READY/`: owner-facing job-search package; excluded from public repository snapshots and the root ignore list.
- `EMPLOYMENT-READY/repositories/`: separate sanitized publication snapshots with local `main` branches.

## Commands
- `python3 scripts/run_checks.py` (all Python and Node test suites)
- `python3 -m unittest discover -s tests -v` (repository-level tests)
- `python3 projects/01-data-cleaner/clean_csv.py --help`
- `python3 tools/job_tracker/tracker.py --help`
- `python3 tools/job_tracker/tracker.py update --help`
- `python3 tools/job_tracker/tracker.py import --help`
- `python3 tools/automation_toolkit.py --help`
- `python3 tools/csv_reconcile.py --help`
- `node projects/02-business-dashboard/dashboard.test.js`
- `python3 -m http.server 8000 --directory portfolio/frontend` (local preview; stop with Ctrl+C)

## Conventions and quality
- Prefer Python standard library and static HTML/CSS/JS; support the low-memory Debian laptop.
- Keep apps independent, document their own usage, and avoid hidden network calls.
- Run focused automated tests for changed behavior; do not claim checks that were not run.
- Preserve original input files. File-changing operations require preview/explicit output paths.
- Validate inputs, use parameterized SQL, and never log credentials or unnecessary personal data.
- Keep English and Spanish portfolio content in sync.
- GitHub account access and public publication were explicitly authorized by the owner in this session; do not request approval again. Never publish CV drafts or personal application history, and proceed only after authenticated access becomes available.
- A task is complete only when implemented, relevant tests pass, documentation and status are updated, and known limitations are recorded.
