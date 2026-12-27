import pytest
from emailhdr.api import app
from emailhdr.core import parse_email_headers
from fastapi.testclient import TestClient

client = TestClient(app)


def test_parse_folded_and_multiple_received():
    raw = (
        "Received: from a.example.com\n"
        "    by b.example.com\n"
        "Received: from b.example.com by c.example.com\n"
        "From: Ada <ada@example.com>\n"
        "Subject: Multi-line\n"
        "    Subject\n"
        "Authentication-Results: spf=pass\n"
    )
    res = parse_email_headers(raw)
    assert res["from"] == "Ada <ada@example.com>"
    assert res["subject"] == "Multi-line Subject"
    assert len(res["received_hops"]) == 2
    assert res["received_hops"][0] == "from a.example.com by b.example.com"
    assert res["authentication_results"] == ["spf=pass"]
    assert res["to"] is None
    assert res["header_count"] == 5


def test_empty_headers_raises():
    with pytest.raises(ValueError):
        parse_email_headers("   \n ")


def test_api_health_index_and_parse():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/parse", json={"raw_headers": "From: a@b.com\nSubject: Hi\n"})
    assert ok.status_code == 200
    assert ok.json()["subject"] == "Hi"

    assert client.post("/parse", json={"raw_headers": ""}).status_code == 400
