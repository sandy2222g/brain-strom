import pytest
from fastapi.testclient import TestClient

from hdrcase.api import app
from hdrcase.core import normalize_header_names

client = TestClient(app)


def test_normalize_header_names() -> None:
    raw = "content-type: application/json\nX-CUSTOM-ID: 42"
    assert normalize_header_names(raw, "title") == {
        "output": "Content-Type: application/json\nX-Custom-Id: 42",
        "count": 2,
        "style": "title",
    }
    assert normalize_header_names(raw, "lower")["output"] == (
        "content-type: application/json\nx-custom-id: 42"
    )
    assert normalize_header_names(raw, "upper")["output"] == (
        "CONTENT-TYPE: application/json\nX-CUSTOM-ID: 42"
    )


def test_normalize_header_names_validation() -> None:
    with pytest.raises(ValueError, match="unsupported style"):
        normalize_header_names("Host: a", style="snake")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Header Case Normalizer" in client.get("/").text
    ok = client.post("/normalize", json={"raw_headers": "host: example.com", "style": "title"})
    assert ok.status_code == 200
    assert ok.json()["output"] == "Host: example.com"

    bad = client.post("/normalize", json={"raw_headers": "host: a", "style": "bad"})
    assert bad.status_code == 400
