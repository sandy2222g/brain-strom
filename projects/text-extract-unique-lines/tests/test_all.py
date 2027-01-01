from __future__ import annotations

from fastapi.testclient import TestClient

from uniqlines.api import app
from uniqlines.core import unique_lines

client = TestClient(app)


def test_unique_lines_options() -> None:
    text = "Apple\napple\n\nBanana\nApple"
    sens = unique_lines(text, ignore_case=False, drop_blank=True)
    assert sens == {
        "output": "Apple\napple\nBanana",
        "original_count": 5,
        "unique_count": 3,
        "removed_count": 2,
    }

    insens = unique_lines(text, ignore_case=True, drop_blank=False)
    assert insens == {
        "output": "Apple\n\nBanana",
        "original_count": 5,
        "unique_count": 3,
        "removed_count": 2,
    }


def test_api_health_index_and_unique() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Unique Lines Extractor" in idx.text

    ok = client.post("/unique", json={"text": "a\nA\nb", "ignore_case": True})
    assert ok.status_code == 200
    assert ok.json() == {
        "output": "a\nb",
        "original_count": 3,
        "unique_count": 2,
        "removed_count": 1,
    }
