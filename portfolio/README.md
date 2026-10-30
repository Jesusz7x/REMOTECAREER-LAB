# Portfolio

Static, bilingual portfolio at `frontend/`; no build system or external assets are required. Serve locally from repository root with `python3 -m http.server 8000 --directory portfolio/frontend` and open `http://127.0.0.1:8000`.

Before publishing, replace confirmed profile fields in `frontend/data.js`. Contact links are omitted when unset. A CV download appears only when an actual file path is configured and the file exists. No contact form is shown because this release has no secure submission backend.
