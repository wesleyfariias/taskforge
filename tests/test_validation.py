from fastapi.testclient import TestClient
from taskforge.main import app

client = TestClient(app)

def test_title_validation_rejection_whitespace_and_too_long_or_short():
    # inválidos:
    invalid_titles = ["", "  ", "ab", "a" * 121]  

    for t in invalid_titles:
        r = client.post("/tasks", json={"title": t})
        assert r.status_code == 422, f"Expected 422 for title={repr(t)}, got {r.status_code} with {r.text}"

def test_title_is_trimmed_and_accepted_when_valid():
    r = client.post("/tasks", json={"title": "   Task válida   "})
    assert r.status_code == 201
    data = r.json()
    assert data["title"] == "Task válida"
    assert 3 <= len(data["title"]) <= 120

def test_title_edge_lengths():
    
    r1 = client.post("/tasks", json={"title": "abc"})
    assert r1.status_code == 201
    assert r1.json()["title"] == "abc"

   
    t120 = "a" * 120
    r2 = client.post("/tasks", json={"title": t120})
    assert r2.status_code == 201
    assert r2.json()["title"] == t120

    
    t121 = "a" * 121
    r3 = client.post("/tasks", json={"title": t121})
    assert r3.status_code == 422, f"Expected 422 for 121-char title, got {r3.status_code} with {r3.text}"
