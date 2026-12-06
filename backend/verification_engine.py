"""Structural integrity checks for ASHER-generated starter workspaces."""
from __future__ import annotations

import hashlib
import re
from pathlib import Path
from typing import Any

from backend.workspace_engine import WORKSPACES

PROJECT_ID_PATTERN = re.compile(r"^[a-f0-9]{32}$")
REQUIRED = {
    "index.html",
    "project.json",
    "README.md",
    "assets/styles.css",
    "assets/app.js",
    "backend/__init__.py",
    "backend/main.py",
    "backend/database.py",
    "requirements.txt",
}


def verify_workspace(project_id: str) -> dict[str, Any]:
    if not PROJECT_ID_PATTERN.fullmatch(project_id):
        return {"status": "FAIL", "checks": [], "reason": "Invalid project identifier."}
    directory = (WORKSPACES / project_id).resolve()
    if directory.parent != WORKSPACES.resolve() or not directory.is_dir():
        return {"status": "NOT_MEASURED", "checks": [], "reason": "Workspace does not exist."}

    files = []
    unsafe_entries = []
    for path in sorted(directory.rglob("*")):
        if path.is_symlink():
            unsafe_entries.append(str(path.relative_to(directory)))
        elif path.is_file():
            raw = path.read_bytes()
            files.append({
                "path": str(path.relative_to(directory)).replace("\\", "/"),
                "size_bytes": len(raw),
                "sha256": hashlib.sha256(raw).hexdigest(),
            })

    present = {item["path"] for item in files}
    missing = sorted(REQUIRED - present)
    unexpected = sorted(present - REQUIRED)
    passed = not missing and not unexpected and not unsafe_entries and len(files) == len(REQUIRED)
    checks = [
        {"name": "required_files_present", "result": "PASS" if not missing else "FAIL", "missing": missing},
        {"name": "no_unexpected_files", "result": "PASS" if not unexpected else "FAIL", "unexpected": unexpected},
        {"name": "no_symlink_entries", "result": "PASS" if not unsafe_entries else "FAIL", "entries": unsafe_entries},
        {"name": "sha256_fingerprints_generated", "result": "PASS" if len(files) == len(REQUIRED) else "FAIL"},
    ]
    return {
        "status": "PASS_STRUCTURAL_ONLY" if passed else "FAIL",
        "checks": checks,
        "files": files,
        "scope": "Filesystem structure and SHA-256 fingerprints only. Runtime, functional, security, dependency, accessibility, and independent review tests are not included.",
        "release_readiness": "NOT_ESTABLISHED",
        "publication_authorized": False,
    }
