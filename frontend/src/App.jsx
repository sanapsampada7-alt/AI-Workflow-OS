import { useEffect, useState } from "react";
import "./index.css";

const API_BASE = "http://127.0.0.1:8010";

const stages = [
  "Intent",
  "Requirements",
  "Architecture",
  "Workflow",
  "Tasks",
  "Models",
  "Repositories",
  "Services",
  "APIs",
];

function App() {
  const [title, setTitle] = useState("");
  const [prompt, setPrompt] = useState("");
  const [project, setProject] = useState(null);
  const [projects, setProjects] = useState([]);
  const [stageStatus, setStageStatus] = useState({});
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("Ready");
  const [result, setResult] = useState(null);
  const [backendOnline, setBackendOnline] = useState(false);

  useEffect(() => {
    checkBackend();
    loadProjects();
  }, []);

  async function checkBackend() {
    try {
      const response = await fetch(`${API_BASE}/health`);
      setBackendOnline(response.ok);
    } catch {
      setBackendOnline(false);
    }
  }

  async function loadProjects() {
    try {
      const response = await fetch(`${API_BASE}/api/v1/projects/`);

      if (!response.ok) return;

      const data = await response.json();
      setProjects(Array.isArray(data) ? data : []);
    } catch {
      setProjects([]);
    }
  }

  async function createProject() {
    if (!title.trim() || !prompt.trim()) {
      setMessage("Enter both a project title and project description.");
      return;
    }

    setLoading(true);
    setMessage("Creating project...");
    setResult(null);

    try {
      const response = await fetch(`${API_BASE}/api/v1/projects/`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          title,
          prompt,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Project creation failed.");
      }

      setProject(data);

      setStageStatus(
        Object.fromEntries(stages.map((stage) => [stage, "pending"]))
      );

      setMessage("Project created successfully.");
      await loadProjects();
    } catch (error) {
      setMessage(error.message);
    } finally {
      setLoading(false);
    }
  }

  async function generatePipeline() {
    if (!project) {
      setMessage("Create a project first.");
      return;
    }

    setLoading(true);
    setMessage("AI agents are generating your project...");
    setResult(null);

    setStageStatus(
      Object.fromEntries(stages.map((stage) => [stage, "running"]))
    );

    try {
      const response = await fetch(
        `${API_BASE}/api/v1/projects/${project.id}/generate`,
        {
          method: "POST",
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Generation failed.");
      }

      setStageStatus(
        Object.fromEntries(stages.map((stage) => [stage, "complete"]))
      );

      setResult(data);
      setMessage("AI workflow generated successfully.");
    } catch (error) {
      setStageStatus(
        Object.fromEntries(stages.map((stage) => [stage, "error"]))
      );

      setMessage(error.message);
    } finally {
      setLoading(false);
    }
  }

  async function runAction(action, successMessage) {
    if (!project) {
      setMessage("Create a project first.");
      return;
    }

    setLoading(true);
    setMessage(`${action} in progress...`);

    try {
      const response = await fetch(
        `${API_BASE}/api/v1/projects/${project.id}/${action.toLowerCase()}`,
        {
          method: "POST",
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || `${action} failed.`);
      }

      setResult(data);
      setMessage(successMessage);
    } catch (error) {
      setMessage(error.message);
    } finally {
      setLoading(false);
    }
  }

  function loadProject(item) {
    setProject(item);
    setTitle(item.title || "");
    setPrompt(item.prompt || "");
    setResult(null);

    setStageStatus(
      Object.fromEntries(stages.map((stage) => [stage, "pending"]))
    );

    setMessage("Project loaded.");
  }

  function newProject() {
    setProject(null);
    setTitle("");
    setPrompt("");
    setResult(null);

    setStageStatus(
      Object.fromEntries(stages.map((stage) => [stage, "pending"]))
    );

    setMessage("Ready for a new project.");
  }

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-mark">AI</div>

          <div>
            <h1>Workflow OS</h1>
            <span>AI Software Factory</span>
          </div>
        </div>

        <button className="new-project-btn" onClick={newProject}>
          <span>＋</span>
          New Project
        </button>

        <div className="sidebar-section">
          <div className="section-label">WORKSPACE</div>

          <button className="nav-item active">
            <span>⌂</span>
            Dashboard
          </button>

          <button className="nav-item">
            <span>◈</span>
            AI Pipeline
          </button>

          <button className="nav-item">
            <span>▣</span>
            Generated Projects
          </button>
        </div>

        <div className="sidebar-section">
          <div className="section-label">RECENT PROJECTS</div>

          {projects.length === 0 ? (
            <div className="empty-sidebar">
              No projects yet
            </div>
          ) : (
            projects.slice(0, 5).map((item) => (
              <button
                key={item.id}
                className="project-link"
                onClick={() => loadProject(item)}
              >
                <span className="project-dot"></span>
                <span>{item.title}</span>
              </button>
            ))
          )}
        </div>

        <div className="sidebar-footer">
          <div
            className={`connection ${
              backendOnline ? "online" : "offline"
            }`}
          >
            <span></span>
            {backendOnline
              ? "Backend connected"
              : "Backend offline"}
          </div>

          <div className="version">
            AI Workflow OS v1.0
          </div>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <div className="eyebrow">
              AUTONOMOUS SOFTWARE GENERATION
            </div>

            <h2>
              Build software from natural language.
            </h2>

            <p>
              Describe what you want to build. AI Workflow OS
              decomposes the requirement into architecture,
              tasks, code artifacts and a runnable project.
            </p>
          </div>

          <div className="status-pill">
            <span></span>
            System Ready
          </div>
        </header>

        <section className="hero-grid">
          <div className="card prompt-card">
            <div className="card-heading">
              <div>
                <div className="card-kicker">
                  PROJECT INPUT
                </div>

                <h3>What should we build?</h3>
              </div>

              <div className="spark">✦</div>
            </div>

            <label>Project title</label>

            <input
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              placeholder="e.g. Modern Task Management Application"
            />

            <label>Project description</label>

            <textarea
              value={prompt}
              onChange={(e) => setPrompt(e.target.value)}
              placeholder="Describe the application, features, users and expected behaviour..."
              rows="7"
            />

            <div className="example-prompt">
              <span>Example</span>
              Build a modern task management application with
              projects, tasks, priorities, due dates and task
              status tracking.
            </div>

            <button
              className="primary-btn"
              onClick={createProject}
              disabled={loading}
            >
              {loading ? "Working..." : "Create Project"}
              <span>→</span>
            </button>
          </div>

          <div className="card overview-card">
            <div className="card-kicker">
              WORKFLOW OVERVIEW
            </div>

            <h3>
              From idea to runnable software
            </h3>

            <div className="overview-list">
              <div>
                <span className="overview-number">
                  01
                </span>

                <div>
                  <strong>Understand</strong>
                  <p>
                    Extract intent and requirements.
                  </p>
                </div>
              </div>

              <div>
                <span className="overview-number">
                  02
                </span>

                <div>
                  <strong>Design</strong>
                  <p>
                    Create architecture and implementation
                    workflow.
                  </p>
                </div>
              </div>

              <div>
                <span className="overview-number">
                  03
                </span>

                <div>
                  <strong>Generate</strong>
                  <p>
                    Produce models, repositories, services and
                    APIs.
                  </p>
                </div>
              </div>

              <div>
                <span className="overview-number">
                  04
                </span>

                <div>
                  <strong>Deliver</strong>
                  <p>
                    Build, validate and export the project.
                  </p>
                </div>
              </div>
            </div>
          </div>
        </section>

        <section className="card pipeline-card">
          <div className="pipeline-header">
            <div>
              <div className="card-kicker">
                AI EXECUTION PIPELINE
              </div>

              <h3>Agent orchestration</h3>
            </div>

            <button
              className="secondary-btn"
              onClick={generatePipeline}
              disabled={!project || loading}
            >
              {loading
                ? "Generating..."
                : "Run AI Pipeline"}

              <span>▶</span>
            </button>
          </div>

          <div className="pipeline">
            {stages.map((stage, index) => {
              const status =
                stageStatus[stage] || "pending";

              return (
                <div
                  className="stage-wrapper"
                  key={stage}
                >
                  <div className={`stage ${status}`}>
                    <div className="stage-icon">
                      {status === "complete"
                        ? "✓"
                        : status === "running"
                        ? "⋯"
                        : status === "error"
                        ? "!"
                        : index + 1}
                    </div>

                    <div>
                      <strong>{stage}</strong>

                      <span>
                        {status === "complete"
                          ? "Complete"
                          : status === "running"
                          ? "Running"
                          : status === "error"
                          ? "Failed"
                          : "Waiting"}
                      </span>
                    </div>
                  </div>

                  {index < stages.length - 1 && (
                    <div className="pipeline-line"></div>
                  )}
                </div>
              );
            })}
          </div>
        </section>

        <section className="bottom-grid">
          <div className="card actions-card">
            <div className="card-kicker">
              DELIVERY
            </div>

            <h3>Project lifecycle</h3>

            <p className="muted">
              Once the AI pipeline is generated, build and
              verify the resulting project before exporting it.
            </p>

            <div className="action-grid">
              <button
                onClick={() =>
                  runAction(
                    "Build",
                    "Project built successfully."
                  )
                }
                disabled={!project || loading}
              >
                <span>⚙</span>
                Build
              </button>

              <button
                onClick={() =>
                  runAction(
                    "Validate",
                    "Project validation completed."
                  )
                }
                disabled={!project || loading}
              >
                <span>✓</span>
                Validate
              </button>

              <button
                onClick={() =>
                  runAction(
                    "Export",
                    "Project exported successfully."
                  )
                }
                disabled={!project || loading}
              >
                <span>⇩</span>
                Export ZIP
              </button>
            </div>
          </div>

          <div className="card result-card">
            <div className="card-kicker">
              SYSTEM OUTPUT
            </div>

            <div className="message-box">
              <div className="message-indicator"></div>

              <div>
                <strong>{message}</strong>

                <p>
                  {project
                    ? `Active project: ${project.title}`
                    : "Create a project to begin."}
                </p>
              </div>
            </div>

            {result && (
              <div className="result-preview">
                <div className="result-title">
                  Latest response
                </div>

                {result.status && (
                  <div className="result-row">
                    <span>Status</span>
                    <strong>{result.status}</strong>
                  </div>
                )}

                {result.project_name && (
                  <div className="result-row">
                    <span>Project</span>
                    <strong>{result.project_name}</strong>
                  </div>
                )}

                {result.files_written !== undefined && (
                  <div className="result-row">
                    <span>Files generated</span>
                    <strong>{result.files_written}</strong>
                  </div>
                )}

                {result.valid !== undefined && (
                  <div className="result-row">
                    <span>Validation</span>
                    <strong>
                      {result.valid
                        ? "Valid"
                        : "Needs attention"}
                    </strong>
                  </div>
                )}

                {result.zip_path && (
                  <>
                    <div className="result-row">
                      <span>Export</span>
                      <strong>{result.zip_path}</strong>
                    </div>

                    <a
                      className="download-btn"
                      href={`${API_BASE}/downloads/${result.zip_path
                        .split(/[\\/]/)
                        .pop()}`}
                      download
                    >
                      ⇩ Download Generated ZIP
                    </a>
                  </>
                )}
              </div>
            )}
          </div>
        </section>
      </main>
    </div>
  );
}

export default App;