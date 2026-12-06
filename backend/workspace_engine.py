"""Generate inert multi-file web starter projects without executing generated content."""
from __future__ import annotations
import hashlib, json, re
from pathlib import Path
from typing import Any
ROOT = Path(__file__).resolve().parents[1]
WORKSPACES = ROOT / "data" / "workspaces"
PROJECT_ID_PATTERN = re.compile(r"^[a-f0-9]{32}$")

def _escape_html(value: str) -> str:
    return (value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace(chr(34), "&quot;").replace(chr(39), "&#39;"))

def _website_template(project: dict[str, Any]) -> dict[str, str]:
    title = _escape_html(project["name"])
    description = _escape_html(project["brief"][:500])
    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{description}"><title>{title}</title>
<link rel="stylesheet" href="assets/styles.css"><script src="assets/app.js" defer></script></head>
<body><header class="site-header"><a class="brand" href="#">{title}</a><nav aria-label="Main navigation"><a href="#about">About</a><a href="#contact">Contact</a></nav></header>
<main><section class="hero"><p class="eyebrow">BUILT WITH ASHER</p><h1>{title}</h1><p class="intro">{description}</p><a class="button" href="#about">Explore the project</a></section>
<section id="about" class="content"><h2>A starting point for your idea</h2><p>This is a multi-file starter website. Replace this content with your product requirements and original material.</p>
<div class="status-card"><strong id="status">Your workspace is ready.</strong><button id="status-button" type="button">Try the interaction</button></div></section>
<section id="contact" class="content"><h2>Next steps</h2><p>Connect a contact form only after selecting and authorizing a backend and data-handling design.</p></section></main>
<footer>Generated starter · Not production-ready · Review before use</footer></body></html>"""
    css = """:root{font-family:Inter,system-ui,sans-serif;color:#f3f5f8;background:#10131b}*{box-sizing:border-box}body{margin:0;line-height:1.6}.site-header{height:70px;padding:0 max(6vw,22px);display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #30394a}.brand{font-weight:800;color:#b8f36b;text-decoration:none}.site-header nav{display:flex;gap:24px}.site-header nav a{color:#c8d0dc;text-decoration:none;font-size:13px}.hero{padding:100px max(10vw,24px);background:radial-gradient(ellipse at 80% 20%,#283b4e,transparent 45%)}.eyebrow{color:#b8f36b;font-size:11px;letter-spacing:.2em}.hero h1{font-size:clamp(42px,8vw,86px);line-height:1.02;letter-spacing:-.06em;max-width:900px}.intro{max-width:680px;color:#b8c2d0}.button,.status-card button{display:inline-block;background:#b8f36b;color:#10131b;padding:11px 16px;border-radius:5px;text-decoration:none;font-weight:750;border:0;cursor:pointer}.content{max-width:900px;margin:0 auto;padding:60px 24px}.content p{color:#aab4c2}.status-card{display:flex;align-items:center;justify-content:space-between;gap:20px;padding:20px;background:#1b2230;border:1px solid #354154;border-radius:9px}footer{padding:25px;text-align:center;border-top:1px solid #30394a;color:#8f9bab;font-size:11px}@media(max-width:600px){.hero{padding-top:65px;padding-bottom:65px}.status-card{align-items:flex-start;flex-direction:column}}"""
    js = """const statusText = document.querySelector("#status");
const statusButton = document.querySelector("#status-button");
if (statusButton && statusText) { statusButton.addEventListener("click", () => { statusText.textContent = "Interaction verified in this browser session."; }); }
"""
    return {"index.html": html, "assets/styles.css": css, "assets/app.js": js}

def scaffold_project(project: dict[str, Any], plan: dict[str, Any]) -> dict[str, Any]:
    project_id = project["id"]
    if not PROJECT_ID_PATTERN.fullmatch(project_id): raise ValueError("Invalid project identifier")
    base = WORKSPACES.resolve()
    destination = (base / project_id).resolve()
    if destination.parent != base: raise ValueError("Workspace path escaped its parent")
    if destination.exists(): raise FileExistsError("Workspace already exists; existing artifacts will not be overwritten.")
    generated = _website_template(project)
    specification = {"project_id": project_id, "name": project["name"], "brief": project["brief"], "template": "responsive_static_website", "engineering_plan": plan, "status": "SCAFFOLDED_NOT_BUILT", "runtime_execution": False, "external_connections_authorized": False, "deployment_authorized": False, "publication_authorized": False}
    generated["project.json"] = json.dumps(specification, indent=2, ensure_ascii=False) + "\\n"
    generated["README.md"] = f"# {project[chr(110)+chr(97)+chr(109)+chr(101)]}\\n\\nASHER multi-file website starter.\\n\\nOpen index.html in a browser to preview. No backend, database, authentication, external integration, security certification, or deployment is included.\\n"
    destination.mkdir(parents=True, exist_ok=False)
    for relative, text in generated.items():
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        temporary = target.with_name(target.name + ".tmp")
        temporary.write_text(text, encoding="utf-8")
        temporary.replace(target)
    manifest = []
    for relative in sorted(generated):
        raw = (destination / relative).read_bytes()
        manifest.append({"path": relative, "size_bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})
    return {"project_id": project_id, "workspace_path": f"data/workspaces/{project_id}", "template": "responsive_static_website", "status": "SCAFFOLDED_NOT_BUILT", "artifacts": manifest, "files_written": len(manifest), "execution_performed": False, "deployment_authorized": False}
