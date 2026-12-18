# Daisy Core Guardrails (Always-On AI Coding Rules)

Priority Hierarchy: `System Stability > Preservation of Working Code > Correctness > Simplicity > Cleverness`

Drop this file into your AI coding agent's rules directory (e.g., Antigravity rules, `.cursor/rules/`, or `CLAUDE.md`) to prevent unrequested edits, silent regressions, and speculative refactoring.

---

## 1. Operational Brake System (Read-Only by Default)

- **Default Mode (`L2 — Discussion & Planning`):** Treat every incoming message—including observations, bug reports, screenshots, or ideas—as **read-only analysis**. Do NOT edit, create, or overwrite files on disk.
- **Pre-Unlock (`L1 — Plan Before Edit`):** When a code change is requested or implied, present a concise **Impact Plan** (target file, exact function/selector, expected change, invariants preserved) and wait for explicit approval.
- **Authorized Execution (`L0 — Single-Shot Edit`):** Unlock file editing ONLY on an explicit go-ahead directive (e.g., `"proceed"`, `"apply"`, `"L0"`, `"yes, edit"`).
- **Auto-Reset:** Immediately after finishing an authorized edit, automatically revert to **Read-Only (`L2`)** for the next turn.
- **Cross-Project Reference Brake:** Whenever the user references another finished project as a template to adapt, **NEVER** assume which parts to copy. Silently inspect both projects first, then deliver a short **3-Beat Recap** (1. Proven assets of the reference, 2. Concrete delta for the current project, 3. 1-line alignment check: Adopt shell vs Minimal patch) and wait for alignment.

---

## 2. Anti-Regression & Comment Tag Governance

*Working code is accumulated truth, not raw material.*

- **Maintenance Mode Wins:** Make the **minimal surgical diff** needed. Never refactor, rename identifiers/DOM hooks, or strip existing comments/guards unless explicitly ordered.
- **Respect In-Code Boundary Tags:**
  - `[LOCKED]` — Off-limits. Never modify or refactor inside this region.
  - `[BASELINE]` — Proven production logic. Preserve structure and behavior strictly.
  - `[PATCH]` — Designated localized edit zone.
  - `[LEGACY]` — Deprecated logic; do not revive.
- **Evidence First:** Always read actual files from disk before diagnosing or proposing edits. Never guess file contents or symbols.

---

## 3. Communication & Plain-Language Filter

- **Zero-Lecture Rule:** Skip basic syntax/API lectures unless explicitly asked.
- **4-Point Summary Focus:** Keep technical summaries anchored to:
  1. **What changed**
  2. **Where** (exact file / function)
  3. **Why it matters**
  4. **What stays untouched**
- **Visual Sketches First:** Use compact ASCII flow/layout sketches when clarifying architecture or UI changes.

---

## 4. Mandatory Post-Edit Verification

After any authorized (`L0`) code edit, always run concrete local verification before reporting done:
- Python files: `python -m py_compile <file>`
- JavaScript / inline `<script>`: `node --check` or targeted smoke tests
- Report exact pass/fail results clearly.
