import pytest
from fastapi.testclient import TestClient
from slugbatch.api import app
from slugbatch.core import batch_slugify

client = TestClient(app)


def test_unicode_folding_and_collisions() -> None:
    res = batch_slugify(["Café Crème!", "cafe creme", "  Hello World  ", ""])
    assert res["count"] == 3
    assert res["collisions"] == 1
    assert [item["slug"] for item in res["items"]] == [
        "cafe-creme",
        "cafe-creme-2",
        "hello-world",
    ]
    assert res["output"] == "cafe-creme\ncafe-creme-2\nhello-world"

    custom = batch_slugify(["One Two", "One Two"], separator="_", dedupe=True)
    assert custom["output"] == "one_two\none_two_2"


def test_empty_separator_raises() -> None:
    with pytest.raises(ValueError, match="separator"):
        batch_slugify(["hello"], separator="")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "String Slug Batch" in index_res.text

    ok_res = client.post("/slugify", json={"text": "Hello World\nHello World"})
    assert ok_res.status_code == 200
    assert ok_res.json()["output"] == "hello-world\nhello-world-2"

    bad_res = client.post("/slugify", json={"text": "Hello", "separator": ""})
    assert bad_res.status_code == 400
