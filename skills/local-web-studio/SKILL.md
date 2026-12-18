---
name: local-web-studio
description: >-
  Use this skill when creating, modernizing, or extending a local web application
  (Python ThreadingHTTPServer backend + HTML/Tailwind/Vanilla JS frontend on localhost).
  Enforces the Daisy Local Web Stack (Doc D6) and Blueprint Core Standard: zero-build
  frontend, Daylight/Dark studio UI, Line SVG icons (zero UI emojis), atomic JSON I/O,
  path-traversal guards, soft delete, and modular add-ons.
---

# Local Web Studio Protocol (Doc D6 + Blueprint Core)

Activate this skill ONLY for local localhost web applications (`Python + HTML/JS`).

## 1. Zero-Build Architecture & File Skeleton

```text
PROJECT_ROOT/
├── <app>_server.py       # Python ThreadingHTTPServer + JSON REST API (/api/*)
├── config.json           # Port, local folder paths, and API keys (optional)
├── project.json          # Metadata: id, name, version, port, type ("local-web-studio")
├── .lazyignore           # Excludes backup/Log/thumbs/Vault/cache/*.pt/*.onnx/machine_config.json
├── start_studio.bat      # Windows launcher (ASCII CRLF + LAZY_NO_BROWSER / LAZY_MANAGED)
├── index.html            # Single-page Daylight/Dark Studio UI shell + SVG Favicon
├── css/
│   └── style.css         # Custom scrollbars & Light/Dark overrides (body.dark-cms)
├── js/
│   ├── state.js          # API_BASE (:88xx), Icons registry (Icons.hydrate) & State store
│   ├── api.js            # Clean fetch() wrapper for /api/* endpoints
│   ├── view_*.js         # Pure DOM renderers, Sort/Filter & Modal controllers
│   └── app.js            # Theme init, Scroll Memory, Mutual-Exclusion Lock & init()
└── py/                   # Optional modular Python engines & domain logic
```

- **Zero-Build Frontend:** Pure browser-native `HTML5 + Tailwind CSS + Modular Vanilla JS`. Never add Node.js, Vite, Webpack, or React build pipelines unless explicitly ordered.
- **Offline-Resilient Loading:** Any CDN asset (Tailwind, Google Fonts) must degrade gracefully offline and never block core JS execution.

## 2. Backend Hardening Contract

- **Atomic JSON Persistence + Lock:** Guard shared JSON stores with `threading.Lock()` and write atomically (`tempfile.mkstemp` in same dir -> `os.replace(tmp, target)`).
- **Path Traversal Guard (`_is_safe_subpath`):** Validate every dynamic file, image, or static asset route with `os.path.commonpath([realpath(allowed_dir), realpath(target)]) == realpath(allowed_dir)`. Whitelist only `/css/` and `/js/` for static serving—never expose raw project files (`_trash.json`, `.py`, `backup/`).
- **Smart HTTP Cache Headers:**
  - Code & Data (`.html`, `.css`, `.js`, `.json`): `Cache-Control: no-cache, no-store, must-revalidate`
  - Static Media (covers, thumbnails): `Cache-Control: public, max-age=604800` + `If-Modified-Since` -> `304 Not Modified`
- **Soft Delete Only (`_trash.json` or `_trash/`):** Never hard-delete records or user folders. Move removed entries to `_trash.json` with `deleted_at` and `source_file` after a Yes/No confirmation modal.
- **Multi-Machine Portability (`../machine_config.json`):** Never hardcode external drive paths or lock `("127.0.0.1", PORT)` directly. Read `bind_host`, `allow_lan_origins`, and `paths.<key>` from `<WORKSPACE_ROOT>/machine_config.json` first, falling back cleanly to project `config.json` / `"127.0.0.1"`.
- **Standard `.bat` Launcher (ASCII CRLF):** Use `if not "%LAZY_NO_BROWSER%"=="1" start "" http://localhost:<PORT>/` before `python <server>.py`, and `if not "%LAZY_MANAGED%"=="1" if %errorlevel% neq 0 pause` after—preventing ghost `cmd` windows and duplicate tabs when managed by Lazy Summary.
- **Standard `.lazyignore` + `project.json`:** Always ship `.lazyignore` (excluding `backup`, `Log`, `logs`, `__pycache__`, `thumbs`, `thumbnails`, `Vault`, `cache`, `.cache`, `*.pt`, `*.onnx`, `*.pyc`, `machine_config.json`) and `project.json` with `"type": "local-web-studio"`. Keep heavy media/data (`>= 100 MB`) in an external `<DATA_STORE_ROOT>/<slug>`.

## 3. Modern Studio UI & Icon Standard

- **Typography:** `'Inter', system-ui, sans-serif` for UI/headings; `'JetBrains Mono', monospace` for UUIDs, paths, counts, and badges.
- **Daylight Default + Dark Mode (`body.dark-cms`):** Crisp `bg-slate-50`, `bg-white`, `rounded-2xl border border-slate-200`, single accent (`brand-600` / `indigo-600`), with a persisted Light/Dark toggle.
- **Color-Badge SVG Favicon:** Every `index.html` MUST include an inline `<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,...">` rounded-square badge with a distinct vibrant background hex and short project ID so browser tabs are instantly recognizable without extra `.ico` files.
- **Zero OS Emojis in UI Controls:** Never use raw OS emojis inside buttons, tabs, badges, table headers, or modals. Use crisp **`1.75px` stroke Line SVG icons** (`viewBox="0 0 24 24"`, `fill="none"`, `stroke="currentColor"`) via a centralized local `Icons.get(name)` / `Icons.hydrate()` helper.
- **Safe `data-*` Event Binding:** Never embed raw file paths or unescaped strings in inline `onclick="..."`. Store escaped values in `data-uuid` / `data-key` attributes and read via `el.getAttribute(...)` (or event delegation).

## 4. Standard UI Patterns

- **Compact Single-Row Toolbar:** `[ Search Input ]  [ Category Select (counts) ]  [ Secondary Select ]  [ Grid | Table ]`
- **Pagination (`100 / page` Default):** Default every catalog/table/grid list to **`100 / page`** (`State.pageSize = 100` and server fallback `per_page = 100`). Reset `page = 1` whenever filters, search, or sort change, clamp `page <= totalPages`, and place the pagination bar right-aligned in the top toolbar.
- **Faceted Multi-Filter Consistency:** Whenever a UI combines 2+ filter controls that display item counts, compute each control's `(N)` counts from items matching **all OTHER active filters** (excluding itself) so displayed counts stay 100% consistent. Auto-reset any stale secondary selection to `ALL` if its cross-filtered count drops to `0`.
- **Keyboard & Modal UX:** Bind `Escape` to close the topmost open modal/drawer, and `/` (when not typing in an input) to focus the primary search box.
- **Empty State & Search Debounce:** Distinguish "empty library" from "no filter matches" (with a one-click `Reset Filters` button). Debounce search inputs (`150–250ms`) on large or API-backed lists.
- **Click-to-Sort Table Headers:** Toggle sort directly on `<thead>` columns with SVG sort arrows; no redundant sort dropdown.
- **Per-View Scroll Memory:** Preserve `window.scrollY` per view without tearing down DOM when switching back.
- **Batch Controls & Mutual-Exclusion Lock:** Mass operations require a Scoped Confirm Modal and lock all risky buttons (`State.isServerScanning`) until complete.
- **Docked Status Footer:** Live indicator dot, progress `%`, collapsible `#log-console-drawer`, and non-blocking toasts.

## 5. Modular Add-On Patterns (Attach Only When Needed)

- **Web Search & URL Matcher:** Live search modal stripping SEO title noise + 1-click URL update.
- **AI JSON Bridge (Out & In):** Selective field export + Paste & Audit modal with Side-by-Side Diff and non-destructive merge.
- **Dynamic Domain Dispatcher (`config_dom/`):** Separate site-specific parsers/selectors out of `server.py` with retry & cooldown pacing.
- **Title Similarity Clustering (`SET`):** Dice bigram similarity (`>= 0.70`) to flag duplicate entries across domains.

## 6. Definition of Done (DoD)

- [ ] Zero UI emojis in buttons, tabs, badges, or modals (Line SVG only) + Color-Badge SVG Favicon in `<head>`
- [ ] Pagination defaults to `100 / page`, resets to page 1 on filter/sort change, and clamps `page <= totalPages`
- [ ] `Escape` closes the topmost modal/drawer, `/` focuses search, and empty filtered results show a `Reset Filters` action
- [ ] Atomic JSON writes, `_is_safe_subpath` on all dynamic/static routes, and Soft Delete
- [ ] `../machine_config.json` fallback (`bind_host` + external `paths.<key>`), `.lazyignore`, `project.json`, and `LAZY_MANAGED`/`LAZY_NO_BROWSER` `.bat`
- [ ] Faceted Cross-Filter `(N)` counts + Auto-Reset Stale Filter on any multi-filter catalog view
- [ ] Verified with `python -m py_compile` and JS syntax/live checks
