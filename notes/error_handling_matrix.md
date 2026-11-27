# Defensive Error Handling & Resilience Matrix

> **Document Type:** Production Architecture Reference & Defensive Error Matrix  
> **Target System:** `Fakex` (Open Source Python Mock Persona & Bio-Data Generator)  
> **Timestamp:** 2026-11-18T13:52:00+06:00  
> **Status:** Stage 5 Production Hardening Baseline 🛡️

---

## 📌 1. Overview & Defensive Engineering Principles

Fakex is designed to run in diverse execution contexts:
1. Automated CI/CD pipelines and unit tests.
2. High-speed headless asynchronous database seeding.
3. Interactive desktop GUI studio (`Fakex Studio`) on Windows, macOS, and Linux.
4. Terminal automation with Typer/Rich CLI.

To guarantee zero unexpected crashes, unhandled deadlocks, or silent failures, this document catalogs all **existing** defensive error boundaries and defines the **new target guards** required for production readiness.

---

## 🛡️ 2. Existing Defensive Error Boundaries (Current Baseline)

| Subsystem | Existing Error Guard | Implementation Mechanism | Handled Risk |
| :--- | :--- | :--- | :--- |
| **Locales (`bd.py`)** | Non-ASCII Name Fallback | `clean_first = re.sub(...) or "user"` | Prevents Pydantic `ValidationError` on empty email username |
| **Engine (`engine.py`)** | Inverted & Extreme Age Clamp | `lower = max(0, min(a, b))`, `upper = min(120, max(a, b))` | Prevents `ValueError: empty range` in `random.randint` |
| **Engine (`engine.py`)** | Invalid Locale Fallback | `try: Faker(locale) except (AttributeError, ValueError): fallback en_US` | Prevents crash on misspelled locale codes |
| **Engine (`engine.py`)** | Gender `None` Normalization | `resolved_gender = (gender or "random").lower().strip()` | Prevents `AttributeError: 'NoneType' object has no attribute 'lower'` |
| **Photos (`fetcher.py`)** | Magic-Byte Payload Validation | Validates JPEG, PNG, WebP, GIF, and AVIF headers | Rejects HTML error pages (e.g. Cloudflare 403) from being saved as corrupted photos |
| **Photos (`fetcher.py`)** | Offline Graceful Fallback | `try...except` around HTTP client; returns `PhotoDetails(local_path=None)` | Prevents offline runs from crashing persona generation |
| **Photos (`fetcher.py`)** | Tilde `~` Home Expansion | `Path(download_dir).expanduser().resolve()` | Resolves paths like `~/photos` correctly on all OSes |
| **Photos (`cropper.py`)** | Missing Dependency Guard | `if not PIL_AVAILABLE: raise RuntimeError(...)` | Informs user to install Pillow if missing |
| **GUI (`gui.py`)** | Worker Thread Exception Recovery | `_handle_gui_error(err, title)` re-enables buttons and shows dialog | Prevents GUI button deadlock if background thread encounters an error |
| **GUI (`gui.py`)** | Cross-Platform Opener | `_open_file` dispatches `os.startfile` (Win), `open` (Mac), `xdg-open` (Linux) | Prevents `AttributeError: module 'os' has no attribute 'startfile'` on non-Windows |
| **CLI (`app.py`)** | Boundary Guards on Count & Output | Rejects `--count <= 0` and `--output` pointing to existing directories | Provides clean Rich error message and exit code 1 |
| **Exporters (`sqlite.py`)**| Table Quoting & Index Sanitization | Quoted `"{table_name}"` and `clean_idx = "".join(...)` | Prevents SQLite `OperationalError near "-": syntax error` on hyphenated table names |

---

## ⚠️ 3. Gap Analysis: New Error Handling Guards to Implement (Stage 5)

| Ref ID | Subsystem | Identified Vulnerability / Gap | Target Error Guard to Add | Target Phase |
| :---: | :--- | :--- | :--- | :---: |
| `ERR-01` | **Exporters** (`json`, `csv`, `sqlite`) | Iterating over single `Persona` yields `(field, value)` tuples, crashing with `AttributeError` | `if isinstance(personas, Persona): personas = [personas]` | Phase 1 |
| `ERR-02` | **Locales** (`registry.py`) | `self.faker.country()` assigns random countries from across the globe to US/German cities | Authentic locale-to-country mapping (`"en_US"` -> `"United States"`, `"de_DE"` -> `"Germany"`) | Phase 1 |
| `ERR-03` | **Locales** (`base.py`, `bd.py`, `in_locale.py`, `gb.py`) | Providers use global unseeded `random`, causing non-deterministic seed output and global state pollution | Propagate `self.rng = rng or random` from engine into provider and use `self.rng` | Phase 1 |
| `ERR-04` | **Test Registry** (`registry.py`) | `LocaleRegistry.register_provider` permanently pollutes class dictionary across test suite | Implement `LocaleRegistry.unregister_provider(locale: str)` and clean up in tests | Phase 1 |
| `ERR-05` | **GUI Treeview** (`gui.py`) | Swallowing `AttributeError` on nonexistent `_update_persona_ui` during row click/double-click | Implement `_update_persona_ui(self, persona: Persona)` and log unexpected exceptions | Phase 2 |
| `ERR-06` | **GUI Quick Actions** (`gui.py`) | Clicking `Copy JSON`, `Save JSON`, `Export CSV`, `Export SQLite` before generation returns silently | Display `messagebox.showwarning("No Persona", "Please generate a persona first.")` | Phase 2 |
| `ERR-07` | **GUI Batch Seeding** (`gui.py`) | Tab 2 does not swap `min_age > max_age`, passing inverted ranges | Add `if min_age > max_age: min_age, max_age = max_age, min_age` clamp in Tab 2 | Phase 2 |
| `ERR-08` | **GUI Batch Progress** (`gui.py`) | Progress bar stays stuck at 0% during long async photo batch downloads | Chunk async downloads and dispatch periodic progress updates | Phase 2 |
| `ERR-09` | **Async Engine** (`async_engine.py`) | `AsyncFakex` has no `generate_persona()`, causing `AttributeError` when called by async callers | Implement `async def generate_persona(...) -> Persona` | Phase 3 |
| `ERR-10` | **CLI Ergonomics** (`app.py`) | Bypasses engine `crop_circle` parameter and re-runs manual post-processing loop | Pass `crop_circle=crop_circle` directly into engine methods | Phase 3 |

---

## 🔒 4. Error Handling Verification Protocol
Every new error guard will be accompanied by an automated regression test in `tests/test_edge_cases.py`, `tests/test_exporters.py`, or `tests/test_engine.py`. Tests will verify that boundary conditions, missing attributes, and polymorphic inputs recover gracefully without process termination or silent data corruption.
