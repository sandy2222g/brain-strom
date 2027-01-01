import pytest
from fastapi.testclient import TestClient
from hostparse.api import app
from hostparse.core import parse_host

client = TestClient(app)


def test_parse_host_cases() -> None:
    dom = parse_host("Host: Example.COM:8080")
    assert dom == {"hostname": "example.com", "port": 8080, "is_ipv6": False}

    ipv6 = parse_host("[::1]:9000")
    assert ipv6 == {"hostname": "::1", "port": 9000, "is_ipv6": True}

    bare = parse_host("api.test")
    assert bare == {"hostname": "api.test", "port": None, "is_ipv6": False}


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_host("   ")
    with pytest.raises(ValueError, match="Invalid port"):
        parse_host("example.com:abc")
    with pytest.raises(ValueError, match="between 1 and 65535"):
        parse_host("example.com:99999")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Host Header Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "localhost:3000"})
    assert ok_res.status_code == 200
    assert ok_res.json() == {"hostname": "localhost", "port": 3000, "is_ipv6": False}

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400
