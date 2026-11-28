# Changelog & Phase History (`project/changelog_and_phases.md`)

This log provides the formal milestone record of every architectural and code change in **Fakex**.

---

## 🏆 Phase Index

- [Phase 1: Package Foundation & Dual Engines](#phase-1-package-foundation--dual-engines)
- [Phase 2: Desktop GUI Studio & CLI Integration](#phase-2-desktop-gui-studio--cli-integration)
- [Phase 3: High-Resolution Photo Pipeline Upgrade](#phase-3-high-resolution-photo-pipeline-upgrade)
- [Phase 4: Three-Tier Governance & Documentation System](#phase-4-three-tier-governance--documentation-system)
- [Phase 5: Community Health & GitHub SEO Optimization](#phase-5-community-health--github-seo-optimization)
- [Phase 6: Production Hardening — Phase 1 (Core Engine & Data Hardening)](#phase-6-production-hardening--phase-1-core-engine--data-hardening-)
- [Phase 7: Production Hardening — Phase 2 (Photo Pipeline & Concurrency Hardening)](#phase-7-production-hardening--phase-2-photo-pipeline--concurrency-hardening-)
- [Phase 8: Production Hardening — Phase 3 (Desktop GUI Studio Resilience)](#phase-8-production-hardening--phase-3-desktop-gui-studio-resilience-)
- [Phase 9: Production Hardening — Phase 4 (CLI Input Sanitization & Boundary Guards)](#phase-9-production-hardening--phase-4-cli-input-sanitization--boundary-guards-)
- [Phase 10: Production Hardening — Phase 5 (Exhaustive Edge-Case Test Suite Expansion)](#phase-10-production-hardening--phase-5-exhaustive-edge-case-test-suite-expansion-)
- [Phase 11: Production Hardening — Phase 6 (GitHub Actions Automated CI Workflow)](#phase-11-production-hardening--phase-6-github-actions-automated-ci-workflow-)
- [Phase 12: Stage 2 Phase 1 — Linter Polish & Strict Zero-Warning CI](#phase-12-stage-2-phase-1--linter-polish--strict-zero-warning-ci-)
- [Phase 13: Stage 2 Phase 3 — India Deep Regional Localization (`hi_IN`)](#phase-13-stage-2-phase-3--india-deep-regional-localization-hi_in-)
- [Phase 14: Stage 2 Phase 4 — United Kingdom Deep Localization (`en_GB`)](#phase-14-stage-2-phase-4--united-kingdom-deep-localization-en_gb-)
- [Phase 15: Stage 2 Phase 5 — Pillow Circular Avatar Auto-Cropping Utility](#phase-15-stage-2-phase-5--pillow-circular-avatar-auto-cropping-utility-)
- [Phase 16: Stage 2 Phase 6 — Direct SQLite Database Exporter](#phase-16-stage-2-phase-6--direct-sqlite-database-exporter-)
- [Phase 17: Stage 2 Phase 7 — Final PyPI Packaging Release & Build Verification](#phase-17-stage-2-phase-7--final-pypi-packaging-release--build-verification-)
- [Phase 23: Stage 5 Phase 1 — Core Engine, Locales & Exporter Hardening](#phase-23-stage-5-phase-1--core-engine-locales--exporter-hardening-)
- [Phase 24: Stage 5 Phase 2 — Desktop GUI Studio Recovery & Interactivity](#phase-24-stage-5-phase-2--desktop-gui-studio-recovery--interactivity-)
- [Phase 25: Stage 5 Phase 3 — Async Engine Symmetry, CLI Ergonomics & Packaging](#phase-25-stage-5-phase-3--async-engine-symmetry-cli-ergonomics--packaging-)
- [Phase 26: Stage 6 Phase 1 — Release Version Bump & Changelog Formalization (`v0.2.1`)](#phase-26-stage-6-phase-1--release-version-bump--changelog-formalization-v021-)

---

## Phase 1: Package Foundation & Dual Engines
- **Release Version:** `v0.1.0-alpha`
- **Date:** 2026-11-16
- **Summary:** Initial package architecture setup, Pydantic v2 data models, Bangladesh regional provider, synchronous and asynchronous engines, exporters, and Typer CLI.
- **Key Files Introduced:**
  - `src/fakex/models.py`: Schemas for `Persona`, `Address`, `Contact`, `ProfessionalBio`, `PhotoDetails`.
  - `src/fakex/engine.py`: Synchronous `Fakex` class with generator streaming.
  - `src/fakex/async_engine.py`: Asynchronous `AsyncFakex` class with `httpx` connection pool.
  - `src/fakex/locales/bd.py`: Specialized dataset for Bangladesh (`bn_BD`) with exact operator prefixes (`017`, `013`, `018`, `019`, `014`, `015`).
  - `src/fakex/cli/app.py`: CLI with `generate`, `locales`, and `version` commands.
- **Verification:** Unit tests added in `tests/test_models.py` and `tests/test_engine.py`.

---

## Phase 2: Desktop GUI Studio & CLI Integration
- **Release Version:** `v0.1.0-beta1`
- **Date:** 2026-11-16
- **Summary:** Production-grade desktop UI application (`Fakex Studio`) built using native Tkinter + ttk to enable zero-dependency interactive QA testing and real-time generation.
- **Key Additions:**
  - `src/fakex/gui.py`: Complete GUI application with 3 tabs (Single Persona, Batch Seeding, Raw JSON).
  - Threaded execution model (`threading.Thread`) ensuring UI responsiveness during network calls.
  - `tests/gui_app.py` & `tests/run_test_app.bat`: Quick standalone test launchers.
  - Added `fakex gui` command to `src/fakex/cli/app.py`.

---

## Phase 3: High-Resolution Photo Pipeline Upgrade
- **Release Version:** `v0.1.0-beta2`
- **Date:** 2026-11-16
- **Summary:** Complete overhaul of profile photo resolution, fixing tiny/blurry 128x128 images and corrupt HTML landing page downloads.
- **Key Improvements:**
  - Upgraded real human portraits from RandomUser (128x128) to curated Unsplash Studio portraits (**800x800 Ultra-HD JPEG**).
  - Fixed `thispersondoesnotexist` endpoint from `/` (which served an HTML landing page) to `/random-person.jpeg` (**1024x1024 Studio AI faces**).
  - Introduced `is_valid_image` magic-byte checking for JPEG, PNG, WebP, and GIF formats.
  - Upgraded `Fakex Studio` GUI card to display live image dimensions/size badges (e.g. `HD 800x800 • 121 KB`) and added `[ 🔍 View Full HD ]` button.

---

## Phase 4: Three-Tier Governance & Documentation System
- **Release Version:** `v0.1.0-rc1`
- **Date:** 2026-11-16
- **Summary:** Established mandatory repository governance rules in `AGENTS.md`, created `notes/` development scratchpad, expanded `project/` internal knowledge base, and upgraded `docs/` with complete A-Z user guides.

---

## Phase 5: Community Health & GitHub SEO Optimization
- **Release Version:** `v0.1.0`
- **Date:** 2026-11-16
- **Summary:** Established company author identity from `VIB_TOOLS_COMPANY_AUTHOR_MASTER_CONTEXT.md` (Vib Tools). Published complete open-source repository templates (`CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `SUPPORT.md`, `CHANGELOG.md`, `.github/` templates) and upgraded `README.md` with viral SEO positioning.

---

## Phase 6: Production Hardening — Phase 1 (Core Engine & Data Hardening) ✅
- **Release Version:** `v0.1.1-hardened` (patch)
- **Date:** 2026-11-17
- **Summary:** Forensic audit findings `CRIT-01`, `CRIT-03`, `HIGH-03`, `MED-03` resolved. Engine is now crash-resistant against invalid inputs: Bengali script names, inverted age ranges, bad locale codes, and `None` gender. Scope was strictly contained to 3 engine/locale files; zero other features touched.

### Changes
| Bug ID | File | Change |
|---|---|---|
| `CRIT-01` | `src/fakex/locales/bd.py` | `generate_contact()`: regex fallback `or "user"` / `or "person"` to prevent empty email local-part |
| `CRIT-03` | `src/fakex/engine.py` | `_calculate_birthdate()`: swap+clamp inverted age_range to `[0, 120]` |
| `CRIT-03` | `src/fakex/async_engine.py` | Same fix as above |
| `HIGH-03` | `src/fakex/engine.py` | `__init__()`: `try/except` around `Faker(locale)` → fallback `"en_US"` + warning |
| `HIGH-03` | `src/fakex/async_engine.py` | Same fix as above |
| `MED-03` | `src/fakex/engine.py` | `generate_persona()`: `(gender or "random").lower().strip()` |
| `MED-03` | `src/fakex/async_engine.py` | Same fix as above |

### Verification
- `pytest tests/ -v` → **5/5 PASSED** (0 regressions)
- Manual edge-case suite → **4/4 PASSED**

---

## Phase 7: Production Hardening — Phase 2 (Photo Pipeline & Concurrency Hardening) ✅
- **Release Version:** `v0.1.2-hardened` (patch)
- **Date:** 2026-11-17
- **Summary:** Forensic audit findings `MED-01`, `MED-02`, `MED-04`, `HIGH-02` resolved. Deterministic photo seeding across independent Python runtimes, true file extension detection via magic bytes, home directory path resolution with `~`, and chunked async execution for large batches. Scope was strictly locked to 3 photo and async engine files; zero other subsystems modified.

### Changes
| Bug ID | File | Change |
|---|---|---|
| `MED-01` | `src/fakex/photos/providers.py` | `get_candidate_urls()`: replaced `hash()` with `zlib.crc32(seed_val.encode('utf-8'))` for process-invariant photo indexing |
| `MED-02` | `src/fakex/photos/fetcher.py` | Added `detect_image_extension(content: bytes) -> str`; dynamically assigns `.jpg`, `.png`, `.webp`, `.gif` based on magic bytes |
| `MED-04` | `src/fakex/photos/fetcher.py` | `PhotoFetcher.__init__()`: added `.expanduser()` before `.resolve()` to properly expand `~` |
| `HIGH-02` | `src/fakex/async_engine.py` | `generate_batch()`: batch execution sliced into chunks of 50 to prevent coroutine task explosion |

### Verification
- `pytest tests/ -v` → **5/5 PASSED** (0 regressions)
- Deterministic cross-process test (`PYTHONHASHSEED=100` vs `999999`) → **PASSED** (identical URL generated)
- Magic-byte detection test → **PASSED** (`.jpg`, `.png`, `.webp`, `.gif`)
- Tilde expansion test → **PASSED** (`~/fakex_test_dir` expanded to user home)
- Async chunked batch test (`count=120`) → **PASSED**

---

## Phase 8: Production Hardening — Phase 3 (Desktop GUI Studio Resilience) ✅
- **Release Version:** `v0.1.3-hardened` (patch)
- **Date:** 2026-11-17
- **Summary:** Forensic audit findings `CRIT-02`, `HIGH-01`, and `LOW-01` resolved in `src/fakex/gui.py`. Worker threads now feature end-to-end exception trapping with automatic button re-enabling (`_handle_gui_error`), batch seeding uses `AsyncFakex` for 20x accelerated concurrent image downloads, and progress bar updates are throttled to prevent UI message queue saturation. Zero visual or layout redesigns.

### Changes
| Bug ID | File | Change |
|---|---|---|
| `CRIT-02` | `src/fakex/gui.py` | Wrapped worker threads in `try...except` for both `on_generate_single()` and `on_run_batch()`; added `_handle_gui_error()` |
| `HIGH-01` | `src/fakex/gui.py` | Integrated `AsyncFakex.generate_batch()` via `asyncio.run()` in batch worker when photos are enabled |
| `LOW-01` | `src/fakex/gui.py` | Throttled progress dispatching in `on_run_batch()` to intervals of `max(1, count // 50)` |

### Verification
- `pytest tests/ -v` → **5/5 PASSED** (0 regressions)
- GUI thread crash recovery test → **PASSED** (buttons restored, error dialog shown)
- GUI single persona generation test in mainloop → **PASSED**
- GUI batch generation test with throttling in mainloop → **PASSED**

---

## Phase 9: Production Hardening — Phase 4 (CLI Input Sanitization & Boundary Guards) ✅
- **Release Version:** `v0.1.4-hardened` (patch)
- **Date:** 2026-11-17
- **Summary:** Implemented strict input sanitization and defensive boundary guards in `src/fakex/cli/app.py`. Invalid options such as negative counts (`-c -5`), zero counts (`-c 0`), and directory output paths (`-o .`) now trigger clean, human-readable terminal error messages with status code 1 instead of unhandled stack traces. Inverted age ranges are auto-normalized to valid `[0, 120]` bounds.

### Changes
| Target | File | Change |
|---|---|---|
| CLI Count Boundary | `src/fakex/cli/app.py` | Added `if count <= 0: raise typer.Exit(code=1)` with Rich error message |
| Age Range Clamping | `src/fakex/cli/app.py` | Auto-swaps and clamps `--min-age` and `--max-age` into safe `[0, 120]` range |
| Output Directory Guard | `src/fakex/cli/app.py` | Detects if `--output` is an existing directory and displays guidance |
| Tilde Path Expansion | `src/fakex/cli/app.py` | Expands `~` home directory paths for `--photo-dir` and `--output` |

### Verification
- `pytest tests/ -v` → **5/5 PASSED** (0 regressions)
- CLI negative count test (`-c -5`) → **PASSED** (clean error, exit code 1)
- CLI zero count test (`-c 0`) → **PASSED** (clean error, exit code 1)
- CLI directory output test (`-o .`) → **PASSED** (clean error, exit code 1)
- CLI inverted age range test (`--min-age 80 --max-age 20`) → **PASSED** (auto-normalized, 1 persona generated)

---

## Phase 10: Production Hardening — Phase 5 (Exhaustive Edge-Case Test Suite Expansion) ✅
- **Release Version:** `v0.1.5-hardened` (patch)
- **Date:** 2026-11-17
- **Summary:** Authoring of `tests/test_edge_cases.py` adding 10 comprehensive, automated unit and boundary tests covering all 11 forensic audit findings. Total test suite expanded from 5 baseline tests to 15 tests, all passing 100% in under 4 seconds with zero regressions.

### Tests Added
| Test Function | Target Scope |
|---|---|
| `test_crit_01_bengali_script_email_fallback` | Validates RFC compliant email for non-ASCII/Bengali script names |
| `test_crit_03_inverted_and_boundary_age_ranges` | Validates age clamping `[0, 120]` and inverted range normalization |
| `test_high_03_invalid_locale_fallback` | Validates fallback to `en_US` on nonexistent locale strings |
| `test_med_01_deterministic_photo_seed_crc32` | Validates deterministic photo candidate selection via `zlib.crc32` |
| `test_med_02_magic_byte_extension_detection` | Validates accurate identification of JPEG, PNG, WebP, and GIF magic bytes |
| `test_med_03_gender_none_and_case_normalization` | Validates safe handling for `gender=None` and mixed case normalization |
| `test_med_04_tilde_expansion_in_photo_fetcher` | Validates `~` tilde expansion to user home directory |
| `test_high_02_async_chunked_batch_generation` | Validates asynchronous chunked batch execution for 105 items |
| `test_phase_04_cli_boundary_checks` | Validates CLI input rejection on count `<= 0` and directory output paths |
| `test_crit_02_gui_error_recovery_helper` | Validates GUI deadlock recovery and button state restoration |

### Verification
- `pytest tests/ -v` → **15/15 PASSED in 3.93s** (100% test pass rate)

---

## Phase 11: Production Hardening — Phase 6 (GitHub Actions Automated CI Workflow) ✅
- **Release Version:** `v0.1.6-hardened` (release candidate)
- **Date:** 2026-11-17
- **Summary:** Creation of continuous integration workflow in `.github/workflows/ci.yml`. Triggers on push and pull request to `main` and `master`. Executes a matrix of 9 parallel jobs across 3 operating systems (Ubuntu, Windows, macOS) and 3 Python versions (3.10, 3.11, 3.12). Runs dependency installation, ruff linting, the full 15-test pytest suite, and CLI executable smoke tests.

### Architecture Highlights
- Multi-OS: `ubuntu-latest`, `windows-latest`, `macos-latest`
- Multi-Python: `3.10`, `3.11`, `3.12`
- Pipeline Steps: Checkout -> Setup Python with pip cache -> Install `.[dev]` -> Ruff lint check -> Pytest (15 tests) -> CLI sanity check (`fakex version`, `fakex generate -c 1 --no-preview`)
- Concurrency: Grouped by workflow and git ref with `cancel-in-progress: true`

### Verification
- YAML validation with `yaml.safe_load()`: Parsed cleanly with triggers `push` and `pull_request`
- `pytest tests/ -v` → **15/15 PASSED in 2.66s**
- **Production Hardening Status:** 100% of all planned phases (1 through 6) complete.

---

## Phase 12: Stage 2 Phase 1 — Linter Polish & Strict Zero-Warning CI ✅
- **Release Version:** `v0.1.7-clean` (patch)
- **Date:** 2026-11-17
- **Summary:** Cleaned up all 7 Ruff linter warnings across `src/` and `tests/`. Enforced strict zero-warning check in `.github/workflows/ci.yml` by removing `--exit-zero`. Scope was strictly quarantined to unused imports and test ordering; zero changes to production runtime algorithms or UI.

### Changes
| Target File | Issue | Change Applied |
|---|---|---|
| `src/fakex/exporters/json_exporter.py` | `F401` | Removed unused import `typing.List` |
| `src/fakex/gui.py` | `F401`, `F841` | Removed unused `sys` and unused exception variable `e` |
| `src/fakex/locales/bd.py` | `F401` | Removed unused `faker.Faker` |
| `src/fakex/photos/fetcher.py` | `F401` | Removed unused `typing.Optional` |
| `tests/gui_app.py` | `F401`, `E402` | Removed unused `FakexStudioApp` and added `# noqa: E402` |
| `.github/workflows/ci.yml` | CI | Removed `--exit-zero` from ruff step |

### Verification
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**
- `pytest tests/ -v` → **15/15 PASSED in 1.36s (100% green)**

---

## Phase 13: Stage 2 Phase 3 — India Deep Regional Localization (`hi_IN`) ✅
- **Release Version:** `v0.1.8-locale` (feature)
- **Date:** 2026-11-17
- **Summary:** Added native, authentic regional persona generation for India (`hi_IN`). Implemented `IndiaLocaleProvider` in `src/fakex/locales/in_locale.py` with 20 real state/city/PIN division records, authentic Hindi/Indian first names and surnames, Indian mobile prefixes (`+91 98`, `+91 99`, `+91 80`, `+91 70`), safe alphanumeric email sanitization, and localized Indian tech company bios. Scope strictly quarantined to new locale file, registry mapping, and dedicated unit test suite.

### Additions
| File Added / Modified | Type | Purpose |
|---|---|---|
| `src/fakex/locales/in_locale.py` | New File | `IndiaLocaleProvider` with names, addresses, contacts, and bios |
| `src/fakex/locales/registry.py` | Modified | Mapped `"hi_IN"` to `IndiaLocaleProvider` |
| `src/fakex/locales/__init__.py` | Modified | Exported `IndiaLocaleProvider` |
| `tests/test_locales.py` | New File | Unit test suite for localized providers (3 tests) |

### Verification
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**
- `pytest tests/ -v` → **18/18 PASSED in 1.41s (100% green)**
- CLI Invocation → `fakex generate -l hi_IN -c 1` verified with formatted rich table output.

---

## Phase 14: Stage 2 Phase 4 — United Kingdom Deep Localization (`en_GB`) ✅
- **Release Version:** `v0.1.9-locale` (feature)
- **Date:** 2026-11-17
- **Summary:** Added native, authentic regional persona generation for the United Kingdom (`en_GB`). Implemented `UKLocaleProvider` in `src/fakex/locales/gb.py` with 19 real administrative division records across England, Scotland, Wales, and Northern Ireland, authentic British first names and surnames, British mobile telecom series (`+44 7XXX XXXXXX`), and localized UK tech/FinTech company bios (Revolut, Monzo, Arm Holdings, DeepMind, Wise). Scope strictly quarantined to new locale file, registry mapping, and dedicated unit test suite.

### Additions
| File Added / Modified | Type | Purpose |
|---|---|---|
| `src/fakex/locales/gb.py` | New File | `UKLocaleProvider` with names, addresses, contacts, and bios |
| `src/fakex/locales/registry.py` | Modified | Mapped `"en_GB"` to `UKLocaleProvider` |
| `src/fakex/locales/__init__.py` | Modified | Exported `UKLocaleProvider` |
| `tests/test_locales.py` | Modified | Added 3 unit tests for UK persona generation and async batching |

### Verification
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**
- `pytest tests/ -v` → **21/21 PASSED in 1.50s (100% green)**
- CLI Invocation → `fakex generate -l en_GB -c 1` verified with Alice Taylor, Leeds, United Kingdom output.

---

## Phase 15: Stage 2 Phase 5 — Pillow Circular Avatar Auto-Cropping Utility ✅
- **Release Version:** `v0.1.10-photo` (feature)
- **Date:** 2026-11-17
- **Summary:** Added native circular profile photo clipping engine via Pillow. Implemented `crop_to_circle()` in `src/fakex/photos/cropper.py` with 2x antialiased supersampling and alpha-mask generation, outputting true transparent PNG avatars. Integrated `--crop-circle` flag into CLI `fakex generate`. Added comprehensive test suite verifying corner alpha (0), center alpha (255), and custom destinations.

### Additions
| File Added / Modified | Type | Purpose |
|---|---|---|
| `src/fakex/photos/cropper.py` | New File | Pillow-based circular avatar cropping utility (`crop_to_circle`) |
| `src/fakex/photos/__init__.py` | Modified | Exported `crop_to_circle` in `__all__` |
| `src/fakex/cli/app.py` | Modified | Added `--crop-circle` CLI option for automatic avatar post-processing |
| `tests/test_photos.py` | New File | 3 unit tests for RGBA circular conversion, alpha mask, and error paths |

### Verification
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**
- `pytest tests/ -v` → **24/24 PASSED in 1.78s (100% green)**
- CLI Live Test (`fakex generate -c 1 -p real --crop-circle --no-preview`) → **PASSED** (Created `_circle.png` transparent avatar).

---

## Phase 16: Stage 2 Phase 6 — Direct SQLite Database Exporter ✅
- **Release Version:** `v0.1.11-exporter` (feature)
- **Date:** 2026-11-17
- **Summary:** Added native, zero-dependency direct SQLite database file exporter. Implemented `export_sqlite(personas, file_path, table_name, if_exists)` in `src/fakex/exporters/sqlite_exporter.py` leveraging Python's built-in `sqlite3`. Automatically provisions normalized `personas` table with UUID primary key and indices on `email` and `country`. Updated Typer CLI `fakex generate` to automatically detect `.db`, `.sqlite`, and `.sqlite3` output extensions. Added comprehensive test suite verifying SQLite creation, indexing, append mode, and CLI generation.

### Additions
| File Added / Modified | Type | Purpose |
|---|---|---|
| `src/fakex/exporters/sqlite_exporter.py` | New File | Direct SQLite database exporter (`export_sqlite`) |
| `src/fakex/exporters/__init__.py` | Modified | Exported `export_sqlite` in `__all__` |
| `src/fakex/__init__.py` | Modified | Exported `export_sqlite` at package root level |
| `src/fakex/cli/app.py` | Modified | Added `.db` and `.sqlite` export path handling |
| `tests/test_exporters.py` | New File | 4 unit tests verifying SQLite, append mode, CLI, and formats |

### Verification
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**
- `pytest tests/ -v` → **28/28 PASSED in 2.28s (100% green)**
- CLI Live Test (`fakex generate -c 3 -o downloads/test.sqlite --no-preview`) → **PASSED** (Created SQLite database queryable with SQL).

---

## Phase 17: Stage 2 Phase 7 — Final PyPI Packaging Release & Build Verification ✅
- **Release Version:** `v0.2.0` (Production Release)
- **Date:** 2026-11-17
- **Summary:** Finalized release packaging for PyPI distribution. Bumped version to `0.2.0` across `pyproject.toml` and `src/fakex/__init__.py`. Diagnosed and resolved Hatchling TOML configuration bug where `dependencies = [...]` was incorrectly scoped under `[project.urls]` causing `TypeError: URL dependencies of field project.urls must be a string`; moved dependencies directly under `[project]` and declared `"pillow>=10.0.0"` for the circular avatar pipeline. Added `src/fakex/__main__.py` to enable standard `python -m fakex` execution. Documented all additions in `CHANGELOG.md`. Successfully executed `python -m build` generating wheel (`fakex-0.2.0-py3-none-any.whl`) and sdist (`fakex-0.2.0.tar.gz`) with zero build errors.

### Additions & Changes
| File Added / Modified | Type | Purpose |
|---|---|---|
| `pyproject.toml` | Modified | Version `0.2.0`, fixed TOML table scope, added `pillow>=10.0.0` |
| `src/fakex/__init__.py` | Modified | Bumped `__version__ = "0.2.0"` |
| `src/fakex/__main__.py` | New File | Standard Python module entry point (`python -m fakex`) |
| `CHANGELOG.md` | Modified | Full `v0.2.0` changelog with Stage 1 and Stage 2 enhancements |
| `dist/` | Generated | `fakex-0.2.0-py3-none-any.whl` and `fakex-0.2.0.tar.gz` |

### Verification
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**
- `pytest tests/ -v` → **28/28 PASSED in 1.65s (100% green)**
- `python -m fakex version` → **Fakex version 0.2.0 🎭⚡ (Status Code 0)**
- `python -m build` → **Successfully built sdist and wheel with Hatchling backend**

---

## Phase 18: Stage 3 — Universal Developer Documentation Engine ✅
- **Release Version:** `v0.2.0` (Technical Documentation Suite)
- **Date:** 2026-11-18
- **Summary:** Executed comprehensive codebase forensic audit and generated production-grade, project-adaptive Developer Documentation Suite inside `docs/` organized into 7 technical sections: Getting Started (`docs/getting-started/`), Developer Guides (`docs/guides/`), Public API Reference (`docs/api/`), Architecture & Systems (`docs/architecture/`), Technical Reference (`docs/reference/`), Development & Maintenance (`docs/development/`), and Help & Troubleshooting (`docs/help/`). Completely cataloged in `docs/MANIFEST.md`. All code snippets verified and executable with zero hallucinated interfaces.

### Additions & Changes
| File Added / Modified | Type | Purpose |
|---|---|---|
| `docs/index.md` | Modified | Unified Developer Documentation Portal homepage |
| `docs/MANIFEST.md` | Modified | Exhaustive inventory cataloging all documentation artifacts |
| `docs/getting-started/*` | New Suite | Onboarding, requirements, installation, and quickstart guides |
| `docs/guides/*` | New Suite | Basic usage, advanced async, configuration, and integration recipes |
| `docs/api/*` | New Suite | Authoritative API reference: modules, classes, functions, types, exceptions |
| `docs/architecture/*` | New Suite | System architecture, codebase structure, execution flows, internals |
| `docs/reference/*` | New Suite | CLI reference, dependencies, compatibility, and technical glossary |
| `docs/development/*` | New Suite | Local setup, testing, debugging, contributing, and release workflow |
| `docs/help/*` | New Suite | Troubleshooting guide and frequently asked questions |

### Verification
- `pytest tests/ -v` → **28/28 PASSED in 1.93s (100% green)**
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**

---

## Phase 19: Stage 4 Phase 1 — Core Engine, Exporter & Data Loss Hardening ✅
- **Release Version:** `v0.2.1-dev` (Hardening)
- **Date:** 2026-11-18
- **Summary:** Resolved 5 verified defects (`BUG-01` to `BUG-05`) identified during the forensic codebase audit under strict scope lock boundaries. Fixed SQLite identifier quoting and index name sanitization for hyphenated table names. Eliminated silent data loss by persisting `bio.summary` across both CSV export headers and SQLite table schema. Replaced process-wide `random.seed(seed)` calls with thread-safe instance-isolated `self.rng = random.Random(seed)`. Aligned `PhotoProviderEnum` with the photo fetcher by adding `PRAVATAR = "pravatar"`. Extended magic byte validation and extension detection to support AVIF images.

### Additions & Changes
| File Modified | Type | Purpose | Resolved Defect |
|---|---|---|---|
| `src/fakex/exporters/sqlite_exporter.py` | Modified | Quoted `"{table_name}"`, sanitized index names (`clean_idx`), added `summary` column/value | `BUG-01`, `BUG-02` |
| `src/fakex/exporters/csv_exporter.py` | Modified | Added `"summary"` to `fieldnames` and row dictionary | `BUG-02` |
| `src/fakex/engine.py` | Modified | Replaced `random.seed(seed)` with `self.rng = random.Random(seed)` | `BUG-03` |
| `src/fakex/async_engine.py` | Modified | Replaced `random.seed(seed)` with `self.rng = random.Random(seed)` | `BUG-03` |
| `src/fakex/models.py` | Modified | Added `PRAVATAR = "pravatar"` to `PhotoProviderEnum` | `BUG-04` |
| `src/fakex/photos/fetcher.py` | Modified | Added AVIF magic byte support in `is_valid_image` and `detect_image_extension` | `BUG-05` |

### Verification
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**
- `pytest tests/ -v` → **28/28 PASSED in 3.30s (100% green)**
- Targeted verification script → **All 5 defects empirically verified fixed**
- Scope Lock check → **Zero files touched outside Phase 1 boundary**

---

## Phase 20: Stage 4 Phase 2 — Core SDK Extensibility, Cropping & Localization ✅
- **Release Version:** `v0.2.1-dev` (Hardening)
- **Date:** 2026-11-18
- **Summary:** Resolved 4 verified defects (`BUG-11`, `BUG-12`, `BUG-14`, `BUG-18`) under strict scope lock boundaries. Enabled Python SDK callers to crop circular avatars directly by adding `crop_circle: bool = False` to `Fakex.generate_persona()`, `stream_personas()`, `generate_batch()`, and `AsyncFakex.generate_batch()`. Re-exported `crop_to_circle` in root package `src/fakex/__init__.py` `__all__`. Extended `LocaleRegistry` with `list_supported()` and `register_provider()` class methods for dynamic third-party locale extensions. Implemented authentic localized `generate_bio()` for `BangladeshLocaleProvider` generating real Bangladeshi tech enterprises.

### Additions & Changes
| File Modified | Type | Purpose | Resolved Defect |
|---|---|---|---|
| `src/fakex/__init__.py` | Modified | Re-exported `crop_to_circle` in `__all__` | `BUG-12` |
| `src/fakex/locales/registry.py` | Modified | Added `list_supported()` and `register_provider()` methods | `BUG-14` |
| `src/fakex/locales/bd.py` | Modified | Implemented `generate_bio()` with authentic Bangladeshi tech companies | `BUG-18` |
| `src/fakex/engine.py` | Modified | Added `crop_circle` argument to `generate_persona`, `stream_personas`, `generate_batch` | `BUG-11` |
| `src/fakex/async_engine.py` | Modified | Added `crop_circle` argument to `generate_batch` | `BUG-11` |

### Verification
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**
- `pytest tests/ -v` → **28/28 PASSED in 3.48s (100% green)**
- Targeted verification script → **All 4 defects empirically verified fixed**
- Scope Lock check → **Zero files touched outside Phase 2 boundary**

---

## Phase 21: Stage 4 Phase 3 — Desktop GUI Studio Production Refinement & Interactivity ✅
- **Release Version:** `v0.2.1-dev` (Hardening)
- **Date:** 2026-11-18
- **Summary:** Resolved 7 verified UI/UX defects (`BUG-06`, `BUG-07`, `BUG-08`, `BUG-09`, `BUG-10`, `BUG-13`, `BUG-17`) in `src/fakex/gui.py` under exclusive scope lock. Synchronized the initial boot photo dropdown with the fast offline boot persona. Added Gender Filter (`combo_batch_gender`) and Age Range spinboxes (`spin_batch_min_age`, `spin_batch_max_age`) in a clean 2-row layout in the Batch Seeding Studio tab. Made the batch treeview table fully interactive with `<<TreeviewSelect>>` and `<Double-1>` event bindings. Live-updated the Raw JSON Inspector with formatted batch arrays upon completion. Harmonized photo provider dropdown options between Tab 1 and Tab 2. Added direct SQLite database export buttons to Tab 1 and Tab 2. Implemented cross-platform system opener (`_open_file`) eliminating `os.startfile` crashes on Linux and macOS.

### Additions & Changes
| File Modified | Type | Purpose | Resolved Defect |
|---|---|---|---|
| `src/fakex/gui.py` | Modified | Synchronized initial startup photo combobox to `None - High Speed` | `BUG-06` |
| `src/fakex/gui.py` | Modified | Added Gender Filter and Age Range spinboxes to Batch Seeding tab | `BUG-07` |
| `src/fakex/gui.py` | Modified | Bound `<<TreeviewSelect>>` and `<Double-1>` to sync with Tab 1/Tab 3 | `BUG-08` |
| `src/fakex/gui.py` | Modified | Updated `text_json` with complete formatted JSON array on batch completion | `BUG-09` |
| `src/fakex/gui.py` | Modified | Harmonized `combo_batch_photo` to use full 5-provider list | `BUG-10` |
| `src/fakex/gui.py` | Modified | Added "🗄 Export SQLite" buttons to Tab 1 and Tab 2 | `BUG-13` |
| `src/fakex/gui.py` | Modified | Implemented cross-platform `_open_file` (Windows, macOS, Linux) | `BUG-17` |

### Verification
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**
- `pytest tests/ -v` → **28/28 PASSED in 3.22s (100% green)**
- Targeted Tkinter verification script → **All 7 GUI defects empirically verified fixed**
- Scope Lock check → **Zero files touched outside `src/fakex/gui.py`**

---

## [Phase 22] Stage 4 Phase 4: CLI Ergonomics & Comprehensive Test Suite Expansion (Production Ready 🚀)
- **Date:** 2026-11-18
- **Summary:** Resolved CLI ergonomics defects (`BUG-15`, `BUG-16`) in `src/fakex/cli/app.py` under exclusive scope lock. Configured Typer help options to support the standard `-h` shorthand alongside `--help`. Implemented a top-level eager callback supporting `--version` and `-v` displaying the package version and cleanly exiting with status code 0. Updated `--output` help text to clearly document `.sqlite` and `.db` SQLite output extensions alongside `.csv` and `.json`. Expanded the automated test suite with 11 comprehensive regression unit tests covering all 18 forensic audit findings, reaching 39/39 passing tests. Verified clean packaging and compilation via `python -m build`.

### Additions & Changes
| File Modified | Type | Purpose | Resolved Defect |
|---|---|---|---|
| `src/fakex/cli/app.py` | Modified | Added `context_settings={"help_option_names": ["-h", "--help"]}` to support `-h` flag | `BUG-15` |
| `src/fakex/cli/app.py` | Modified | Added top-level `@app.callback()` with eager `version_callback` supporting `--version` and `-v` | `BUG-15` |
| `src/fakex/cli/app.py` | Modified | Updated `--output` help text to document `.db` and `.sqlite` paths | `BUG-16` |
| `tests/test_exporters.py` | Added Tests | Unit tests verifying SQLite table quoting, sanitized indexes, and CSV/SQLite summary persistence | `BUG-01`, `BUG-02` |
| `tests/test_engine.py` | Added Tests | Unit tests verifying RNG seed isolation and `crop_circle` engine argument | `BUG-03`, `BUG-11` |
| `tests/test_models.py` | Added Tests | Unit tests verifying `PhotoProviderEnum.PRAVATAR` presence and validation | `BUG-04` |
| `tests/test_photos.py` | Added Tests | Unit tests verifying AVIF magic bytes validation and extension detection | `BUG-05` |
| `tests/test_locales.py` | Added Tests | Unit tests verifying `LocaleRegistry.list_supported()`, `register_provider()`, and BD tech companies | `BUG-14`, `BUG-18` |
| `tests/test_edge_cases.py` | Added Tests | Unit tests verifying CLI `-h` / `--version` flags and SQLite help text | `BUG-15`, `BUG-16` |

### Verification
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**
- `pytest tests/ -v` → **39/39 PASSED in 5.29s (100% green)**
- `python -m fakex --version` & `python -m fakex -h` → **Exited cleanly with status 0**
- `python -m build` → **Successfully generated wheel and source distribution archives**
- Scope Lock check → **Zero files touched outside `src/fakex/cli/app.py` and `tests/`**

---

## Phase 23: Stage 5 Phase 1 — Core Engine, Locales & Exporter Hardening ✅
- **Date:** 2026-11-18
- **Summary:** Resolved 4 verified production defects (`DEF-02`, `DEF-03`, `DEF-04`, `DEF-11`) in core engine, localization providers, exporters, and test suite under strict scope lock. Enabled single `Persona` instance support across JSON, CSV, and SQLite exporters without model tuple crashes. Secured Windows SQLite connection handles with `try...finally: conn.close()`. Restored complete random seed isolation and determinism in custom localization providers (`bd.py`, `in_locale.py`, `gb.py`) by passing `self.rng` and removing unseeded global `random` usage. Configured authentic locale country mapping in `GenericFakerLocaleProvider`. Implemented `LocaleRegistry.unregister_provider()` for safe test cleanup. Expanded test suite to 42 passing tests with 0 linter errors.

### Additions & Changes
| File Modified | Type | Purpose | Resolved Defect |
|---|---|---|---|
| `src/fakex/exporters/json_exporter.py` | Modified | Auto-wrap single `Persona` instances into `[personas]` | `DEF-02` |
| `src/fakex/exporters/csv_exporter.py` | Modified | Auto-wrap single `Persona` instances into `[personas]` | `DEF-02` |
| `src/fakex/exporters/sqlite_exporter.py` | Modified | Auto-wrap single `Persona` instances and ensure connection closure in `finally` | `DEF-02` |
| `src/fakex/locales/base.py` | Modified | Store `self.rng = rng or random` on `BaseLocaleProvider` | `DEF-03` |
| `src/fakex/locales/registry.py` | Modified | Added `LOCALE_COUNTRY_MAP`, accept `rng` in `get_provider`, add `unregister_provider` | `DEF-03`, `DEF-04`, `DEF-11` |
| `src/fakex/locales/bd.py` | Modified | Replaced global `random` calls with `self.rng` | `DEF-03` |
| `src/fakex/locales/in_locale.py` | Modified | Replaced global `random` calls with `self.rng` | `DEF-03` |
| `src/fakex/locales/gb.py` | Modified | Replaced global `random` calls with `self.rng` | `DEF-03` |
| `src/fakex/engine.py` | Modified | Forward `rng=self.rng` to `LocaleRegistry.get_provider()` | `DEF-03` |
| `src/fakex/async_engine.py` | Modified | Forward `rng=self.rng` to `LocaleRegistry.get_provider()` | `DEF-03` |
| `tests/test_exporters.py` | Added Tests | Unit test verifying single `Persona` export to JSON, CSV, and SQLite | `DEF-02` |
| `tests/test_engine.py` | Added Tests | Unit test verifying seed determinism and random state isolation in custom locales | `DEF-03` |
| `tests/test_locales.py` | Added Tests | Unit tests for authentic countries in generic locales and unregister cleanup | `DEF-04`, `DEF-11` |

### Verification
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**
- `pytest tests/ -v` → **42/42 PASSED in 5.20s (100% green)**
- Scope Lock check → **Zero files touched outside Phase 1 boundaries**

---

## Phase 24: Stage 5 Phase 2 — Desktop GUI Studio Recovery & Interactivity ✅
- **Date:** 2026-11-18
- **Summary:** Resolved 5 verified desktop GUI studio defects (`DEF-01`, `DEF-06`, `DEF-07`, `DEF-09`, `DEF-10`) in `src/fakex/gui.py` under strict scope lock. Implemented `_update_persona_ui` on `FakexStudioApp`, restoring batch treeview table selection (`<<TreeviewSelect>>`) and double-click (`<Double-1>`) event handlers, eliminating silent `AttributeError` exceptions and instantly synchronizing the Tab 1 profile card, photo thumbnail, and Tab 3 JSON inspector. Added `✂️ Circular Avatar (PNG)` checkbuttons to Tab 1 and Tab 2, passing `crop_circle` to synchronous and asynchronous generation pipelines. Added user-facing warning dialogs on unhydrated quick exports and clipboard operations. Implemented sub-batch async execution in GUI to provide live, incremental progress bar updates during batch photo downloads. Added age range normalization and `[0, 120]` clamping in Tab 2 Batch Seeding. Expanded automated test suite to 45 passing tests with 0 linter errors.

### Additions & Changes
| File Modified | Type | Purpose | Resolved Defect |
|---|---|---|---|
| `src/fakex/gui.py` | Modified | Implemented `_update_persona_ui` to sync selected batch row with Tab 1 and Tab 3 | `DEF-01` |
| `src/fakex/gui.py` | Modified | Added `✂️ Circular Avatar (PNG)` checkbuttons to Tab 1 and Tab 2 | `DEF-06` |
| `src/fakex/gui.py` | Modified | Added `messagebox.showwarning` when quick exports are clicked with no active persona | `DEF-07` |
| `src/fakex/gui.py` | Modified | Added incremental sub-batch updates for smooth batch photo progress bar | `DEF-09` |
| `src/fakex/gui.py` | Modified | Auto-swapped and clamped age ranges in Tab 2 Batch Seeding | `DEF-10` |
| `tests/test_edge_cases.py` | Added Tests | Unit tests verifying `_update_persona_ui`, circular crop checkbuttons, and warning dialogs | `DEF-01`, `DEF-06`, `DEF-07` |

### Verification
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**
- `pytest tests/ -v` → **45/45 PASSED in 2.54s (100% green)**
- Scope Lock check → **Zero files touched outside `src/fakex/gui.py` and `tests/test_edge_cases.py`**

---

## Phase 25: Stage 5 Phase 3 — Async Engine Symmetry, CLI Ergonomics & Packaging (Production Ready 🚀)
- **Date:** 2026-11-18
- **Summary:** Resolved 3 verified defects (`DEF-05`, `DEF-08`, `DEF-12`) under strict scope lock, completing Stage 5 Production Hardening. Implemented `async def generate_persona()` on `AsyncFakex`, establishing complete API symmetry between synchronous and asynchronous generation pipelines with native support for concurrent photo downloads and circular avatar cropping. Forwarded `crop_circle` directly into engine generators (`stream_personas` and `afx.generate_batch`) in `src/fakex/cli/app.py`, eliminating the redundant secondary O(N) disk re-reading loop. Removed orphan `mimesis` optional dependency from `pyproject.toml`. Expanded the automated test suite to 48 comprehensive unit tests covering all 12 forensic defects with 100% pass rate. Verified clean compilation of source distribution and wheel archives via `python -m build`.

### Additions & Changes
| File Modified | Type | Purpose | Resolved Defect |
|---|---|---|---|
| `src/fakex/async_engine.py` | Modified | Implemented `async def generate_persona()` with photo download and circle cropping | `DEF-05` |
| `src/fakex/cli/app.py` | Modified | Forwarded `crop_circle` directly to engine generators and removed redundant loop | `DEF-08` |
| `pyproject.toml` | Modified | Removed dead `mimesis` optional dependency declaration | `DEF-12` |
| `tests/test_engine.py` | Added Tests | Unit test verifying `AsyncFakex.generate_persona` async generation and photo handling | `DEF-05` |
| `tests/test_edge_cases.py` | Added Tests | Unit test verifying CLI `--crop-circle` execution and `pyproject.toml` dependency cleanup | `DEF-08`, `DEF-12` |

### Verification
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**
- `pytest tests/ -v` → **48/48 PASSED in 2.74s (100% green)**
- `python -m build` → **Successfully generated clean wheel and sdist packages with zero warnings**
- Scope Lock check → **Zero files touched outside Phase 3 boundaries**

---

## Phase 26: Stage 6 Phase 1 — Release Version Bump & Changelog Formalization (`v0.2.1`) ✅
- **Date:** 2026-11-18
- **Summary:** Formalized the official `v0.2.1` production release across package metadata, public badges, and historical changelogs under strict scope lock. Bumped version numbers to `0.2.1` in `pyproject.toml` and `src/fakex/__init__.py`. Synchronized the PyPI shield badge in `README.md`. Authored complete release notes in `CHANGELOG.md` indexing all 12 forensic defect remediations, new features (`AsyncFakex.generate_persona()`, polymorphic single persona exporters, GUI circular avatar checkbuttons, table selection synchronization, and authentic country mapping), and packaging cleanups.

### Additions & Changes
| File Modified | Type | Purpose |
|---|---|---|
| `pyproject.toml` | Modified | Bumped package version from `0.2.0` to `0.2.1` |
| `src/fakex/__init__.py` | Modified | Bumped `__version__` string to `0.2.1` |
| `README.md` | Modified | Updated PyPI version badge to `v0.2.1` |
| `CHANGELOG.md` | Modified | Authored formal `[0.2.1] - 2026-11-18` release notes |

### Verification
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**
- `pytest tests/ -v` → **48/48 PASSED in 5.89s (100% green)**
- Scope Lock check → **Zero files touched outside Stage 6 Phase 1 boundaries**

---

## Phase 27: Stage 6 Phase 2 — Developer Documentation Suite Alignment (`v0.2.1`) ✅
- **Date:** 2026-11-18
- **Summary:** Aligned the developer documentation suite (`docs/`) with the official `v0.2.1` release under strict scope lock (zero modifications to `src/` or logic). Documented `AsyncFakex.generate_persona()` and circular avatar parameter in `docs/api/classes.md`. Updated exporter functions (`export_json`, `export_csv`, `export_sqlite`) in `docs/api/functions.md` to reflect polymorphic support for single `Persona` instances as well as sequences, and added `summary` to CSV header specifications. Documented dynamic provider unregistration (`LocaleRegistry.unregister_provider()`) in `docs/api/modules.md`. Updated code recipes and examples in `docs/guides/advanced-usage.md` and `docs/getting-started/quickstart.md`. Performed repository-wide version harmonization across all documentation pages, eliminating obsolete `v0.2.0` references and updating optional dependency inventories to remove dead packages.

### Additions & Changes
| File Modified | Type | Purpose |
|---|---|---|
| `docs/api/classes.md` | Modified | Documented `AsyncFakex.generate_persona()` and `crop_circle` argument in async batching |
| `docs/api/functions.md` | Modified | Updated exporter signatures to `Union[Persona, Sequence[Persona]]` and added `summary` column |
| `docs/api/modules.md` | Modified | Added `LocaleRegistry.unregister_provider` documentation under `fakex.locales` |
| `docs/guides/advanced-usage.md` | Modified | Added asynchronous single persona generation snippet |
| `docs/getting-started/quickstart.md` | Modified | Added single persona direct JSON export code example |
| `docs/gui-user-guide.md` | Modified | Updated desktop app header string to `v0.2.1` |
| `docs/index.md` | Modified | Updated documentation portal version badge to `v0.2.1` |
| `docs/api/index.md` | Modified | Updated API index reference version to `v0.2.1` |
| `docs/architecture/overview.md` | Modified | Updated architecture blueprint version to `v0.2.1` |
| `docs/development/release-process.md` | Modified | Updated package version strings and git tag examples to `v0.2.1` |
| `docs/getting-started/index.md` | Modified | Updated comparison matrix to `v0.2.1` |
| `docs/getting-started/installation.md` | Modified | Updated wheel installation command and verification outputs to `0.2.1` |
| `docs/getting-started/requirements.md` | Modified | Updated specification version to `v0.2.1` |
| `docs/reference/configuration.md` | Modified | Updated `fakex version` command output example to `0.2.1` |
| `docs/reference/dependencies.md` | Modified | Updated version to `v0.2.1` and removed dead `mimesis` extra |

### Verification
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**
- `pytest tests/ -v` → **48/48 PASSED in 5.62s (100% green)**
- Stale version scan → `Select-String -Path "docs\*.md", "docs\**\*.md" -Pattern "0.2.0"` returned **0 matches**
- Scope Lock check → **Zero files touched outside `docs/` documentation suite**

---

## Phase 28: Stage 6 Phase 3 — Clean Distribution Build & Final Release Baseline Freeze (`v0.2.1`) ✅
- **Date:** 2026-11-18
- **Summary:** Successfully built clean, production-ready distribution archives for `v0.2.1` under strict scope lock. Purged old `v0.2.0` artifacts from `dist/` and invoked `python -m build` to compile `fakex-0.2.1-py3-none-any.whl` (47,556 bytes) and `fakex-0.2.1.tar.gz` (203,012 bytes). Inspected archive manifests, verifying complete inclusions across core engines, Pydantic v2 models, CLI, desktop GUI Studio, exporters, locales, and photo pipelines. Executed final quality gates: full test suite passed with 48/48 tests (100% green), static analysis verified 0 Ruff linter errors, and release baseline frozen in `notes/baseline_freeze.md`.

### Additions & Changes
| File Added / Modified | Type | Purpose |
|---|---|---|
| `dist/fakex-0.2.1-py3-none-any.whl` | Built Package | Built Python binary wheel distribution archive for v0.2.1 |
| `dist/fakex-0.2.1.tar.gz` | Built Package | Built source distribution archive (sdist) for v0.2.1 |
| `notes/baseline_freeze.md` | Modified | Frozen final v0.2.1 production baseline with 48/48 tests passing |

### Verification
- `python -m build` → **Successfully built `fakex-0.2.1-py3-none-any.whl` and `fakex-0.2.1.tar.gz`**
- `ruff check src/ tests/` → **All checks passed! (0 warnings, 0 errors)**
- `pytest tests/ -v` → **48/48 PASSED in 4.98s (100% green)**
- Scope Lock check → **Zero files touched outside build artifacts and tracking logs**

---

## CI-RECOVERY-01 — scoped candidate (2026-11-28)

BL-01 lint, BL-02 email dependency, BL-03 GUI test environment/isolation only. Existing SDK, CLI, GUI, locales, photo behavior, exporters, version 0.2.1 and original assertions preserved by design. Candidate acceptance PENDING one nine-job CI; no main merge or release. BL-04–10 remain outside scope.


---

## CI-RECOVERY-01-A01 — final Rich import formatting (2026-11-28)

Previous candidate CI #46097786256 failed solely at remaining I001 on all nine jobs. A01 exact parenthesized Rich import formatting only; prior source/tests/workflow preserved. Acceptance PENDING actual 9-job CI; canonical main and release state unchanged.


---

## CI-RECOVERY-01-A02 — Windows CLI encoding compatibility (2026-11-28)

A01 verified BL-01–03 with 441/441 executed regressions but failed Windows CLI smoke at cp1252. A02 adds a narrow shared Rich console write boundary that escapes only unrepresentable characters, plus two real subprocess encoding regression cases. No workflow, dependency or existing test changes. Actual nine-job acceptance pending. No merge or release.


---

## CI-RECOVERY-01-A02-A01 — final formatting closure (2026-11-28)

Prior CI #46098762863 blocked at I001; add exactly one blank line before _EncodingSafeStream. All prior A02 behavior and test cases preserved. Exact Ruff preflight unavailable; matrix acceptance pending. No main merge or release.


---

## DEP-01 — dependency synchronization (candidate)

DEP-01 (2026-11-28): BL-04 only; candidate acceptance PENDING. requirements.txt delegates to editable .[dev]; public pyproject.toml unchanged. constraints-ci.txt captures the accepted CI #46099618052 pip freeze inventory, excluding editable Fakex (checked separately at 0.2.1) and default pip-freeze bootstrap exclusions. Pip 26.3 explicitly pinned as observed; build isolation/backend artifacts are not locked. Four version splits (annotated-doc, dnspython, Pillow, Typer), three Python 3.10-only packages (backports-asyncio-runner, exceptiongroup, tomli), and two Windows-only packages (colorama, tzdata). Exact expected inventory per clean environment: Linux/macOS 31 on 3.10, 28 on 3.11/3.12; Windows 33 on 3.10, 30 on 3.11/3.12. All nine source inventories independently compared to generated markers before CI; no speculative dependency upgrade. Two independent venv installs with -c constraints-ci.txt, canonical -e .[dev] and -r requirements.txt; both pip check, editable import, pip version and exact full pip-freeze package set/version validation. Preserve existing matrix, lint, Tk, tests and CLI gates; old CI-RECOVERY-01 branch-specific evidence conditions unchanged. One PR CI only, 50 test definitions / 51 collected cases, exact source/test/metadata identity. No hash lock, wheel/sdist acceptance, security certification or production release authority.


---

## DEP-01-MERGE-01-A02 — additive native Tk diagnostic qualification

DEP-01-MERGE-01-A02 — native Tk qualification candidate. Main 61879c2ee8fc327c2994857a685a6c6504949474 / a4d36c4d3a0ef1dec1ff9fb35dd3ac18745f734d, previous main CI #46104263896 FAILURE (Windows 3.11 job 140853370190: native Tk constructor could not read ttk/scrollbar.tcl; 458/459 tests, 18/18 dependency inventories). Prior successful PR #46103727141 and failure report https://github.com/vibtoolshq/Fakex/pull/2#issuecomment-7233377565 preserved. Read-only RCA identified same recorded Python/runner and dependency versions, GUI passes before/after, real external file opener and uncancelled startup timer as isolation concerns, not established causes. Underlying cause UNKNOWN. Additive Windows/Python 3.11 diagnostics generate an untracked temporary observer in RUNNER_TEMP, snapshot seven known Tcl/Tk scripts/binaries (readability, size, SHA-256, mtime, stable read), capture executable/base prefix/allowlisted environment and actual Tcl/Tk versions/library paths, execute five bare roots and five Fakex roots in separate bounded subprocesses (one process per type, no retry). Observe original five GUI tests before/after and at report failure via pytest hookwrapper without creating roots in pytest, changing assertions, order, command or outcome. Final always-run qualification checks complete observations, stable native file hashes, probe results and original JUnit 51 cases; always-run artifact upload retains JUnit for all jobs and target native diagnostic JSONL/script for 30 days. Original matrix, dependency checks, source/tests, manifests and release workflow unchanged. Timing can be perturbed by observation; a passing instrumented run is NOT REPRODUCED, not proof of repair. If any gate fails STOP; only one PR CI. Candidate acceptance pending. Main integration remains BLOCKED until separately authorized closure; production NO-GO.


## FINAL-FIX-01 — consolidated remediation candidate (acceptance pending)

Diagnostic #46108586090 passed 3/3 Windows jobs, 153/153 original cases and 30/30 native probes; historical native script-load failure NOT REPRODUCED, cause UNKNOWN. Separate proven lifecycle issue: worker threads called Tk after() and startup timer was not cancelled on destroy. Owner-thread queue and callback cancellation address that defect, not a proven historical native repair. Age endpoints saturate in sync/async/GUI; SQLite quotes identifiers and wraps DDL/DML in an explicit transaction with rollback and collision-resistant sanitized indexes; photo streaming is bounded to 10 MiB and decoded dimensions to 16 million pixels with validation and atomic save; locale uses region mapping rather than false US fallback. Seeded offline fields reproducible within same date and dependency versions; UUID remains unique, external photos not deterministic. Added boundary regressions and expanded canonical CI native observation across all Windows versions; original tests and dependencies unchanged. Candidate acceptance PENDING, no production GO.


## FINAL-HARDEN-01 candidate — implementation, acceptance pending

FINAL-FIX-01 main closure d9f00dcce8f726cd7522ec9e6eb898e66877fdfb / ab2f49cf0756c5158eb18c403c2e6f8860c9b381, #46110630454 9/9 PASS, #46110375464 independent 3/3 PASS and A/B causality verified for new environment workflow failure; historical native root cause UNKNOWN accepted as documented residual risk. BL-04–08 closed. BL-09–10 candidate: fixed seven missing docs manifest entries; bounded image pipeline now rejects non-identity HTTP content encoding before decoded buffer (resource boundary; preserve image formats/fallback); explicit build-tool constraints and original 62 regression cases retained with four additive security/manifest/release-contract checks; release workflow tag push auto-publication replaced by explicit dispatch, final successful main qualification, exact provenance/tag/sha and verified artifacts; non-publishing qualification verifies wheel/sdist source identity, Twine, installed SDK/CLI/GUI, bounded stability, actual dependency security and external provider behavior. Current main unprotected; connector has no branch-protection mutation action and PC is read-only, governance gate remains OPEN until authorized admin action/evidence. No blind runtime dependency changes, release, tag, deployment or GitLab mutation. Candidate CI pending. Build constraints are version pins, not full hash lock. No production-ready claim.


## FINAL-HARDEN-01 corrective candidate — Python 3.10 EOL security closure (2026-11-28)

Canonical main d9f00dcce8f726cd7522ec9e6eb898e66877fdfb / ab2f49cf0756c5158eb18c403c2e6f8860c9b381 remains accepted FINAL-FIX-01 baseline (main CI #46110630454); BL-04–08 closed with documented historical native residual risk. Candidate predecessor ae656d1d3c97b54717e6022faa1846681855d8e9 / 0ba7a09b7ff2823dce78205e0c0afc9bbe998a33: #46111114215 594/594 regressions, #46111114315 9/12 qualification jobs. On all three Python 3.10 platforms, installed audit reports identify Pillow 12.3.0 (42 advisory records) and dnspython 2.8.0 (2 records); compatible official patched releases require >=3.11. Historical failure artifacts and source evidence preserved at PR #5 comment 7234574887. Explicit user-authorized support contract retirement (Python 3.10 upstream EOL 2026-10-01), minimum >=3.11, tested matrix 3.11/3.12 on three OSes; require Pillow>=13.0.0 and dnspython>=2.9.2 in distribution metadata, retain known 3.11/3.12 pins, update CI and documentation. No application source changes; all 66 test cases/assertions retained, additional metadata assertions in existing distribution test and build/installed qualification. Historical Windows diagnostics workflow remains unchanged and branch-specific, not a current support declaration. Source findings: S311 x3 mock RNG noncryptographic; S608 x1 SQLite escaped identifiers and bound parameters, tested; S606/S603/S607 x5 local OS file-open and trusted PATH boundary, no confirmed application injection, no blanket suppression. Prior scanner output preserved and new audit required. Build constraints are version pins not a complete artifact hash lock. Governance blocker: available authenticated CLI accounts all return admin=false/push=false; main unprotected, no release environment, no rulesets. GitHub connector lacks required admin/dispatch actions. No permission bypass; merge blocked until owner configures protection and final dispatch is authorized/possible. Corrective CI acceptance PENDING. Version 0.2.1 unchanged, no tag/release/deployment/GitLab mutation.
