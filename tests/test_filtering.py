from fastapi.testclient import TestClient
from taskforge.main import app

client = TestClient(app)


def test_filter_completed_task():
    r1 = client.post("/tasks", json={"title": "Pendência"})
    tid1 = r1.json()["id"]

    r2 = client.post("/tasks", json={"title": "Concluída"})
    tid2 = r2.json()["id"]
    client.patch(f"/tasks/{tid2}/complete")

    rc = client.get("/tasks?completed=true")
    assert rc.status_code == 200
    assert all(t["completed"] for t in rc.json())

    rp = client.get("/tasks?completed=false")
    assert rp.status_code == 200
    assert all(not t["completed"] for t in rp.json())
