# Changelog

All notable changes to the **Fakex** project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [0.2.1] - 2026-11-18

### Added
- **Asynchronous Single Persona Generation (`AsyncFakex.generate_persona`):** Full API symmetry with synchronous engine, enabling non-blocking single persona generation with native photo downloading and optional circular avatar cropping (`DEF-05`).
- **Polymorphic Exporter Input Support:** `export_json()`, `export_csv()`, and `export_sqlite()` now seamlessly accept both single `Persona` instances and collections (`Sequence[Persona]`), auto-wrapping single objects to prevent model iteration crashes (`DEF-02`).
- **Authentic Country Resolution in Generic Locales:** Integrated `LOCALE_COUNTRY_MAP` ensuring standard Faker locales (`en_US`, `de_DE`, `fr_FR`, `ja_JP`, etc.) produce authentic country names matching their locale rather than random world countries (`DEF-04`).
- **Circular Avatar Controls in Desktop GUI:** Added `✂️ Circular Avatar (PNG)` checkbuttons to both Single Persona Studio (Tab 1) and Batch Seeding Studio (Tab 2) (`DEF-06`).
- **Interactive Batch Treeview Synchronization:** Implemented `_update_persona_ui()` on `FakexStudioApp` restoring row selection and double-click event handling, live-synchronizing the Tab 1 profile card, local photo thumbnail, and Tab 3 Raw JSON inspector (`DEF-01`).
- **Test State Teardown API:** Added `LocaleRegistry.unregister_provider()` allowing external extensions and unit tests to unregister test providers cleanly without polluting class state (`DEF-11`).

### Fixed
- **Random Seed Isolation in Custom Locales:** Custom locale providers (`BangladeshLocaleProvider`, `IndiaLocaleProvider`, `UKLocaleProvider`) now strictly use instance-bound pseudo-random generators (`self.rng`), eliminating global Python `random` pollution and guaranteeing 100% deterministic, repeatable persona outputs for identical seeds (`DEF-03`).
- **Windows SQLite File Handle Lock:** Wrapped database connections in `try...finally: conn.close()` in `sqlite_exporter.py` to prevent Windows `PermissionError: [WinError 32]` file access conflicts on unlinking or reopening (`DEF-02`).
- **GUI Quick Export Feedback:** Added user-facing warning dialogs (`messagebox.showwarning`) when export or clipboard actions are triggered prior to generating a persona (`DEF-07`).
- **Batch Photo Download Progress Bar:** Refactored GUI async photo downloading to execute in sub-batches, providing smooth, incremental progress bar updates and live count reporting instead of remaining frozen at 0% (`DEF-09`).
- **Batch Seeding Age Range Clamping:** Auto-swapped inverted min/max age inputs and clamped values to `[0, 120]` in GUI Tab 2 (`DEF-10`).
- **CLI Performance Optimization:** Forwarded `--crop-circle` directly into engine generators (`stream_personas` and `afx.generate_batch`), eliminating the redundant secondary disk re-reading loop (`DEF-08`).

### Removed
- **Unused Dependency:** Removed orphan `mimesis` optional dependency declaration from `pyproject.toml`, keeping packaging clean and lean (`DEF-12`).

---

## [0.2.0] - 2026-11-17

### Added
- **India Deep Regional Localization (`hi_IN`):** Authentic Hindi/Indian first names and surnames, 20 real administrative divisions across 15+ states with verified PIN codes, Indian mobile telecom series (`+91 98`, `+91 99`, `+91 80`, `+91 70`), and localized tech/FinTech bios (TCS, Infosys, Wipro, Razorpay, Swiggy, Flipkart).
- **United Kingdom Deep Localization (`en_GB`):** Authentic British names, 19 administrative divisions across England, Scotland, Wales, and Northern Ireland with alphanumeric postal codes (`SW1A 1AA`, `EC1A 1BB`, `EH1 1YZ`), British mobile numbers (`+44 7XXX XXXXXX`), and UK tech bios (Revolut, Monzo, Arm Holdings, DeepMind, Wise).
- **Circular Avatar Auto-Cropping Utility:** Built-in `crop_to_circle()` using Pillow with 2x supersampling antialiasing and alpha-channel masking to output transparent circular PNG avatars for web automation testing; added `--crop-circle` flag to `fakex generate` CLI.
- **Direct SQLite Database Exporter:** Zero-dependency `export_sqlite()` utilizing Python's built-in `sqlite3` to seed normalized `personas` tables with UUID primary keys and SQL indexes on `email` and `country`; added automatic `.db`, `.sqlite`, and `.sqlite3` detection in CLI `-o / --output`.

### Improved
- **Production Hardening Polish:** 11 forensic issues resolved across core engine, GUI thread resilience, and concurrency chunking.
- **Strict Zero-Warning Linter CI:** Fixed all 7 Ruff linter warnings across `src/` and `tests/`; enforced strict non-zero exit in `.github/workflows/ci.yml`.
- **Test Suite Expansion:** Expanded automated test suite from 5 baseline tests to 28 passing unit and edge-case tests.

---

## [0.1.0] - 2026-11-16

### Added
- **Core Dual Engines:** Synchronous `Fakex` class with generator streaming and asynchronous `AsyncFakex` class with HTTP connection pooling.
- **Strict Pydantic v2 Models:** `Persona`, `Address`, `Contact`, `ProfessionalBio`, and `PhotoDetails` with strict RFC email validation and integer age constraints.
- **Smart Cultural Localization:**
  - Specialized provider for Bangladesh (`bn_BD`) with authentic mobile operator prefixes (`017`, `013`, `018`, `019`, `014`, `015`), dual-script naming, and real divisional address mapping.
  - Standard fallback for 40+ international locales (`en_US`, `hi_IN`, `en_GB`, `de_DE`, `ja_JP`, etc.).
- **Ultra-HD Photo Pipeline:**
  - Curated 800x800 studio-quality portraits via Unsplash CDN with automatic fallback to Pravatar HD (800x800).
  - 1024x1024 studio AI-synthesized faces via `thispersondoesnotexist.com/random-person.jpeg`.
  - 512x512 crisp vector avatars via DiceBear API.
  - Magic-byte image verification (`is_valid_image`) for JPEG, PNG, WebP, and GIF to reject HTML error pages.
  - Returns absolute local file paths on disk for direct integration with Playwright and Selenium.
- **Fakex Studio Desktop GUI:**
  - Native desktop UI built with Tkinter, ttk, and Pillow (PIL).
  - Non-blocking threaded execution ensuring UI never freezes during network downloads.
  - Single Persona Studio with live thumbnail rendering, HD resolution/size badge, individual copy buttons, and 1-click full-HD system viewer launcher.
  - Batch Seeding Studio with live progress bar, interactive treeview table, and bulk CSV/JSON export.
  - Raw JSON Inspector with 1-click clipboard copy.
  - Windows double-click launcher: `tests/run_test_app.bat`.
- **Typer & Rich CLI:**
  - Terminal commands: `fakex generate`, `fakex gui`, `fakex locales`, and `fakex version`.
  - Rich ANSI tables and animated progress bars.
- **Native Exporters:** Built-in JSON and flat CSV serializers.
- **Documentation & Governance System:**
  - Project rules defined in `AGENTS.md`.
  - Development scratchpad in `notes/` (`dev_log.md`, `current_plan.md`, `MANIFEST.md`).
  - Technical knowledge base in `project/` (`codebase_deep_dive.md`, `architecture_overview.md`, `setup_and_internals.md`, `changelog_and_phases.md`).
  - Comprehensive user guides in `docs/` (`gui-user-guide.md`, `getting-started.md`, `python-api.md`, `cli.md`, `photo-providers.md`, `localization.md`, `automation-integrations.md`).

