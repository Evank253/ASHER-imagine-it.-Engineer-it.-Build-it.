"""Local-first project record service. No project code is executed here."""
from __future__ import annotations

import json
import re
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PROJECTS_DIR = ROOT / "data" / "projects"
SAFE_ID = re.compile(r"^[a-f0-9]{32}$")


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def create_project(name: str, brief: str) -> dict[str, Any]:
    """Create a project record and proposed plan; does not build or deploy software."""
    PROJECTS_DIR.mkdir(parents=True, exist_ok=True)
    project_id = uuid.uuid4().hex
    record = {
        "id": project_id,
        "name": name.strip(),
        "brief": brief.strip(),
        "status": "PLANNED",
        "lifecycle": ["DISCOVER", "DESIGN", "BUILD", "TEST", "VERIFY", "HUMAN_RELEASE_DECISION"],
        "plan": [
            {"step": "Clarify requirements and constraints", "status": "PENDING"},
            {"step": "Propose architecture and implementation tasks", "status": "PENDING"},
            {"step": "Implement in an isolated workspace", "status": "PENDING"},
            {"step": "Run automated and independent checks", "status": "PENDING"},
            {"step": "Present evidence and wait for human release decision", "status": "PENDING"},
        ],
        "created_at": _utc_now(),
        "authority": {
            "code_execution_authorized": False,
            "external_connections_authorized": False,
            "deployment_authorized": False,
            "publication_authorized": False,
        },
        "notice": "A project brief is not authorization to execute code, access external systems, deploy, or publish.",
    }
    destination = PROJECTS_DIR / f"{project_id}.json"
    temporary = destination.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(record, indent=2), encoding="utf-8")
    temporary.replace(destination)
    return record


def list_projects() -> list[dict[str, Any]]:
    PROJECTS_DIR.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, Any]] = []
    for path in sorted(PROJECTS_DIR.glob("*.json")):
        if not SAFE_ID.fullmatch(path.stem):
            continue
        try:
            records.append(json.loads(path.read_text(encoding="utf-8")))
        except (OSError, json.JSONDecodeError):
            # A corrupt record is skipped, never silently rewritten.
            continue
    return records


def get_project(project_id: str) -> dict[str, Any] | None:
    if not SAFE_ID.fullmatch(project_id):
        return None
    path = PROJECTS_DIR / f"{project_id}.json"
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
