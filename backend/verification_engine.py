"""Structural integrity checks for ASHER-generated starter workspaces."""
from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from backend.workspace_engine import WORKSPACES

REQUIRED = {"index.html","project.json","README.md"}

def verify_workspace(project_id: str) -> dict[str, Any]:
    directory = WORKSPACES / project_id
    if not directory.is_dir():
        return {"status":"NOT_MEASURED","checks":[],"reason":"Workspace does not exist."}
    present = {path.name for path in directory.iterdir() if path.is_file() and not path.is_symlink()}
    missing = sorted(REQUIRED - present)
    files = []
    for name in sorted(present):
        path = directory / name
        raw = path.read_bytes()
        files.append({"path":name,"size_bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest()})
    passed = not missing and len(files) == len(REQUIRED)
    return {
        "status":"PASS_STRUCTURAL_ONLY" if passed else "FAIL",
        "checks":[
            {"name":"required_starter_files_present","result":"PASS" if not missing else "FAIL","missing":missing},
            {"name":"no_unexpected_top_level_files","result":"PASS" if len(files)==len(REQUIRED) else "FAIL"},
            {"name":"sha256_fingerprints_generated","result":"PASS" if len(files)==len(REQUIRED) else "FAIL"}
        ],
        "files":files,
        "scope":"Filesystem presence and content fingerprinting only. No runtime, functional, security, dependency, accessibility, or independent review tests were performed.",
        "release_readiness":"NOT_ESTABLISHED",
        "publication_authorized":False
    }
