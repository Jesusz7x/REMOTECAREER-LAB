# Security and privacy

- No credentials, personal documents, or real candidate data are included.
- The tracker database lives in ignored `data/`; exports are created only at a path explicitly chosen by the user. Treat both as private.
- Task API binds to loopback (`127.0.0.1`) only and has no authentication/TLS; do not change that default or expose it publicly without a proper security review.
- Automation file moves and renames require preview plus confirmation, reject known destination collisions, and never delete. A late OS error during a multi-file action may leave earlier planned moves completed.
- Inventory movement writes use a SQLite transaction and reject negative stock; inventory data and exports remain private local business records.
- The static portfolio has no contact backend and makes no network requests. Do not add a fake form handler.
- CSV input is treated as data; originals are never overwritten. Spreadsheet formula-injection mitigation is not a universal CSV guarantee; inspect exports before opening untrusted content in spreadsheet software.
- SQLite operations use bound values. The tracker and inventory tool are single-user local software; only the task API serves HTTP, on loopback without authentication.
- Do not publish the workspace or resumes without inspecting the full file list and obtaining the user's explicit approval.
- Runtime dependencies are Python's and Node's built-ins only; no third-party package is required. No package scanner was needed.
