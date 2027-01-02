from fastapi.testclient import TestClient

from hdrunquote.api import app
from hdrunquote.core import unquote_header_param

client = TestClient(app)


def test_unquote_header_param() -> None:
    assert unquote_header_param("utf-8") == {"output": "utf-8", "was_quoted": False}
    assert unquote_header_param('"a \\"b\\"\\\\c"') == {"output": 'a "b"\\c', "was_quoted": True}
    assert unquote_header_param('""') == {"output": "", "was_quoted": True}


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Parameter Unquoter" in client.get("/").text
    ok = client.post("/unquote", json={"value": '"hello world"'})
    assert ok.status_code == 200
    assert ok.json() == {"output": "hello world", "was_quoted": True}
