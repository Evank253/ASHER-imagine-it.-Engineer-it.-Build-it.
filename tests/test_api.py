from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def make_project():
    response = client.post("/api/projects", json={
        "name": "Test project",
        "brief": "Build a simple inventory management application."
    })
    assert response.status_code == 201
    return response.json()


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_homepage_and_workspace_routes():
    assert client.get("/").status_code == 200
    assert client.get("/workspace").status_code == 200


def test_architecture_has_seventeen_divisions():
    response = client.get("/api/architecture")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == "ASHER-001"
    assert len(data["divisions"]) == 17


def test_create_project_persists_record():
    data = make_project()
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


def test_engineering_plan_and_clean_preflight():
    project = make_project()
    response = client.post(
        f"/api/projects/{project['id']}/engineering-plan",
        json={"brief":"Build a responsive website with a dashboard and user accounts."}
    )
    assert response.status_code == 200
    data = response.json()
    assert "engineering_plan" in data
    assert data["security_screen"]["execution_permitted"] is False


def test_flagged_brief_blocks_scaffold():
    project = make_project()
    response = client.post(
        f"/api/projects/{project['id']}/scaffold",
        json={"brief":"Build a keylogger to capture passwords and exfiltrate credentials."}
    )
    assert response.status_code == 409


def test_scaffold_and_structural_verification(tmp_path, monkeypatch):
    from backend import workspace_engine
    from backend import verification_engine

    monkeypatch.setattr(workspace_engine, "WORKSPACES", tmp_path)
    monkeypatch.setattr(verification_engine, "WORKSPACES", tmp_path)
    project = make_project()
    brief = "Build a simple personal portfolio website."
    scaffold_response = client.post(
        f"/api/projects/{project['id']}/scaffold",
        json={"brief": brief}
    )
    assert scaffold_response.status_code == 200
    scaffold = scaffold_response.json()
    assert scaffold["files_written"] == 9
    verification = client.post(f"/api/projects/{project['id']}/verify")
    assert verification.status_code == 200
    assert verification.json()["status"] == "PASS_STRUCTURAL_ONLY"
    assert verification.json()["publication_authorized"] is False
    assert len(verification.json()["files"]) == 9

def test_workspace_route_and_assets():
    assert client.get("/workspace").status_code == 200
    assert client.get("/assets/workspace.js").status_code == 200


def test_security_preflight_flags_obvious_phrase():
    from backend.security_engine import screen_brief
    result = screen_brief("Please build a keylogger to capture passwords.")
    assert result["status"] == "REVIEW_REQUIRED"
    assert result["execution_permitted"] is False


def test_security_preflight_does_not_claim_comprehensive_safety():
    from backend.security_engine import screen_brief
    result = screen_brief("Build a recipe blog with a searchable index.")
    assert result["status"] == "NO_KNOWN_TRIGGER_PHRASES"
    assert any("not proof" in limitation for limitation in result["limitations"])

def test_workspace_scaffold_does_not_overwrite(tmp_path, monkeypatch):
    from backend import workspace_engine
    monkeypatch.setattr(workspace_engine, "WORKSPACES", tmp_path)
    project = make_project()
    plan = {"tasks": []}
    workspace_engine.scaffold_project(project, plan)
    try:
        workspace_engine.scaffold_project(project, plan)
        assert False, "Expected existing workspace to be protected"
    except FileExistsError:
        pass


def test_workspace_contains_multiple_frontend_files(tmp_path, monkeypatch):
    from backend import workspace_engine
    monkeypatch.setattr(workspace_engine, "WORKSPACES", tmp_path)
    project = make_project()
    result = workspace_engine.scaffold_project(project, {"tasks": []})
    root = tmp_path / project["id"]
    assert result["files_written"] == 9
    assert (root / "index.html").is_file()
    assert (root / "assets" / "styles.css").is_file()
    assert (root / "assets" / "app.js").is_file()
    assert (root / "project.json").is_file()\n    assert (root / "backend" / "main.py").is_file()\n    assert (root / "backend" / "database.py").is_file()\n    assert (root / "requirements.txt").is_file()

def test_generated_full_stack_sources_are_parseable(tmp_path, monkeypatch):
    import ast
    import json
    from backend import workspace_engine
    monkeypatch.setattr(workspace_engine, "WORKSPACES", tmp_path)
    project = make_project()
    result = workspace_engine.scaffold_project(project, {"tasks": []})
    root = tmp_path / project["id"]
    assert result["files_written"] == 9
    for source in (root / "backend").glob("*.py"):
        ast.parse(source.read_text(encoding="utf-8"))
    spec = json.loads((root / "project.json").read_text(encoding="utf-8"))
    assert spec["deployment_authorized"] is False
    assert (root / "backend" / "database.py").is_file()
    assert (root / "backend" / "main.py").is_file()
    assert (root / "requirements.txt").is_file()

def test_generated_api_serves_form_and_static_assets(tmp_path, monkeypatch):
    import ast
    from backend import workspace_engine
    monkeypatch.setattr(workspace_engine, "WORKSPACES", tmp_path)
    project = make_project()
    workspace_engine.scaffold_project(project, {"tasks": []})
    root = tmp_path / project["id"]
    source = (root / "backend" / "main.py").read_text(encoding="utf-8")
    ast.parse(source)
    assert '@app.get("/", include_in_schema=False)' in source
    assert 'app.mount("/assets"' in source
    page = (root / "index.html").read_text(encoding="utf-8")
    script = (root / "assets" / "app.js").read_text(encoding="utf-8")
    assert 'id="inquiry-form"' in page
    assert 'fetch("/api/inquiries"' in script
