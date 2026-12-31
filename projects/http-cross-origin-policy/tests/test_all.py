import pytest
from coepcoop.api import app
from coepcoop.core import build_isolation_headers
from fastapi.testclient import TestClient

client = TestClient(app)


def test_build_isolation_headers_cases() -> None:
    iso = build_isolation_headers()
    assert iso["cross_origin_isolated"] is True
    assert iso["headers"]["Cross-Origin-Embedder-Policy"] == "require-corp"

    not_iso = build_isolation_headers(coep="unsafe-none", coop="same-origin", corp="cross-origin")
    assert not_iso["cross_origin_isolated"] is False


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="Invalid COEP"):
        build_isolation_headers(coep="bad")
    with pytest.raises(ValueError, match="Invalid COOP"):
        build_isolation_headers(coop="bad")
    with pytest.raises(ValueError, match="Invalid CORP"):
        build_isolation_headers(corp="bad")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Cross-Origin Isolation" in index_res.text

    ok_res = client.post("/build", json={"coep": "credentialless", "coop": "same-origin"})
    assert ok_res.status_code == 200
    assert ok_res.json()["cross_origin_isolated"] is True

    bad_res = client.post("/build", json={"coep": "invalid"})
    assert bad_res.status_code == 400
