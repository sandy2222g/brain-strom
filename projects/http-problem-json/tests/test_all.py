import pytest
from fastapi.testclient import TestClient
from probjson.api import app
from probjson.core import build_problem

client = TestClient(app)


def test_build_problem_cases() -> None:
    basic = build_problem(404)
    assert basic == {
        "type": "about:blank",
        "title": "Not Found",
        "status": 404,
    }

    full = build_problem(
        422,
        title="Validation Failed",
        detail="email is invalid",
        type_uri="https://example.com/probs/validation",
        instance="/users/signup",
    )
    assert full == {
        "type": "https://example.com/probs/validation",
        "title": "Validation Failed",
        "status": 422,
        "detail": "email is invalid",
        "instance": "/users/signup",
    }


def test_invalid_status_raises() -> None:
    with pytest.raises(ValueError, match="400..599"):
        build_problem(200)
    with pytest.raises(ValueError, match="400..599"):
        build_problem(999)


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Problem JSON Builder" in index_res.text

    ok_res = client.post("/build", json={"status": 500, "detail": "boom"})
    assert ok_res.status_code == 200
    assert ok_res.json()["title"] == "Internal Server Error"

    bad_res = client.post("/build", json={"status": 201})
    assert bad_res.status_code == 400
