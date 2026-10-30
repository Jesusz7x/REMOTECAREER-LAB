# Architecture

The repository is an offline-friendly monorepo for source, learning projects, and private local job-search tooling. Published portfolio projects may later be extracted into independent repositories after review.

- Portfolio: static HTML, CSS, and vanilla JavaScript; translations and profile data are separated into `data.js`; no tracking, third-party assets, or server-side form.
- Data Cleaner: standalone schema-aware Python CLI with safe preview/output and JSON report.
- Business Dashboard: static bilingual JavaScript dashboard over deterministic synthetic data.
- Automation Toolkit: preview-first local file operations and flat CSV/JSON conversion.
- Task API: WSGI JSON API bound to loopback, with local SQLite persistence.
- Inventory: SQLite-backed local CLI and transactional movement ledger.
- QA Lab: test plan, regression cases, fixed defect log, and test report.
- Job tracker: local SQLite CLI with validated CSV interchange and no remote account/password storage.
- Tests: Python `unittest` and Node built-in test API; no package install required.

There is no frontend bundler, Docker, or external service. The optional WSGI API is a small local process and is not started automatically. SQLite-backed tools operate on demand, supporting the 4 GiB machine.
