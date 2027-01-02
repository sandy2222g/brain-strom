from __future__ import annotations

from fastapi.testclient import TestClient

from bomchk.api import app
from bomchk.core import check_bom

client = TestClient(app)


def test_check_bom() -> None:
    assert check_bom("\ufeffhello\ufeffworld") == {
        "has_leading_bom": True,
        "bom_count": 2,
        "stripped": "helloworld",
    }
    assert check_bom("hello\ufeff") == {
        "has_leading_bom": False,
        "bom_count": 1,
        "stripped": "hello",
    }
    assert check_bom("clean") == {
        "has_leading_bom": False,
        "bom_count": 0,
        "stripped": "clean",
    }


def test_api_health_index_and_check() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "UTF-8 BOM Checker" in idx.text

    ok = client.post("/check", json={"text": "\ufeffhi"})
    assert ok.status_code == 200
    assert ok.json() == {"has_leading_bom": True, "bom_count": 1, "stripped": "hi"}
