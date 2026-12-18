---
name: project-migration
description: >-
  Use this skill ONLY when the user explicitly asks to reorganize an existing
  project's folder structure, migrate hardcoded machine paths into config.json,
  or generate project.json and structural README.md. Stay dormant during normal coding.
---

# Project Structure & Migration Protocol (Doc D5)

Activate ONLY on explicit project-reorganization or path-migration requests. Never impose the 14-section migration report on regular coding or bug-fix turns.

## 1. Priority Order

1. Preserve existing functionality and runtime behavior
2. Preserve project identity and filesystem root (never rename the root folder)
3. Preserve existing operational workflows and active folder names (`store/`, `reader/`, `ai_exchange/`, etc.)
4. Establish predictable directory structure (never create empty/unused folders)
5. Repair all path references affected by file moves
6. Separate user-configurable external paths into `config/config.json`
7. Execute the smallest safe structural change (no unrelated refactoring)
8. Never delete or overwrite `BACKUP`, `ARCHIVE`, duplicate, or `UNKNOWN` files (flag as `REVIEW REQUIRED`)

## 2. Root Identity & Reference Layout

Keep three identifiers distinct inside `project.json`:
- `Root folder name`: Filesystem identity (untouched)
- `project_id`: Stable machine-readable ID
- `name`: Human-readable display name

Reference layout (create only directories actually used):
```text
PROJECT/
├── project.json       # High-level Identity + Path Contract
├── README.md          # Architecture, workflow & configuration guide
├── src/               # General source code
├── config/            # User-configurable settings (config.json)
├── data/              # Project-owned working data
├── output/            # Generated outputs
└── logs/              # Runtime/debug/patch logs
```

## 3. Path Classification & Migration Rules

Inspect actual code references (`open()`, `os.path`, `pathlib`, `<script>`, `fetch()`, `__file__`, `cwd`) and classify each path:

- **A. PROJECT-INTERNAL:** Derive dynamically from project root (`__file__`), never hardcoded drive letters.
- **B. USER-CONFIGURABLE EXTERNAL:** Migrate hardcoded external paths into `config/config.json`, update source code to load from config, and remove old machine-specific fallbacks from source code. Never move user libraries into `data/`.
- **C. FIXED SYSTEM / DEPENDENCY:** OS executables/installs may remain fixed unless config adds clear value.
- **D. GENERATED / RUNTIME:** Preserve dynamic cache/temp/report generation paths.
- **E. WORKING-DIRECTORY DEPENDENT:** Trace relative paths after moving scripts and anchor them to project root.
- **F. UNKNOWN / REVIEW:** Never guess; flag as `REVIEW REQUIRED`.

## 4. Domain Rules

- **Python:** Trace entry script, `__file__` depth, config loading, and `cwd` assumptions before moving any `.py` file.
- **AI Flag:** Set `"ai": true` in `project.json` ONLY if the software itself calls AI APIs/workflows.
- **Relocation Test:** Verify moving the root folder to another drive/path will not break internal paths.

## 5. Mandatory 14-Section Migration Report

Present migration plans in this exact order before executing any moves:

1. `1. PROJECT ANALYSIS`
2. `2. PROJECT TYPE` (`python` | `python_ai` | `local_web_studio` | `other`)
3. `3. CURRENT STRUCTURE`
4. `4. PROPOSED STRUCTURE`
5. `5. FILE MIGRATION MAP` (`OLD PATH -> NEW PATH -> REASON`)
6. `6. PATH REFERENCES TO UPDATE` (`FILE`, `OLD CODE / PATH`, `NEW CODE / PATH`, `REASON`)
7. `7. EXTERNAL PATHS` (`PATH`, `CATEGORY`, `CURRENT ROLE`, `ACTION`, `REASON`)
8. `8. CONFIGURATION MIGRATION` (`CONFIG FILE`, `MIGRATED VALUES`, `SOURCE CODE CHANGES`, `DEFAULT VALUES PRESERVED`, `SOURCE OF TRUTH`)
9. `9. PATH VERIFICATION` (`CHECK`, `RESULT`, `NOTES`)
10. `10. OPERATIONAL IMPACT`
11. `11. REVIEW REQUIRED`
12. `12. IMPORTANT ENTRY POINTS`
13. `13. project.json`
14. `14. README.md`
