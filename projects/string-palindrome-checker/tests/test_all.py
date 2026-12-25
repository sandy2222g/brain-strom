import pytest
from fastapi.testclient import TestClient
from palichk.api import app
from palichk.core import check_anagram, check_palindrome

client = TestClient(app)


def test_palindrome_and_anagram():
    assert check_palindrome("A man, a plan, a canal: Panama")["is_palindrome"] is True
    assert check_palindrome("hello")["is_palindrome"] is False

    assert check_anagram("Listen", "Silent")["is_anagram"] is True
    assert check_anagram("hello", "world")["is_anagram"] is False


def test_empty_raises():
    with pytest.raises(ValueError):
        check_palindrome("!!!")
    with pytest.raises(ValueError):
        check_anagram("", "abc")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    p = client.post("/palindrome", json={"text": "racecar"})
    assert p.status_code == 200
    assert p.json()["is_palindrome"] is True

    a = client.post("/anagram", json={"left": "evil", "right": "vile"})
    assert a.status_code == 200
    assert a.json()["is_anagram"] is True

    assert client.post("/palindrome", json={"text": "..."}).status_code == 400
    assert client.post("/anagram", json={"left": "", "right": "a"}).status_code == 400
