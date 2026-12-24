import pytest
from fastapi.testclient import TestClient

from readlevel.api import app
from readlevel.core import ReadError, analyze_text, count_syllables

c = TestClient(app)


def test_syllables_and_analyze():
    assert count_syllables("cat") == 1
    r = analyze_text("The cat sat on the mat. Simple words are clear.")
    assert r["sentences"] == 2 and r["words"] == 10 and r["flesch"] > 60


def test_empty_rejected():
    with pytest.raises(ReadError):
        analyze_text("   ")


def test_api():
    assert c.get("/health").json() == {"status": "ok"}
    assert c.post("/api/readability", json={"text": "One short sentence."}).status_code == 200
    assert c.get("/").status_code == 200
