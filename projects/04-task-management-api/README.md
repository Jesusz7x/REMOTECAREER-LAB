# Task Management API

A small REST-style JSON API using Python's WSGI standard library and SQLite. It has no third-party runtime dependencies, authentication, or external network calls.

## Run locally

```sh
python3 projects/04-task-management-api/task_api.py --db /tmp/tasks.sqlite3 --port 8000
```

The server binds only to loopback (`127.0.0.1`) by default. Do not expose it to the Internet; it has no authentication or TLS. Stop it with Ctrl+C.

## Endpoints

| Method | Path | Behavior |
|---|---|---|
| GET | `/health` | Local health response |
| POST | `/tasks` | Create validated task; returns 201 and `Location` |
| GET | `/tasks?status=todo&q=report&limit=20&offset=0` | Search/filter and paginate |
| GET | `/tasks/{id}` | Retrieve one task |
| PATCH | `/tasks/{id}` | Update provided fields |
| DELETE | `/tasks/{id}` | Delete one task |

JSON task fields: `title` (required, max 200), `description` (max 5,000), `status` (`todo`, `in_progress`, `done`), `priority` (`low`, `medium`, `high`), and optional real `due_date` (`YYYY-MM-DD`). Request bodies are capped at 1 MB. Invalid input returns 400; unknown record/route returns 404; unsupported method returns 405. SQLite values use bound parameters.

## Test

From repository root: `python3 -m unittest discover -s projects/04-task-management-api -v`. WSGI requests are exercised in-process, so tests do not require a local socket.

## Limitations

Single-user local demonstration, no auth, roles, rate limiting, or concurrent migration strategy. Keep private task data out of the repository. No public API is deployed.

## License

MIT; see repository `LICENSE`.
