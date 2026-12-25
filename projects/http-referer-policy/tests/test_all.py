import pytest
from fastapi.testclient import TestClient
from refpol.api import app
from refpol.core import list_policies, lookup_policy

client = TestClient(app)


def test_lookup_and_list_policies() -> None:
    policies = list_policies()
    assert len(policies) == 8
    assert [p["policy"] for p in policies] == sorted(p["policy"] for p in policies)

    nr = lookup_policy("NO-REFERRER")
    assert nr["privacy_level"] == "strict"
    assert nr["sends_on_downgrade"] is False
    assert nr["cross_origin"] == "none"

    with pytest.raises(ValueError, match="Unknown Referrer-Policy"):
        lookup_policy("bogus-policy")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Referrer-Policy" in index_res.text

    all_res = client.get("/policies")
    assert all_res.status_code == 200
    assert len(all_res.json()["policies"]) == 8

    one_res = client.get("/policies/no-referrer")
    assert one_res.status_code == 200
    assert one_res.json()["policy"] == "no-referrer"

    bad_res = client.get("/policies/bad")
    assert bad_res.status_code == 404
