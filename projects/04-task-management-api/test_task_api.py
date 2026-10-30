import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlencode

MODULE_PATH = Path(__file__).with_name("task_api.py")
spec = importlib.util.spec_from_file_location("task_api", MODULE_PATH)
api = importlib.util.module_from_spec(spec)
spec.loader.exec_module(api)


class WsgiClient:
    def __init__(self, app): self.app = app
    def request(self, method, path, body=None, query=None, content_type="application/json"):
        payload = b"" if body is None else json.dumps(body).encode()
        environ = {"REQUEST_METHOD": method, "PATH_INFO": path, "QUERY_STRING": urlencode(query or {}), "CONTENT_LENGTH": str(len(payload)), "CONTENT_TYPE": content_type, "wsgi.input": io.BytesIO(payload)}
        result = {}
        def start(status, headers): result.update(status=status, headers=dict(headers))
        result["body"] = b"".join(self.app(environ, start))
        return result


class TaskApiTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.client = WsgiClient(api.create_app(Path(self.temp.name) / "tasks.sqlite3"))
    def tearDown(self): self.temp.cleanup()

    def test_health_and_create_defaults(self):
        self.assertEqual(self.client.request("GET", "/health")["status"], "200 OK")
        response = self.client.request("POST", "/tasks", {"title": "  Prepare report "})
        self.assertEqual(response["status"], "201 Created")
        task = json.loads(response["body"])
        self.assertEqual((task["title"], task["status"], task["priority"]), ("Prepare report", "todo", "medium"))
        self.assertEqual(response["headers"]["Location"], f"/tasks/{task['id']}")

    def test_list_search_filter_and_pagination(self):
        self.client.request("POST", "/tasks", {"title": "A report", "status": "todo"})
        self.client.request("POST", "/tasks", {"title": "B inventory", "status": "done"})
        response = self.client.request("GET", "/tasks", query={"status": "todo", "q": "report", "limit": "1", "offset": "0"})
        payload = json.loads(response["body"])
        self.assertEqual((payload["total"], len(payload["items"])), (1, 1))

    def test_patch_get_delete_and_not_found(self):
        task = json.loads(self.client.request("POST", "/tasks", {"title": "Task"})["body"])
        task_id = task["id"]
        patch = self.client.request("PATCH", f"/tasks/{task_id}", {"status": "done", "priority": "high"})
        self.assertEqual(json.loads(patch["body"])["status"], "done")
        self.assertEqual(self.client.request("GET", f"/tasks/{task_id}")["status"], "200 OK")
        self.assertEqual(self.client.request("DELETE", f"/tasks/{task_id}")["status"], "204 No Content")
        self.assertEqual(self.client.request("GET", f"/tasks/{task_id}")["status"], "404 Not Found")

    def test_rejects_bad_fields_dates_and_body(self):
        for body in ({}, {"title": "x", "status": "sent"}, {"title": "x", "due_date": "20261030"}, {"title": "x", "unexpected": "y"}):
            self.assertEqual(self.client.request("POST", "/tasks", body)["status"], "400 Bad Request")
        self.assertEqual(self.client.request("POST", "/tasks", {"title": "x"}, content_type="text/plain")["status"], "400 Bad Request")
        self.assertEqual(self.client.request("GET", "/tasks", query={"limit": "999"})["status"], "400 Bad Request")

    def test_parameterized_search_and_route_method_errors(self):
        self.client.request("POST", "/tasks", {"title": "x' OR 1=1 --"})
        result = json.loads(self.client.request("GET", "/tasks", query={"q": "x' OR 1=1 --"})["body"])
        self.assertEqual(result["total"], 1)
        self.assertEqual(self.client.request("PUT", "/tasks")["status"], "405 Method Not Allowed")
        self.assertEqual(self.client.request("GET", "/missing")["status"], "404 Not Found")


if __name__ == "__main__": unittest.main()
