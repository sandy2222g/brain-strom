import pytest
from cdisp.api import app
from cdisp.core import build_disposition
from fastapi.testclient import TestClient

client = TestClient(app)


def test_build_disposition_cases() -> None:
    ascii_res = build_disposition("report.pdf", kind="attachment")
    assert ascii_res == {
        "header": 'attachment; filename="report.pdf"',
        "kind": "attachment",
        "ascii_filename": "report.pdf",
        "has_utf8": False,
    }

    utf8_res = build_disposition("résumé.pdf", kind="inline")
    assert utf8_res["kind"] == "inline"
    assert utf8_res["has_utf8"] is True
    assert utf8_res["ascii_filename"] == "resume.pdf"
    assert "filename*=UTF-8''" in utf8_res["header"]


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        build_disposition("   ")
    with pytest.raises(ValueError, match="Invalid kind"):
        build_disposition("a.txt", kind="download")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Content-Disposition" in index_res.text

    ok_res = client.post("/build", json={"filename": "data.csv", "kind": "attachment"})
    assert ok_res.status_code == 200
    assert ok_res.json()["header"] == 'attachment; filename="data.csv"'

    bad_res = client.post("/build", json={"filename": "", "kind": "attachment"})
    assert bad_res.status_code == 400
