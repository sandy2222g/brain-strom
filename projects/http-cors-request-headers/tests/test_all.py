from fastapi.testclient import TestClient

from corsreqhdr.api import app
from corsreqhdr.core import check_request_headers

client = TestClient(app)


def test_check_request_headers() -> None:
    res = check_request_headers(
        ["Authorization", "X-Custom", " "],
        ["authorization", "Content-Type"],
    )
    assert res == {
        "allowed": False,
        "permitted": ["Authorization"],
        "denied": ["X-Custom"],
    }

    wild = check_request_headers(["X-Any", "X-Other"], ["*"])
    assert wild == {
        "allowed": True,
        "permitted": ["X-Any", "X-Other"],
        "denied": [],
    }


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP CORS Request-Headers Checker" in client.get("/").text
    ok = client.post(
        "/check",
        json={"requested": ["Content-Type"], "allowed": ["content-type"]},
    )
    assert ok.status_code == 200
    assert ok.json() == {"allowed": True, "permitted": ["Content-Type"], "denied": []}
