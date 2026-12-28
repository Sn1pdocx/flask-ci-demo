import pytest


# Перевірка головної сторінки
def test_index(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp.get_json()["message"] == "Hello from Flask CI demo"


# Перевірка працездатності застосунку
def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}


# Перевірка правильного ділення
def test_divide_ok(client):
    resp = client.get("/api/divide?a=10&b=4")
    assert resp.status_code == 200
    assert resp.get_json()["result"] == 3.0


# Перевірка ділення на нуль
def test_divide_by_zero(client):
    resp = client.get("/api/divide?a=1&b=0")
    assert resp.status_code == 400
    assert "нуль" in resp.get_json()["error"]


# Перевірка відсутніх або неправильних параметрів
@pytest.mark.parametrize("query", ["", "?a=1", "?a=x&b=2"])
def test_divide_bad_params(client, query):
    resp = client.get(f"/api/divide{query}")
    assert resp.status_code == 400

def test_stats_empty(client):
    resp = client.get("/api/stats")

    assert resp.status_code == 400
    assert resp.get_json()["error"] == "Немає значень"


def test_stats_single(client):
    resp = client.get("/api/stats?v=5")

    assert resp.status_code == 200
    assert resp.get_json() == {
        "count": 1,
        "mean": 5.0,
        "min": 5.0,
        "max": 5.0,
        "variance": 0.0
    }


def test_stats_multiple(client):
    resp = client.get("/api/stats?v=2&v=4&v=6")

    assert resp.status_code == 200
    assert resp.get_json() == {
        "count": 3,
        "mean": 4.0,
        "min": 2.0,
        "max": 6.0,
        "variance": 4.0
    }