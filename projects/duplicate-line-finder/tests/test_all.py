from duplines.api import app
from duplines.core import find_duplicates
from fastapi.testclient import TestClient

client = TestClient(app)


def test_find_duplicates_exact_and_case_insensitive():
    text = "alpha\nbeta\nAlpha\nalpha\n\nbeta  "
    exact = find_duplicates(text, ignore_case=False, trim=True, ignore_blank=True)
    assert exact["total_lines"] == 5
    assert exact["unique_count"] == 3
    assert exact["duplicate_count"] == 2
    assert exact["deduplicated"] == "alpha\nbeta\nAlpha"

    ci = find_duplicates(text, ignore_case=True, trim=True, ignore_blank=True)
    assert ci["unique_count"] == 2
    assert ci["duplicates"][0] == {"line": "alpha", "count": 3}


def test_empty_input():
    res = find_duplicates("")
    assert res == {
        "total_lines": 0,
        "unique_count": 0,
        "duplicate_count": 0,
        "deduplicated": "",
        "duplicates": [],
    }


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    res = client.post("/analyze", json={"text": "a\nb\na"})
    assert res.status_code == 200
    assert res.json()["deduplicated"] == "a\nb"
    assert res.json()["duplicates"] == [{"line": "a", "count": 2}]
