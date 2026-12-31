import pytest
from acceptch.api import app
from acceptch.core import build_accept_ch
from fastapi.testclient import TestClient

client = TestClient(app)


def test_build_accept_ch_cases() -> None:
    res = build_accept_ch(["sec-ch-ua", "DPR", "dpr", "save-data"])
    assert res == {
        "header": "Sec-CH-UA, DPR, Save-Data",
        "hints": ["Sec-CH-UA", "DPR", "Save-Data"],
        "count": 3,
    }


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        build_accept_ch([])
    with pytest.raises(ValueError, match="Unknown Client Hint"):
        build_accept_ch(["X-Fake-Hint"])


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Accept-CH Builder" in index_res.text

    ok_res = client.post("/build", json={"hints": ["viewport-width", "dpr"]})
    assert ok_res.status_code == 200
    assert ok_res.json()["header"] == "Viewport-Width, DPR"

    bad_res = client.post("/build", json={"hints": []})
    assert bad_res.status_code == 400
