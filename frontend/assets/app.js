const $ = (selector) => document.querySelector(selector);

async function api(path, options = {}) {
  const response = await fetch(path, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options
  });
  const body = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(body.detail || "Request failed");
  return body;
}

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, (char) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  })[char]);
}

async function loadHealth() {
  try {
    await api("/api/health");
    $("#api-status").textContent = "API CONNECTED";
  } catch {
    $("#api-status").textContent = "API OFFLINE";
  }
}

async function loadArchitecture() {
  try {
    const architecture = await api("/api/architecture");
    $("#division-grid").innerHTML = architecture.divisions.map((division) => `
      <article class="division-card">
        <b>${escapeHtml(division.id)}</b>
        <h3>${escapeHtml(division.name)}</h3>
        <small>${escapeHtml(division.status.replaceAll("_", " "))}</small>
      </article>`).join("");
  } catch (error) {
    $("#division-grid").innerHTML = `<p class="muted">${escapeHtml(error.message)}</p>`;
  }
}

async function loadProjects() {
  try {
    const data = await api("/api/projects");
    if (!data.projects.length) {
      $("#project-list").innerHTML = '<p class="muted">No projects yet. Your first project starts here.</p>';
      return;
    }
    $("#project-list").innerHTML = data.projects.slice().reverse().map((project) => `
      <article class="project-row">
        <div><strong>${escapeHtml(project.name)}</strong><small>${escapeHtml(project.created_at)}</small></div>
        <span class="badge">${escapeHtml(project.status)}</span>
      </article>`).join("");
  } catch (error) {
    $("#project-list").innerHTML = `<p class="muted">${escapeHtml(error.message)}</p>`;
  }
}

$("#project-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const button = $("#submit-button");
  const message = $("#form-message");
  const created = $("#created-project");
  button.disabled = true;
  button.textContent = "Creating…";
  message.textContent = "";
  created.classList.add("hidden");
  try {
    const project = await api("/api/projects", {
      method: "POST",
      body: JSON.stringify({
        name: $("#project-name").value,
        brief: $("#project-brief").value
      })
    });
    created.innerHTML = `<strong>Project created: ${escapeHtml(project.name)}</strong><p>Project ID: ${escapeHtml(project.id)}</p><p>Status: ${escapeHtml(project.status)}. No code has been executed and no deployment has been authorized.</p><a class="primary-button" href="/workspace?project=${encodeURIComponent(project.id)}">Open engineering workspace →</a>`;
    created.classList.remove("hidden");
    $("#project-form").reset();
    await loadProjects();
  } catch (error) {
    message.textContent = error.message;
  } finally {
    button.disabled = false;
    button.innerHTML = 'Create project <span>→</span>';
  }
});

$("#refresh-projects").addEventListener("click", loadProjects);
loadHealth();
loadArchitecture();
loadProjects();
