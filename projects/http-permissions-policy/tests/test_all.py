import pytest
from fastapi.testclient import TestClient
from permpol.api import app
from permpol.core import build_permissions_policy

client = TestClient(app)


def test_build_permissions_policy_cases() -> None:
    res = build_permissions_policy(
        {"camera": "none", "geolocation": "self", "fullscreen": "all"}
    )
    assert res == {
        "header": "camera=(), fullscreen=*, geolocation=(self)",
        "feature_count": 3,
        "disabled_count": 1,
    }


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        build_permissions_policy({})
    with pytest.raises(ValueError, match="Invalid mode"):
        build_permissions_policy({"camera": "allow"})


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Permissions-Policy" in index_res.text

    ok_res = client.post("/build", json={"features": {"camera": "none"}})
    assert ok_res.status_code == 200
    assert ok_res.json()["header"] == "camera=()"

    bad_res = client.post("/build", json={"features": {}})
    assert bad_res.status_code == 400
