# Project Knowledge Base (`project/`)

> **Repository:** Fakex — The Ultimate Mock Persona & Bio-Data Generator  
> **Status:** Tracked in Git • Internal Developer & Architecture Archive

---

## 🎯 Purpose & Scope

The `project/` directory is the permanent internal technical repository for **Fakex**. Unlike `docs/` (which is written for external consumers and end users) and `notes/` (which contains temporary engineering scratchpads), `project/` contains the exhaustive technical blueprint, architectural deep-dive, and structural documentation of the entire codebase ("প্রজেক্টের সকল নাড়ীভুঁড়ি ও খুঁটিনাটি").

---

## 📚 What This Directory Documents

Every developer or AI agent working on this codebase must find the answers to:
- **Which file does what?** Detailed breakdown of every source file in `src/fakex/`.
- **Which function does what?** Complete function signature, input types, return values, and operational responsibility.
- **Where is each piece of business logic located?** Line numbers and module paths for localization, birthdate calculation, photo downloads, magic byte checking, GUI thread dispatching, and CLI options.
- **Why was each third-party module chosen?** Explicit technical justification for `Faker`, `Pydantic v2`, `HTTPX`, `Typer`, `Rich`, `Pillow`, and `Tkinter`.
- **How is the environment set up and packaged?** Step-by-step setup, packaging mechanics via Hatchling, and testing harnesses.

---

## 📑 File Navigation

Consult [MANIFEST.md](MANIFEST.md) for the active index of all files in this directory.

- [MANIFEST.md](MANIFEST.md): Inventory of all files, subcomponents, and their statuses.
- [codebase_deep_dive.md](codebase_deep_dive.md): Exhaustive file-by-file and function-by-function reference.
- [architecture_overview.md](architecture_overview.md): System architecture, dependency rationale, thread models, and data flows.
- [setup_and_internals.md](setup_and_internals.md): Packaging, editable installs, Hatchling build backend, and testing harnesses.
- [changelog_and_phases.md](changelog_and_phases.md): Detailed phase log of every architectural evolution.

---

## 🔒 Mandatory Agent Maintenance Rule

As specified in [AGENTS.md](../AGENTS.md):
- Whenever a function, file, or business logic is added, modified, or refactored, the corresponding entry in `codebase_deep_dive.md` and `changelog_and_phases.md` MUST be updated immediately.
- [MANIFEST.md](MANIFEST.md) must always reflect 100% of the documents stored in this directory.

