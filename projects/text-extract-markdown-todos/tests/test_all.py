from __future__ import annotations

from fastapi.testclient import TestClient

from extmdtodo.api import app
from extmdtodo.core import extract_todos

client = TestClient(app)


def test_extract_todos_all_and_open_only() -> None:
    md = "- [ ] Task A\n- [x] Task B\n* [X] Task C\n* [ ] Task D\n"
    all_items = extract_todos(md, only_open=False)
    assert all_items == {
        "items": [
            {"text": "Task A", "done": False},
            {"text": "Task B", "done": True},
            {"text": "Task C", "done": True},
            {"text": "Task D", "done": False},
        ],
        "total": 4,
        "open_count": 2,
        "done_count": 2,
    }

    open_only = extract_todos(md, only_open=True)
    assert len(open_only["items"]) == 2
    assert open_only["done_count"] == 2


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract Markdown Todos" in idx.text

    ok = client.post("/extract", json={"text": "- [ ] Open\n- [x] Done", "only_open": True})
    assert ok.status_code == 200
    assert ok.json()["items"] == [{"text": "Open", "done": False}]
