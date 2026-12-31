import pytest
from accpatch.api import app
from accpatch.core import parse_accept_patch
from fastapi.testclient import TestClient

client = TestClient(app)


def test_parse_accept_patch_cases() -> None:
    res = parse_accept_patch(
        "Accept-Patch: application/merge-patch+json, application/json-patch+json, APPLICATION/MERGE-PATCH+JSON"
    )
    assert res == {
        "media_types": ["application/merge-patch+json", "application/json-patch+json"],
        "supports_merge_patch": True,
        "supports_json_patch": True,
    }


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_accept_patch("   ")
    with pytest.raises(ValueError, match="at least one"):
        parse_accept_patch("Accept-Patch:   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Accept-Patch Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "application/merge-patch+json"})
    assert ok_res.status_code == 200
    assert ok_res.json()["supports_merge_patch"] is True

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400
