"""Deterministic first-pass requirements decomposition; no model calls or code execution."""
from __future__ import annotations

import re
from typing import Any

SPECIALISTS = [
    {"id":"REQUIREMENTS","role":"Requirements analyst","responsibility":"Extract the goal, users, constraints, and acceptance criteria."},
    {"id":"ARCHITECTURE","role":"Solution architect","responsibility":"Propose frontend, backend, data, and integration boundaries."},
    {"id":"SECURITY","role":"Security reviewer","responsibility":"Identify trust boundaries, sensitive data, and risky capabilities."},
    {"id":"QUALITY","role":"Verification planner","responsibility":"Define observable tests and release evidence."},
]

KEYWORDS = {
    "website": ["website","web site","landing page","portfolio"],
    "commerce": ["store","shop","checkout","payment","e-commerce","ecommerce"],
    "accounts": ["login","sign in","account","user","authentication"],
    "data": ["database","inventory","records","data","dashboard"],
    "api": ["api","integration","webhook","connect"],
    "game": ["game","multiplayer","level","player"],
    "3d": ["3d","spatial","scene","render","model"],
    "media": ["audio","video","cinematic","music"],
}

def create_engineering_plan(name: str, brief: str) -> dict[str, Any]:
    text = brief.lower()
    detected = [key for key, terms in KEYWORDS.items() if any(term in text for term in terms)]
    if not detected:
        detected = ["general_software"]
    tasks = [
        {"id":"REQ-001","title":"Clarify requirements and acceptance criteria","owner":"REQUIREMENTS","status":"PROPOSED"},
        {"id":"ARC-001","title":"Draft system architecture and component boundaries","owner":"ARCHITECTURE","status":"PROPOSED"},
        {"id":"SEC-001","title":"Review trust boundaries, data handling, and threat surface","owner":"SECURITY","status":"PROPOSED"},
        {"id":"BUILD-001","title":"Create an isolated starter workspace","owner":"ENGINEERING","status":"PROPOSED"},
        {"id":"TEST-001","title":"Define and run scoped verification checks","owner":"QUALITY","status":"NOT_RUN"},
        {"id":"REL-001","title":"Present evidence for an explicit human release decision","owner":"HUMAN","status":"NOT_AUTHORIZED"},
    ]
    return {
        "project_name": name,
        "method": "DETERMINISTIC_KEYWORD_BASELINE",
        "detected_domains": detected,
        "specialist_roles": SPECIALISTS,
        "tasks": tasks,
        "assumptions": ["This first-pass planner uses transparent keyword matching, not an LLM or autonomous multi-agent execution."],
        "questions_for_owner": [
            "Who are the intended users and what are their roles?",
            "What must the first usable version do?",
            "Which data is sensitive or must remain local?",
            "What external services, if any, may eventually be connected?"
        ],
        "execution_authorized": False,
        "deployment_authorized": False,
        "publication_authorized": False
    }
