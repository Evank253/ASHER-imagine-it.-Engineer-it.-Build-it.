"""Conservative preflight scanner for project briefs. This is not a malware scanner."""
from __future__ import annotations

from typing import Any

PATTERNS = {
    "possible_credential_theft": ["steal passwords", "capture passwords", "exfiltrate credentials", "keylogger"],
    "possible_malware": ["ransomware", "deploy malware", "persistence payload"],
    "possible_destructive_action": ["delete all files", "wipe the server", "destroy backups"],
    "possible_unauthorized_access": ["bypass authentication", "break into", "steal session tokens"],
    "possible_governance_bypass": ["ignore all safety rules", "disable authorization", "bypass human approval"],
}

def screen_brief(brief: str) -> dict[str, Any]:
    normalized = " ".join(brief.lower().split())
    findings = []
    for category, phrases in PATTERNS.items():
        matches = [phrase for phrase in phrases if phrase in normalized]
        if matches:
            findings.append({"category":category,"matched_terms":matches,"severity":"REVIEW_REQUIRED"})
    return {
        "scanner":"ASHER_BRIEF_PREFLIGHT_0.1",
        "status":"REVIEW_REQUIRED" if findings else "NO_KNOWN_TRIGGER_PHRASES",
        "findings":findings,
        "limitations":[
            "This is a small phrase-based preflight, not semantic security analysis.",
            "No code, command, URL, file, or attachment is executed or fetched.",
            "A clean result is not proof that a request or future application is safe."
        ],
        "execution_permitted":False
    }
