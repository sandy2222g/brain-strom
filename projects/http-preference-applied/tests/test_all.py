import pytest
from fastapi.testclient import TestClient
from prefapp.api import app
from prefapp.core import diff_preferences

client = TestClient(app)


def test_diff_preferences_cases() -> None:
    res = diff_preferences(
        "Prefer: respond-async, return=representation",
        "Preference-Applied: return=representation",
    )
    assert res["honored"] == ["return"]
    assert res["ignored"] == ["respond-async"]


def test_empty_requested_raises() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        diff_preferences("   ", "return=minimal")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Preference-Applied Diff" in index_res.text

    ok_res = client.post("/diff", json={"requested": "return=minimal", "applied": "return=minimal"})
    assert ok_res.status_code == 200
    assert ok_res.json()["honored"] == ["return"]

    bad_res = client.post("/diff", json={"requested": "", "applied": ""})
    assert bad_res.status_code == 400
