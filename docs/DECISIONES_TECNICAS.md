# Technical decisions

## 2026-10-30 — Keep the release dependency-free
The machine has 3.7 GiB RAM and about 1.1 GiB available at audit time. Python 3.13 and its SQLite module are available; pytest, pandas, FastAPI, and openpyxl are not. Use Python standard library, SQLite, and static browser-native code. Node's built-in test API is used for the dashboard core, without installing npm packages.

## 2026-10-30 — Use a local CLI for application tracking
A CLI with SQLite makes CRUD, filtering, and validated interchange testable without a long-running server or framework. A browser GUI can be added if actual use warrants the extra surface area.

## 2026-10-30 — Use built-in WSGI for the local task API
FastAPI was not installed, and adding a dependency was unnecessary for this small demonstration. A standard-library WSGI JSON API covers HTTP semantics and is directly testable in process. It binds to loopback and must not be exposed publicly.

## 2026-10-30 — Do not infer identity or credentials
The workspace contained no personal profile files. Portfolio details are configurable placeholders marked for confirmation; no email, social account, degree, proficiency, or availability is fabricated.

## 2026-10-30 — Preserve the pre-existing `.git` directory
The supplied `.git` is an empty directory, not a Git repository. It is protected/read-only and was not changed. Repository initialization must happen in an authorized writable location or after correcting that environment setup.
