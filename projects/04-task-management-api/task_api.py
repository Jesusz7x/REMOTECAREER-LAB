#!/usr/bin/env python3
"""Small local-only task API implemented with WSGI and SQLite."""
from __future__ import annotations

from datetime import date
from contextlib import contextmanager
import json
import re
import sqlite3
from pathlib import Path
from urllib.parse import parse_qs
from wsgiref.simple_server import make_server

STATUSES = ("todo", "in_progress", "done")
PRIORITIES = ("low", "medium", "high")
FIELDS = ("title", "description", "status", "priority", "due_date")
SCHEMA = """CREATE TABLE IF NOT EXISTS tasks (
 id INTEGER PRIMARY KEY, title TEXT NOT NULL, description TEXT NOT NULL DEFAULT '',
 status TEXT NOT NULL DEFAULT 'todo', priority TEXT NOT NULL DEFAULT 'medium',
 due_date TEXT NOT NULL DEFAULT '', created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
 updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
)"""


def validate(data: dict, *, partial: bool = False) -> dict[str, str]:
    if not isinstance(data, dict):
        raise ValueError("JSON body must be an object")
    unknown = set(data) - set(FIELDS)
    if unknown:
        raise ValueError(f"unsupported field(s): {', '.join(sorted(unknown))}")
    if not partial and "title" not in data:
        raise ValueError("title is required")
    result = {}
    for key, value in data.items():
        if not isinstance(value, str):
            raise ValueError(f"{key} must be a string")
        value = value.strip()
        if key == "title" and not value:
            raise ValueError("title cannot be empty")
        if key == "title" and len(value) > 200:
            raise ValueError("title must be at most 200 characters")
        if key == "description" and len(value) > 5000:
            raise ValueError("description must be at most 5000 characters")
        if key == "status" and value not in STATUSES:
            raise ValueError(f"status must be one of: {', '.join(STATUSES)}")
        if key == "priority" and value not in PRIORITIES:
            raise ValueError(f"priority must be one of: {', '.join(PRIORITIES)}")
        if key == "due_date" and value and (not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) or not _valid_date(value)):
            raise ValueError("due_date must be a real date in YYYY-MM-DD format")
        result[key] = value
    return result


def _valid_date(value: str) -> bool:
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


@contextmanager
def _db(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute(SCHEMA)
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def create_app(db_path: Path):
    def app(environ, start_response):
        method = environ.get("REQUEST_METHOD", "GET").upper()
        path = environ.get("PATH_INFO", "/")
        try:
            if path == "/health" and method == "GET":
                return _response(start_response, "200 OK", {"ok": True})
            if path == "/tasks" and method == "GET":
                query = parse_qs(environ.get("QUERY_STRING", ""))
                limit = _integer_query(query, "limit", 20, 1, 100)
                offset = _integer_query(query, "offset", 0, 0, 1000000)
                status = query.get("status", [""])[0]
                if status and status not in STATUSES:
                    raise ValueError(f"status must be one of: {', '.join(STATUSES)}")
                search = query.get("q", [""])[0].strip()
                clauses, values = [], []
                if status:
                    clauses.append("status=?")
                    values.append(status)
                if search:
                    clauses.append("(title LIKE ? OR description LIKE ?)")
                    values.extend((f"%{search}%", f"%{search}%"))
                where = " WHERE " + " AND ".join(clauses) if clauses else ""
                with _db(db_path) as connection:
                    total = connection.execute("SELECT COUNT(*) FROM tasks" + where, values).fetchone()[0]
                    rows = connection.execute("SELECT * FROM tasks" + where + " ORDER BY id DESC LIMIT ? OFFSET ?", [*values, limit, offset]).fetchall()
                return _response(start_response, "200 OK", {"items": [dict(row) for row in rows], "total": total, "limit": limit, "offset": offset})
            if path == "/tasks" and method == "POST":
                data = _body(environ)
                values = validate(data)
                values = {"title": values["title"], "description": values.get("description", ""), "status": values.get("status", "todo"), "priority": values.get("priority", "medium"), "due_date": values.get("due_date", "")}
                with _db(db_path) as connection:
                    cursor = connection.execute("INSERT INTO tasks (title,description,status,priority,due_date) VALUES (:title,:description,:status,:priority,:due_date)", values)
                    row = connection.execute("SELECT * FROM tasks WHERE id=?", (cursor.lastrowid,)).fetchone()
                return _response(start_response, "201 Created", dict(row), [("Location", f"/tasks/{row['id']}")])
            match = re.fullmatch(r"/tasks/(\d+)", path)
            if match:
                task_id = int(match.group(1))
                if method == "GET":
                    with _db(db_path) as connection:
                        row = connection.execute("SELECT * FROM tasks WHERE id=?", (task_id,)).fetchone()
                    return _response(start_response, "200 OK", dict(row)) if row else _response(start_response, "404 Not Found", {"error": "task not found"})
                if method == "PATCH":
                    values = validate(_body(environ), partial=True)
                    if not values:
                        raise ValueError("provide at least one field to update")
                    assignments = ", ".join(f"{key}=?" for key in values)
                    with _db(db_path) as connection:
                        cursor = connection.execute(f"UPDATE tasks SET {assignments}, updated_at=CURRENT_TIMESTAMP WHERE id=?", [*values.values(), task_id])
                        row = connection.execute("SELECT * FROM tasks WHERE id=?", (task_id,)).fetchone() if cursor.rowcount else None
                    return _response(start_response, "200 OK", dict(row)) if row else _response(start_response, "404 Not Found", {"error": "task not found"})
                if method == "DELETE":
                    with _db(db_path) as connection:
                        cursor = connection.execute("DELETE FROM tasks WHERE id=?", (task_id,))
                    if not cursor.rowcount:
                        return _response(start_response, "404 Not Found", {"error": "task not found"})
                    start_response("204 No Content", [("Content-Length", "0")])
                    return [b""]
                return _response(start_response, "405 Method Not Allowed", {"error": "method not allowed"}, [("Allow", "GET, PATCH, DELETE")])
            if path == "/tasks" and method not in ("GET", "POST"):
                return _response(start_response, "405 Method Not Allowed", {"error": "method not allowed"}, [("Allow", "GET, POST")])
            return _response(start_response, "404 Not Found", {"error": "route not found"})
        except (ValueError, json.JSONDecodeError) as exc:
            return _response(start_response, "400 Bad Request", {"error": str(exc)})
        except (OSError, sqlite3.Error):
            return _response(start_response, "500 Internal Server Error", {"error": "internal server error"})
    return app


def _integer_query(query, key, default, minimum, maximum):
    try:
        value = int(query.get(key, [str(default)])[0])
    except ValueError as exc:
        raise ValueError(f"{key} must be an integer") from exc
    if not minimum <= value <= maximum:
        raise ValueError(f"{key} must be between {minimum} and {maximum}")
    return value


def _body(environ) -> dict:
    if environ.get("CONTENT_TYPE", "").split(";", 1)[0].strip().lower() != "application/json":
        raise ValueError("Content-Type must be application/json")
    try:
        length = int(environ.get("CONTENT_LENGTH") or "0")
    except ValueError as exc:
        raise ValueError("invalid Content-Length") from exc
    if length < 0 or length > 1_000_000:
        raise ValueError("request body must be at most 1 MB")
    raw = environ["wsgi.input"].read(length)
    try:
        return json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("request body must contain valid UTF-8 JSON") from exc


def _response(start_response, status, payload, extra_headers=None):
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    headers = [("Content-Type", "application/json; charset=utf-8"), ("Content-Length", str(len(body))), ("Cache-Control", "no-store")]
    if extra_headers:
        headers.extend(extra_headers)
    start_response(status, headers)
    return [body]


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=Path("data/tasks.sqlite3"))
    parser.add_argument("--host", default="127.0.0.1", choices=("127.0.0.1", "localhost"), help="loopback only; API has no authentication")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("port must be in 1..65535")
    with make_server(args.host, args.port, create_app(args.db)) as server:
        print(f"Task API listening locally at http://{args.host}:{args.port} (Ctrl+C to stop)")
        server.serve_forever()


if __name__ == "__main__":
    main()
