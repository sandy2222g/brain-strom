import pytest
from critch.api import app
from critch.core import build_critical_ch
from fastapi.testclient import TestClient

client = TestClient(app)


def test_build_critical_ch_cases() -> None:
    ok = build_critical_ch(["Sec-CH-UA", "DPR"], accept_ch=["sec-ch-ua", "dpr"])
    assert ok == {"header": "Sec-CH-UA, DPR", "hints": ["Sec-CH-UA", "DPR"], "warnings": []}

    warn = build_critical_ch(["Sec-CH-UA", "DPR"], accept_ch=["Sec-CH-UA"])
    assert len(warn["warnings"]) == 1
    assert "DPR" in warn["warnings"][0]


def test_empty_hints_raises() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        build_critical_ch([])


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Critical-CH Builder" in index_res.text

    ok_res = client.post("/build", json={"hints": ["DPR"]})
    assert ok_res.status_code == 200
    assert ok_res.json()["header"] == "DPR"

    bad_res = client.post("/build", json={"hints": []})
    assert bad_res.status_code == 400
