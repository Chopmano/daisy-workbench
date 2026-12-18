# ON-DEMAND MODULE: DAISY — LOCAL WEB APP STACK PROTOCOL (DOC D6)

> **⚡ ACTIVATION GATE (DORMANT BY DEFAULT):**
> This module is **STRICTLY DORMANT** during standard maintenance turns (`Doc D1–D4`).
> **Trigger Condition:** Activate **Doc D6** *only* when creating, converting, or modernizing a **Local Web Application (Python Backend + HTML/JS Frontend)** (e.g., *"สร้าง Local Web App"*, *"แปลงเป็น Python + Web UI"*, *"รีโนเวตหน้าเว็บให้โมเดิร์น"*).
> **Scope Isolation:** Overrides Chrome Extension MV3 external-asset bans (`Doc D1 Layer 3.2`) *exclusively* for local localhost web servers (`http://localhost:<PORT>/`).

## 🌐 LAYER 1: ARCHITECTURE & DIRECTORY BLUEPRINT

Local Web Apps separate the Python HTTP/API server cleanly from modular static frontend files so both backend logic and UI views stay easy to maintain without build steps:

```text
PROJECT_ROOT/
├── server.py              # Local HTTP static server + REST JSON API (/api/*)
├── config.json            # Port, local folder paths, and API keys
├── index.html             # Single-page daylight/studio UI shell
├── css/                   # (Optional) Custom styles if beyond Tailwind utilities
├── js/
│   ├── state.js           # Centralized reactive state object (AppState)
│   ├── api.js             # Clean fetch() wrapper for /api/* endpoints
│   ├── view_*.js          # Pure DOM renderers & SVG icon helpers
│   └── app.js             # Event handlers, modal controllers & init()
└── py/                    # Modular Python storage, engines & domain logic
```

### Core Architectural Rules

1. **Zero-Build Frontend:** Keep the frontend 100% browser-native (`HTML5` + `Tailwind CSS` + `Modular Vanilla JS`). Never introduce Node.js, Vite, Webpack, or React build pipelines unless explicitly ordered.
2. **Backend-Frontend Separation:** Python handles filesystem I/O, atomic JSON saves, and external API calls; JS handles state, rendering, and user interactions via `fetch('/api/...')`.
3. **Offline-Resilient Loading:** Any external CDN (Tailwind, Google Fonts, Lucide) must degrade gracefully if the local machine is offline—never block core JS execution on external network calls.

## 🎨 LAYER 2: MODERN VISUAL & TYPOGRAPHY STANDARDS

To prevent local tools from looking like dated 2010s admin panels, enforce a clean studio aesthetic by default:

1. **Typography Hierarchy:**
   * **UI & Headings:** `'Inter', system-ui, -apple-system, sans-serif`
   * **IDs, Paths, Counts & Technical Badges:** `'JetBrains Mono', ui-monospace, SFMono-Regular, monospace`
2. **Surface & Card Rhythm:**
   * **Daylight Studio Palette (Default):** Crisp `bg-slate-50` canvas, `bg-white` elevated cards (`rounded-2xl border border-slate-200 shadow-2xs`), and high-contrast `text-slate-900` typography with a single primary accent (`indigo-600` or `brand-600`).
   * **Visual Breathing Room:** Use consistent padding (`p-4` / `p-5`), subtle `1px` dividers (`border-slate-100`), and hover transitions (`transition duration-150`) instead of heavy borders or saturated backgrounds.

## 🔷 LAYER 3: CRISP LINE SVG ICONS ONLY (NO UI EMOJIS)

* **Strict Ban on OS Emojis in UI Controls:** Never use raw operating-system emojis (`➕`, `🔄`, `✏️`, `🗑️`, `👥`, `🏠`, `⚠️`, `🔍`) inside buttons, navigation tabs, card badges, status pills, or modal headers.
* **Standard Icon System:** Use crisp **`1.75px` stroke Line SVG icons** (Lucide / Heroicons style, `viewBox="0 0 24 24"`, `fill="none"`, `stroke="currentColor"`, `stroke-linecap="round"`, `stroke-linejoin="round"`).
* **Centralized Local Icon Helper (`Icons.get(name)`):**
  * Store reusable SVG strings in a lightweight local helper object inside `js/` (100% offline-safe, zero external requests, inherits text color automatically via `currentColor`).
  * Keep icon sizing uniform: `w-4 h-4` inside buttons/tabs, `w-3.5 h-3.5` inside compact badges, and `w-5 h-5` inside header logos.
* *(Exception: User-authored story content or domain data values inside JSON records remain untouched.)*

## 🗣️ LAYER 4: STRICT APP UI LANGUAGE SPLIT

1. **100% English Application UI:**
   * Every visible text string inside the web application—including navigation labels, tab titles, button text, input placeholders, empty-state messages, tooltips, status bar text, and browser dialogs (`window.alert`, `window.confirm`, `window.prompt`)—**MUST be written in clear, natural English**.
   * Never mix non-English UI labels or placeholder copy into HTML or JS string literals unless the user explicitly requests a localized interface.
2. **Consistent In-Code Comments (`Doc D3` Alignment):**
   * All developer comments (`//`, `/* */`, `<!-- -->`, `#`) inside `.py`, `.js`, and `.html` files **MUST stay consistent in the user's preferred language** (Thai in the original workflow) to preserve seamless explanation and boundary tracking (`[BASELINE]`, `[PATCH]`, `[LOCKED]`).

## ✅ LAYER 5: LOCAL WEB APP DEFINITION OF DONE (DoD)

Before delivering or signing off on any Local Web App UI:

- [ ] **Zero UI Emojis:** All buttons, tabs, badges, and alerts use crisp Line SVG icons instead of OS emojis.
- [ ] **100% English UI Copy:** Clean English in HTML text, placeholders, and JS `alert()`/`prompt()`/`confirm()` calls (unless localized UI is requested).
- [ ] **Consistent Code Comments:** All comments remain clear in the user's preferred language explaining structure and patches.
- [ ] **Modular & Offline-Safe:** Clean split between `server.py`, `index.html`, and `js/*.js` with graceful offline rendering.