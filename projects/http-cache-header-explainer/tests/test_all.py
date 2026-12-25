import pytest
from cacheexpl.api import app
from cacheexpl.core import explain_cache_control
from fastapi.testclient import TestClient

client = TestClient(app)


def test_explain_cache_control_variants():
    res = explain_cache_control("Cache-Control: public, max-age=3600, immutable")
    assert res["is_cacheable"] is True
    assert res["max_age"] == 3600
    assert res["directives"]["public"] is True
    assert res["directives"]["immutable"] is True
    assert len(res["explanations"]) == 3

    ns = explain_cache_control("no-store")
    assert ns["is_cacheable"] is False
    assert ns["max_age"] is None


def test_empty_header_raises():
    with pytest.raises(ValueError):
        explain_cache_control("   ")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/explain", json={"header": "private, max-age=60"})
    assert ok.status_code == 200
    assert ok.json()["max_age"] == 60

    assert client.post("/explain", json={"header": ""}).status_code == 400
