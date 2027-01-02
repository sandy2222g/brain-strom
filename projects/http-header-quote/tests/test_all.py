from fastapi.testclient import TestClient

from hdrquote.api import app
from hdrquote.core import quote_header_param

client = TestClient(app)


def test_quote_header_param() -> None:
    assert quote_header_param("utf-8") == {"output": "utf-8", "quoted": False}
    assert quote_header_param('a "b"\\c') == {"output": '"a \\"b\\"\\\\c"', "quoted": True}
    assert quote_header_param("") == {"output": '""', "quoted": True}


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Parameter Quoter" in client.get("/").text
    ok = client.post("/quote", json={"value": "hello world"})
    assert ok.status_code == 200
    assert ok.json() == {"output": '"hello world"', "quoted": True}
