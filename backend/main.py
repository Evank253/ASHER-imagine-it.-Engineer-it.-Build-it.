"""ASHER-001 API and static web application."""
from __future__ import annotations

import json
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from backend.project_service import create_project, get_project, list_projects

ROOT = Path(__file__).resolve().parents[1]
ARCHITECTURE_FILE = ROOT / "architecture" / "master_architecture.json"
FRONTEND_DIR = ROOT / "frontend"

app = FastAPI(
    title="ASHER-001",
    description="Automated Superhuman Engineering Runtime — Imagine it. Engineer it. Build it.",
    version="0.1.0",
)
app.mount("/assets", StaticFiles(directory=FRONTEND_DIR / "assets"), name="assets")


class ProjectRequest(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    brief: str = Field(min_length=10, max_length=5000)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "ASHER-001 API", "version": "0.1.0"}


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
