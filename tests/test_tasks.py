from fastapi.testclient import TestClient
from taskforge.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_create_and_list_tasks():
    # cria
    r = client.post("/tasks", json={"title": "Escrever testes"})
    assert r.status_code == 201
    data = r.json()
    assert data["title"] == "Escrever testes"
    assert data["completed"] is False

    # lista
    r2 = client.get("/tasks")
    assert r2.status_code == 200
    items = r2.json()
    assert any(t["title"] == "Escrever testes" for t in items)

def test_complete_and_delete():
    # cria
    r = client.post("/tasks", json={"title": "Concluir algo"})
    tid = r.json()["id"]

    # completa
    r2 = client.patch(f"/tasks/{tid}/complete")
    assert r2.status_code == 200
    assert r2.json()["completed"] is True

    # apaga
    r3 = client.delete(f"/tasks/{tid}")
    assert r3.status_code == 204
