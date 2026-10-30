# Test report — 2026-10-30

## Result

- Command: `python3 scripts/run_checks.py`
- Result: 55 tests passed, 0 failed (38 repository suite + 5 task API + 6 inventory + 6 dashboard).
- Runtime: about two seconds on the current workspace environment.
- Tests use Python standard library and temporary files/databases; no packages were installed.
- Additional checks: Node syntax check, Python byte-compilation, CLI help, CSV/JSON parse checks, local HTML-link scan.
- Additional security/document checks: Markdown relative-link scan (0 missing targets), high-confidence secret-pattern scan (0 matches), and no `.env*` files present.
- Tool duration observed: about 2 seconds for the full test runner, with low-volume synthetic fixtures.

## Environment

Debian 13 (trixie), x86_64, Python 3.13.5, Node 20.19.2, SQLite 3.46.1 through Python. No browser automation framework is installed.

## Limitations

- HTTP preview could not start because this environment denies socket creation (`PermissionError`). A Firefox headless screenshot attempt also exited with segmentation fault (139); the owner reports the original design was reviewed, but no independent rendering test of this updated release was obtained.
- No automated keyboard, mobile viewport, screen-reader, contrast, or browser compatibility test was possible.
- CSV Cleaner reads full input files into memory. A generated 10,000-row (~466 KiB) sample completed in 0.302 seconds with about 25 MiB child peak RSS in this environment; multi-million-row files remain unbenchmarked.
- Tests cover listed logic and regression cases only; they do not prove absence of defects.
- A Markdown link scan only checks relative target existence; it does not validate external destinations or guarantee that job pages remain open.
- Six generated CV PDFs passed `pdfinfo` (one A4 page) and `pdftotext` (selectable text, email present, draft warning present). They remain incomplete drafts.
- Prepared repository snapshots each have a local `main` branch. The REMOTECAREER-LAB snapshot test suite passed (34); Python Office Tools suite passed (31); StockPilot suite passed (6). The portfolio browser screenshot attempt did not complete because Firefox headless segfaulted (exit 139).
