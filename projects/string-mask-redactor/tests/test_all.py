from fastapi.testclient import TestClient
from strmask.api import app
from strmask.core import redact_text

client = TestClient(app)


def test_redact_all_and_selective():
    sample = "ada@example.com from 10.0.0.5 with sk-1234567890 and ghp_abcdefghij and Bearer mytoken12345"
    res = redact_text(sample)
    assert res["counts"] == {"emails": 1, "ips": 1, "tokens": 3}
    assert res["total_redactions"] == 5
    assert "ada@example.com" not in res["redacted"]
    assert "10.0.0.5" not in res["redacted"]

    only_email = redact_text(sample, mask_emails=True, mask_ips=False, mask_tokens=False)
    assert only_email["total_redactions"] == 1
    assert "10.0.0.5" in only_email["redacted"]


def test_no_match_text():
    res = redact_text("plain log message")
    assert res["total_redactions"] == 0
    assert res["redacted"] == "plain log message"


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    res = client.post("/redact", json={"text": "mail a@b.com"})
    assert res.status_code == 200
    assert res.json()["redacted"] == "mail [EMAIL]"
