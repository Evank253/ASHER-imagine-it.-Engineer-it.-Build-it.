from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_architecture_has_seventeen_divisions():
    response = client.get("/api/architecture")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == "ASHER-001"
    assert len(data["divisions"]) == 17


def test_create_project_persists_record():
    response = client.post("/api/projects", json={
        "name": "Test project",
        "brief": "Build a simple inventory management application."
    })
    assert response.status_code == 201
    data = response.json()
    assert data["status"] == "PLANNED"
    assert data["authority"]["deployment_authorized"] is False
    fetched = client.get(f"/api/projects/{data['id']}")
    assert fetched.status_code == 200
    assert fetched.json()["id"] == data["id"]


def test_reject_short_brief():
    response = client.post("/api/projects", json={"name": "Test", "brief": "short"})
    assert response.status_code == 422


def test_unknown_project_is_not_found():
    response = client.get("/api/projects/not-a-valid-id")
    assert response.status_code == 404
