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
│   └── protocols/                    # Original deep-dive protocols (D1–D6, preserved with bilingual/Thai examples)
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

I didn't start as a software engineer—I started a year ago just trying to stop an AI chatbot from breaking my single-file Python scripts (and slipping into the wrong Thai pronouns). That 1-year rabbit hole turned into a 3-stage brake system (`L2 → L1 → L0`), a zero-build Local Web Studio blueprint, and `lazy_summary` (which I accidentally built because I had never used GitHub before).

After building ~15 local web studios and ~20 Chrome extensions with this workflow, I cleaned up all my personal paths and open-sourced the core workbench so other indie builders and AI-assisted makers can use it out of the box.

> **Language Note:** `rules/` and `skills/` are international English plug-and-play files ready for any AI coding agent. The deeper reference specs inside `docs/protocols/D1–D6` are preserved as the original bilingual source documents (including a few Thai prompt/comment examples from real-world use).

---

## Built With This Workbench

These free Chrome extensions were built and maintained using the same guardrails and workflow:

- **[HighText — Text Highlighting Tool](https://chromewebstore.google.com/detail/hightext-%E2%80%94-text-highlight/fgpempfobadgichapeldkdefbijamadh)** — Color-code quotes and text patterns on dark-mode sites and AI chats.
- **[Gem Vault for Gemini](https://chromewebstore.google.com/detail/gem-vault-for-gemini/eilopfilplfdgppdjpdedgjaaabkcpmc)** — Save and reuse custom prompt + file templates right next to the Gemini input box.
- **Prompt Tracker for Gemini** — 0-permission prompt navigator for long Gemini conversations.

---

## License

[MIT](./LICENSE) — Free to use, fork, modify, and share.
