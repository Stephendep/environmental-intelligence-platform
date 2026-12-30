from fastapi.testclient import TestClient

import api

client = TestClient(api.app)


class FakeConnection:
    """Pretends to be the database, so tests don't need PostgreSQL."""

    def __init__(self, rows):
        self.rows = rows

    def run(self, sql, **params):
        if "FROM locations" in sql:
            return [[1]]  # Lagos Island's id
        return self.rows

    def close(self):
        pass


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_rainfall_returns_months(monkeypatch):
    rows = [["2025-01-01", 7.3, 22.7, 32, "Much drier than normal"]]
    monkeypatch.setattr(api, "connect", lambda: FakeConnection(rows))

    response = client.get("/rainfall/2025")

    assert response.status_code == 200
    assert response.json()[0]["rainfall_status"] == "Much drier than normal"


def test_unknown_year_gives_404(monkeypatch):
    monkeypatch.setattr(api, "connect", lambda: FakeConnection([]))

    response = client.get("/rainfall/1990")

    assert response.status_code == 404


def test_year_must_be_a_number():
    response = client.get("/rainfall/abc")

    assert response.status_code == 422