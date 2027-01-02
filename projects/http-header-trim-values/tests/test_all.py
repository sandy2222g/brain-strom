from fastapi.testclient import TestClient

from hdrtrim.api import app
from hdrtrim.core import trim_header_values

client = TestClient(app)


def test_trim_header_values() -> None:
    raw = "Host :   example.com  \nAccept: */*\nCache-Control:  max-age=60,   public"
    assert trim_header_values(raw) == {
        "output": "Host: example.com\nAccept: */*\nCache-Control: max-age=60, public",
        "changed_lines": 2,
    }


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Value Trimmer" in client.get("/").text
    ok = client.post("/trim", json={"raw_headers": "A :  1   2"})
    assert ok.status_code == 200
    assert ok.json() == {"output": "A: 1 2", "changed_lines": 1}
