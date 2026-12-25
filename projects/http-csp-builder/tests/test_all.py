import pytest
from cspbuild.api import app
from cspbuild.core import build_csp
from fastapi.testclient import TestClient

client = TestClient(app)


def test_build_csp_cases() -> None:
    strict = build_csp(
        {"script-src": ["'self'"], "default-src": ["'self'"], "object-src": ["'none'"]},
        report_only=False,
    )
    assert strict["header_name"] == "Content-Security-Policy"
    assert strict["header_value"].startswith("default-src 'self';")
    assert strict["warnings"] == []

    risky = build_csp(
        {"script-src": ["'self'", "'unsafe-inline'", "'unsafe-eval'"], "img-src": ["*"]},
        report_only=True,
    )
    assert risky["header_name"] == "Content-Security-Policy-Report-Only"
    assert len(risky["warnings"]) == 3


def test_empty_directives_raises() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        build_csp({})


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "CSP Builder" in index_res.text

    ok_res = client.post("/build", json={"directives": {"default-src": ["'self'"]}})
    assert ok_res.status_code == 200
    assert ok_res.json()["full_header"] == "Content-Security-Policy: default-src 'self'"

    bad_res = client.post("/build", json={"directives": {}})
    assert bad_res.status_code == 400
