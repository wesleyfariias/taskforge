# tests/test_due_date.py
from datetime import date, timedelta
from fastapi.testclient import TestClient
from taskforge.main import app

client = TestClient(app)

def test_validate_today_ok():
    today = date.today().isoformat()
    r = client.post("/tasks", json={"title": "Com a data de hoje", "due_date": today})
    
    assert r.status_code in (200, 201)
    assert r.json()["due_date"] == today

def test_validate_future_ok():
    future = (date.today() + timedelta(days=5)).isoformat()
    r = client.post("/tasks", json={"title": "Data futura", "due_date": future})
    assert r.status_code in (200, 201)
    assert r.json()["due_date"] == future

def test_validate_past():
    past = (date.today() - timedelta(days=1)).isoformat()
    r = client.post("/tasks", json={"title": "Data no passado", "due_date": past})
    assert r.status_code == 422
    assert "due_date" in r.text
