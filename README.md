# Daisy Workbench

A **local-first, zero-build open-source toolkit** for indie developers and AI-assisted builders who want to ship real desktop/localhost web apps without AI agents breaking working code.

---

## What's Inside

```text
daisy-workbench/
├── rules/
│   └── daisy-core-guardrails.md      # L2 -> L1 -> L0 brake system, [LOCKED]/[BASELINE] tags, verification gate
├── skills/
│   ├── local-web-studio/SKILL.md     # Plug-and-play AI skill for zero-build Python + HTML/JS local studios
│   └── project-migration/SKILL.md    # Safe folder reorganization & hardcoded-path migration skill
├── docs/
│   └── protocols/                    # Full architecture & execution protocols (D1–D6)
├── kits/
│   └── webstudio-kit/                # Blueprint docs + drop-in templates (server_base.py, icons.js, ui_core.js, CSS)
└── tools/
    └── lazy-summary/                 # Local web dashboard (Port 8800) to manage, backup, and audit multiple projects
```

---

## Why This Exists

When building software with AI coding agents, the biggest bottleneck is rarely generating new code—it's **keeping working code from silently regressing** while managing a growing workspace of local tools.

Daisy Workbench solves three problems out of the box:

1. **Stop AI Agents from Breaking Your Code (`rules/`):**
   - **Read-Only by Default (`L2`):** Every message is discussion/analysis first—no surprise file edits.
   - **Plan Before Edit (`L1`):** Require a concise Impact Plan before touching disk.
   - **Single-Shot Execution (`L0`):** Edit only on explicit approval, then auto-reset to Read-Only and run verification (`py_compile` / syntax checks).
   - **In-Code Boundary Tags:** Mark sensitive code with `[LOCKED]` or `[BASELINE]` so agents respect proven production logic.

2. **Ship Local Web Apps with Zero Build Tools (`kits/webstudio-kit/` & `skills/local-web-studio/`):**
   - Pure `Python ThreadingHTTPServer` + `HTML5 / Tailwind / Vanilla JS`—no Node, Vite, or Webpack setup required.
   - Hardened defaults: atomic JSON writes (`mkstemp` + `os.replace`), path-traversal protection (`_is_safe_subpath`), soft delete (`_trash.json`), Daylight/Dark mode, and `1.75px` Line SVG icons.

3. **Manage Multiple Local Projects from One Dashboard (`tools/lazy-summary/`):**
   - A standalone local dashboard (`http://localhost:8800`) to track project versions, create clean zip backups, generate changelogs, and start/stop local studio servers.

---

## Quick Start (3 Minutes)

### 1. Add the Guardrails & Skills to Your AI Agent
- Copy `rules/daisy-core-guardrails.md` into your agent's rules folder (e.g., Antigravity rules, `.cursor/rules/`, or append to `CLAUDE.md`).
- Copy `skills/local-web-studio/` and `skills/project-migration/` into your agent's `skills/` directory.

### 2. Run Lazy Summary Dashboard (Optional)
```bash
cd tools/lazy-summary
cp targets_profile.example.json targets_profile.json
cp gemini_config.example.json gemini_config.json
python server.py
```
Then open `http://localhost:8800` in your browser and add your local project folders from the UI.

> Note: `server.py` automatically resolves its own directory via `__file__`, so you can place `daisy-workbench` anywhere on Windows, macOS, or Linux without editing hardcoded paths.

### 3. Build a New Local Web Studio
Check [`kits/webstudio-kit/0.0_kit_index.md`](./kits/webstudio-kit/0.0_kit_index.md) for the decision tree and drop-in templates (`server_base.py`, `icons.js`, `ui_core.js`, `studio-core.css`).

---

## The Story Behind This Workbench

*(Author's note / 1-year indie builder story goes here!)*

---

## License

[MIT](./LICENSE) — Free to use, fork, modify, and share.
