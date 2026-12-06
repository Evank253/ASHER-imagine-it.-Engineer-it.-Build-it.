"""ASHER-001 API and static web application."""
from __future__ import annotations

import json
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from backend.builder_engine import create_engineering_plan
from backend.project_service import create_project, get_project, list_projects
from backend.security_engine import screen_brief
from backend.verification_engine import verify_workspace
from backend.workspace_engine import scaffold_project

ROOT = Path(__file__).resolve().parents[1]
ARCHITECTURE_FILE = ROOT / "architecture" / "master_architecture.json"
FRONTEND_DIR = ROOT / "frontend"

app = FastAPI(
    title="ASHER-001",
    description="Automated Superhuman Engineering Runtime — Imagine it. Engineer it. Build it.",
    version="0.2.0",
)
app.mount("/assets", StaticFiles(directory=FRONTEND_DIR / "assets"), name="assets")


class ProjectRequest(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    brief: str = Field(min_length=10, max_length=5000)


class BriefRequest(BaseModel):
    brief: str = Field(min_length=10, max_length=5000)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/workspace", include_in_schema=False)
def workspace():
    return FileResponse(FRONTEND_DIR / "workspace.html")


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "ASHER-001 API", "version": "0.2.0"}


@app.get("/api/architecture")
def architecture():
    return json.loads(ARCHITECTURE_FILE.read_text(encoding="utf-8"))


@app.post("/api/projects", status_code=201)
def new_project(payload: ProjectRequest):
    return create_project(payload.name, payload.brief)


@app.get("/api/projects")
def projects():
    return {"projects": list_projects()}


@app.get("/api/projects/{project_id}")
def project(project_id: str):
    record = get_project(project_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return record


@app.post("/api/projects/{project_id}/engineering-plan")
def engineering_plan(project_id: str, payload: BriefRequest):
    record = get_project(project_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Project not found")
    screening = screen_brief(payload.brief)
    plan = create_engineering_plan(record["name"], payload.brief)
    return {"project_id": project_id, "engineering_plan": plan, "security_screen": screening}


@app.post("/api/projects/{project_id}/scaffold")
def scaffold(project_id: str, payload: BriefRequest):
    record = get_project(project_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Project not found")
    screening = screen_brief(payload.brief)
    if screening["status"] == "REVIEW_REQUIRED":
        raise HTTPException(status_code=409, detail={"message":"Brief flagged for human review; scaffold generation blocked.","security_screen":screening})
    scoped_record = {**record, "brief": payload.brief}
    plan = create_engineering_plan(record["name"], payload.brief)
    try:
        return scaffold_project(scoped_record, plan)
    except FileExistsError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc


@app.post("/api/projects/{project_id}/verify")
def verify(project_id: str):
    record = get_project(project_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return verify_workspace(project_id)
