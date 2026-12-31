import pytest
from fastapi.testclient import TestClient
from rptend.api import app
from rptend.core import build_reporting_endpoints

client = TestClient(app)


def test_build_reporting_endpoints_cases() -> None:
    res = build_reporting_endpoints(
        {"csp": "https://a.test/csp", "default": "https://a.test/def"}
    )
    assert res == {
        "header": 'csp="https://a.test/csp", default="https://a.test/def"',
        "count": 2,
    }


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        build_reporting_endpoints({})
    with pytest.raises(ValueError, match="Invalid endpoint URL"):
        build_reporting_endpoints({"bad": "ftp://a.test/x"})


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Reporting-Endpoints" in index_res.text

    ok_res = client.post("/build", json={"endpoints": {"main": "https://a.test/r"}})
    assert ok_res.status_code == 200
    assert ok_res.json()["header"] == 'main="https://a.test/r"'

    bad_res = client.post("/build", json={"endpoints": {}})
    assert bad_res.status_code == 400
