# AGENTS.md — AI Agent Operating Instructions & Repository Rules

> **Target Repository:** `Fakex` (Open Source Python Mock Persona & Bio-Data Generator)  
> **Status:** Active & Mandatory for all AI Agents, Collaborators, and Automated Tools.

---

## 📌 1. Core Operating Directives

Every AI agent working on this codebase MUST strictly adhere to the documentation, logging, and development tracking rules defined below. No code modification, feature addition, refactoring, or bug fix may be concluded without satisfying these requirements.

---

## 📁 2. Three-Tier Documentation Architecture

The repository enforces three dedicated markdown folders, each serving a distinct, non-overlapping purpose:

```
15_Fakex/
├── notes/      <-- Development workspace: pre-planning, step-by-step logs, active implementation tracking
├── project/    <-- Internal technical archive: function-by-function breakdown, architecture, logic maps, internals
└── docs/       <-- User-facing documentation: A-Z guides, CLI/GUI manuals, API references, tutorials
```

---

## 📝 3. Rules for `notes/` (Development Time Tracking)

1. **Pre-Implementation Requirement:**
   - Before writing or changing any code, the agent MUST outline the plan, scope, and target files in `notes/` (e.g., `notes/current_plan.md`).
2. **Phase & Step Logging:**
   - Every phase, update, and bug fix MUST be recorded with timestamp, exact root cause, and step-by-step resolution in `notes/dev_log.md`.
3. **Strict Separation:**
   - `notes/` is reserved for development-time engineering scratchpads, meeting/prompt summaries, and step logs.
4. **Manifest Compliance:**
   - Any new file added to `notes/` MUST be immediately registered in `notes/MANIFEST.md`.

---

## 🏛️ 4. Rules for `project/` (Internal Codebase Knowledge Base)

1. **Exhaustive Technical Mapping:**
   - `project/` MUST document the entire inner anatomy ("নাড়ীভুঁড়ি ও খুঁটিনাটি") of the project.
   - For every single module, class, and function:
     - What does it do?
     - Why was this library/module chosen over alternatives?
     - Where does the specific business logic reside (exact file and line range)?
     - How is it initialized, configured, and tested?
2. **Immediate Synchronization:**
   - Whenever code is changed, added, or refactored, the agent MUST update `project/codebase_deep_dive.md` and `project/changelog_and_phases.md` in the same turn.
3. **No Guesswork / Exact Facts Only:**
   - Never speculate on how a module works. All documentation in `project/` must reflect the verified, executable code in `src/fakex/`.
4. **Manifest Compliance:**
   - Any new document added to `project/` MUST be indexed in `project/MANIFEST.md`.

---

## 📖 5. Rules for `docs/` (End-User & QA Guides)

1. **User-Facing A-Z Completeness:**
   - `docs/` is the official public reference manual for developers, QA engineers, and automation testers using Fakex.
   - Must cover all features, options, CLI flags, GUI controls, and code snippets from A to Z without omitting any step.
2. **Detailed GUI & Button Instructions:**
   - Every UI button, tab, dropdown, checkbox, and shortcut in the Tkinter app MUST have an explicit, step-by-step explanation in `docs/gui-user-guide.md`.
3. **Real and Reproducible:**
   - Code snippets and command examples must be fully tested, valid, and immediately runnable.
4. **Manifest Compliance:**
   - Every document in `docs/` MUST be cataloged in `docs/MANIFEST.md`.

---

## 📋 6. Mandatory Folder Structure Rules (`README.md` & `MANIFEST.md`)

Each of the three documentation folders (`notes/`, `project/`, and `docs/`) MUST contain:
1. **`README.md`**: Explains the exact purpose of the folder, why it exists, when to use it, and contributor instructions.
2. **`MANIFEST.md`**: Contains a structured catalog of all files and subfolders within that directory, describing their filename, purpose, phase/status, and last updated state.

---

## 🛑 7. Verification Checklist Before Completion

Before declaring any task or turn finished, verify:
- [ ] Was the work logged in `notes/dev_log.md`?
- [ ] Were technical changes updated in `project/codebase_deep_dive.md`?
- [ ] Were user guides updated in `docs/` if UI or CLI parameters changed?
- [ ] Are all `MANIFEST.md` files updated to reflect all current files?
- [ ] Did all unit tests pass (`pytest tests/`)?

