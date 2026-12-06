# ASHER-001
**Automated Superhuman Engineering Runtime**  
**Imagine it. Engineer it. Build it.**

> BUILD ANYTHING. VERIFY EVERYTHING. PUBLISH BY CHOICE.

ASHER is being developed as a universal engineering and application-building platform. This repository contains the first runnable HTML + JSON + Python foundation and an early, deterministic engineering workspace.

## Run locally

Requires Python 3.10+.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.main:app --reload
```

Open the homepage at http://127.0.0.1:8000, the engineering workspace at http://127.0.0.1:8000/workspace, health at http://127.0.0.1:8000/api/health, and interactive API docs at http://127.0.0.1:8000/docs.

Run automated tests with:

```bash
pytest -q
```

## Implemented foundation

- Responsive HTML/CSS/JavaScript homepage and engineering workspace.
- Python FastAPI backend serving the UI and JSON APIs.
- JSON master architecture containing the 17 primary divisions and governance boundaries.
- Persistent local project records under `data/projects/`.
- Deterministic keyword-based requirements decomposition and proposed specialist roles.
- Small phrase-based project-brief preflight that flags a limited set of obvious risk phrases.
- Per-project starter workspace generation: HTML, JSON specification, and README.
- SHA-256 fingerprints and structural presence checks for generated starter files.
- Automated tests for API routes, project creation, preflight blocking, scaffold creation, and structural checks.

## Current limitations

- The planner is deterministic keyword matching, not a language model or autonomous multi-agent system.
- The phrase scanner is not a comprehensive security analyzer, malware scanner, or guarantee of safety.
- Generated HTML is a static starter artifact, not a complete application.
- Generated code is not executed. External accounts and services are not accessed.
- Structural verification does not establish functional correctness, security, performance, or release readiness.
- There is no authentication, multi-user isolation, billing, credit ledger, cloud persistence, or deployment pipeline yet.
- No production deployment or publication has been authorized.

## Governance boundary

Creating a project brief is not permission to execute arbitrary code, access external systems, operate infrastructure, or publish. Design, build, test, operate, and publish remain distinct stages. Ambiguous authority fails closed. Verification evidence and human authorization are separate.

## Status vocabulary

Planned, implemented, tested, independently verified, authorized, and ratified are distinct statuses. A feature must not be described as verified merely because it was implemented or passed a basic test.

## Project layout

- `frontend/` — browser interface.
- `backend/` — API, deterministic planner, preflight, workspace generation, and structural verification.
- `architecture/` — machine-readable platform architecture.
- `governance/` — foundational policy boundaries.
- `tests/` — automated tests.
- `data/projects/` — runtime project records (ignored by Git).
- `data/workspaces/` — generated local project workspaces (ignored by Git).

This is an incremental engineering foundation, not a claim that the complete ASHER vision is already implemented.
