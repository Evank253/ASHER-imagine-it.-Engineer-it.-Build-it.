"""Generate inert starter artifacts in a per-project directory; never execute generated content."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
WORKSPACES = ROOT / "data" / "workspaces"
PROJECT_ID_PATTERN = re.compile(r"^[a-f0-9]{32}$")

def _escape_html(value: str) -> str:
    return value.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace('"',"&quot;").replace("'","&#39;")

def scaffold_project(project: dict[str, Any], plan: dict[str, Any]) -> dict[str, Any]:
    project_id = project["id"]
    if not PROJECT_ID_PATTERN.fullmatch(project_id):
        raise ValueError("Invalid project identifier")
    destination = (WORKSPACES / project_id).resolve()
    if destination.parent != WORKSPACES.resolve():
        raise ValueError("Workspace path escaped its parent")
    if destination.exists():
        raise FileExistsError("Workspace already exists; existing artifacts will not be overwritten.")
    destination.mkdir(parents=True, exist_ok=False)
    title = _escape_html(project["name"])
    description = _escape_html(project["brief"][:500])
    html = f"""<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}</title>
<style>body{{font:16px system-ui;max-width:850px;margin:12vh auto;padding:24px;background:#10131b;color:#f3f5f8}}main{{border:1px solid #394354;border-radius:12px;padding:32px}}p{{color:#b7c1cf}}small{{color:#b8f36b}}</style></head>
<body><main><small>ASHER GENERATED STARTER · NOT PRODUCTION READY</small><h1>{title}</h1><p>{description}</p><p>This is a static starter artifact. No application logic, data service, authentication, or deployment has been configured.</p></main></body></html>
"""
    specification = {
        "project_id": project_id,
        "name": project["name"],
        "brief": project["brief"],
        "engineering_plan": plan,
        "status": "SCAFFOLDED_NOT_BUILT",
        "runtime_execution": False,
        "deployment_authorized": False
    }
    artifacts = {
        "index.html": html,
        "project.json": json.dumps(specification, indent=2, ensure_ascii=False) + "\n",
        "README.md": f"# {project['name']}\n\nASHER starter workspace.\n\nStatus: scaffolded only; generated files have not been executed, tested as an application, or deployed.\n"
    }
    for filename, content in artifacts.items():
        file_path = destination / filename
        temp_path = destination / (filename + ".tmp")
        temp_path.write_text(content, encoding="utf-8")
        temp_path.replace(file_path)
    manifest = []
    for filename in sorted(artifacts):
        raw = (destination / filename).read_bytes()
        manifest.append({"path":filename,"size_bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest()})
    return {"project_id":project_id,"workspace_path":f"data/workspaces/{project_id}","status":"SCAFFOLDED_NOT_BUILT","artifacts":manifest,"files_written":len(manifest),"execution_performed":False}
