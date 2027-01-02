from fastapi.testclient import TestClient

from hdrunfold.api import app
from hdrunfold.core import unfold_headers

client = TestClient(app)


def test_unfold_headers() -> None:
    raw = "X-Long: part1\n  part2\n\tpart3\nHost: example.com"
    assert unfold_headers(raw) == {
        "output": "X-Long: part1 part2 part3\nHost: example.com",
        "folded_lines": 2,
    }


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Unfolder" in client.get("/").text
    ok = client.post("/unfold", json={"raw_headers": "A: 1\n 2"})
    assert ok.status_code == 200
    assert ok.json() == {"output": "A: 1 2", "folded_lines": 1}
