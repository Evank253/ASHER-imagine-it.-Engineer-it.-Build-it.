# ASHER-001
**Automated Superhuman Engineering Runtime**  
**Imagine it. Engineer it. Build it.**

> BUILD ANYTHING. VERIFY EVERYTHING. PUBLISH BY CHOICE.

ASHER is being developed as a universal engineering and application-building platform. This repository begins with a small, runnable HTML + JSON + Python foundation. The initial implementation is deliberately honest about its limits: it accepts a project brief, creates a persistent project record and a transparent starter plan, and exposes its architecture through an API. It does not yet generate production applications with autonomous AI agents, deploy projects, or authorize publication.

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

Open http://127.0.0.1:8000. API health: http://127.0.0.1:8000/api/health  
Interactive API docs: http://127.0.0.1:8000/docs

## Current foundation

- Responsive HTML/CSS/JavaScript builder interface.
- Python FastAPI backend serving the site and JSON APIs.
- JSON master architecture with the 17 primary divisions and governance boundaries.
- Persistent local project records under `data/projects/`.
- Input validation, safe project IDs, and atomic record writes.
- Tests for health, architecture, project creation, and invalid input.

## Governance boundary

Creating a project brief is not permission to execute arbitrary code, access external systems, operate infrastructure, or publish. Design, build, test, operate, and publish remain distinct stages. Ambiguous authority fails closed. Verification evidence and human authorization are separate.

## Status vocabulary

Planned, implemented, tested, independently verified, authorized, and ratified are distinct statuses. A feature must not be described as verified merely because it was implemented or passed a basic test.

## Project layout

- `frontend/` — browser interface.
- `backend/` — API and project-record service.
- `architecture/` — machine-readable platform architecture.
- `governance/` — foundational policy boundaries.
- `tests/` — automated tests.
- `data/projects/` — runtime project records (ignored by Git).

This is the initial engineering foundation, not a claim that the complete ASHER vision is already implemented.
