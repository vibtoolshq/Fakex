# Feature Working Status & Verification Registry

> **Document Type:** Live Feature Verification & Implementation Status Matrix  
> **Target System:** `Fakex` (Open Source Python Mock Persona & Bio-Data Generator)  
> **Timestamp:** 2026-11-18T13:54:00+06:00  
> **Status:** Stage 5 Baseline Active 🟢

---

## 🟢 1. Currently Working & Verified Features (Stage 5 Baseline)

| Capability / Feature | Subsystem | Current Verification State | Notes |
| :--- | :--- | :---: | :--- |
| **Strict Pydantic v2 Models** | `models.py` | ✅ Verified Working | `Persona`, `Address`, `Contact`, `Bio`, `PhotoDetails` validated |
| **Pravatar Schema Membership** | `models.py` | ✅ Verified Working | `PhotoProviderEnum.PRAVATAR` official member |
| **Synchronous Engine** | `engine.py` | ✅ Verified Working | Single persona and stream generation |
| **Asynchronous Batch Engine** | `async_engine.py` | ✅ Verified Working | Parallel downloads via `httpx.AsyncClient` in chunks of 50 |
| **Age Clamping & Auto-Swap** | `engine.py` | ✅ Verified Working | Normalizes inverted ranges and clamps to `[0, 120]` |
| **Invalid Locale Fallback** | `engine.py` | ✅ Verified Working | Gracefully falls back to `en_US` on unknown locale string |
| **Gender None Normalization** | `engine.py` | ✅ Verified Working | Accepts `gender=None` and case variants (`MALE`, `female`) |
| **Engine Circular Crop Arg** | `engine.py` | ✅ Verified Working | `crop_circle: bool` parameter supported on `generate_persona` |
| **Bangladesh Localization** | `locales/bd.py` | ✅ Verified Working | Authentic phone prefixes (017, 018, 019), divisions, and tech companies |
| **India Localization** | `locales/in_locale.py` | ✅ Verified Working | +91 phone format, 20 states/PINs, tech hub bios |
| **UK Localization** | `locales/gb.py` | ✅ Verified Working | +44 7xxx phone format, UK postcodes, UK tech bios |
| **LocaleRegistry Public APIs** | `locales/registry.py` | ✅ Verified Working | `list_supported()` and `register_provider()` methods active |
| **Studio Portrait Photos** | `photos/providers.py` | ✅ Verified Working | 800x800 Unsplash studio portraits |
| **Deterministic Photo Hashing**| `photos/providers.py` | ✅ Verified Working | Cross-runtime deterministic `zlib.crc32` hashing |
| **Magic-Byte Image Validation** | `photos/fetcher.py` | ✅ Verified Working | Validates JPEG, PNG, WebP, GIF, and AVIF magic bytes |
| **AVIF Download Compatibility** | `photos/fetcher.py` | ✅ Verified Working | Detects AVIF magic bytes and assigns `.avif` extension |
| **Home Directory `~` Expansion**| `photos/fetcher.py` | ✅ Verified Working | Supports user home directory paths via `.expanduser()` |
| **Circular PNG Cropper** | `photos/cropper.py` | ✅ Verified Working | 2x antialiased Pillow alpha-masking utility |
| **Root Export `crop_to_circle`**| `fakex/__init__.py` | ✅ Verified Working | Re-exported at package root level |
| **Sequence JSON Export** | `exporters/json.py` | ✅ Verified Working | Preserves UTF-8 and ISO dates for lists of personas |
| **Sequence CSV Export** | `exporters/csv.py` | ✅ Verified Working | Flattens nested models and summary for lists of personas |
| **Sequence SQLite Export** | `exporters/sqlite.py` | ✅ Verified Working | Quoted tables, sanitized index names, indexed email & country |
| **Desktop GUI Tab 1** | `gui.py` | ✅ Verified Working | Fast 0.002s boot, photo combobox sync, copy buttons, live card |
| **Desktop GUI Tab 2 Batch** | `gui.py` | ✅ Verified Working | Batch seeding, gender filter, age spinboxes, zebra table |
| **Desktop GUI Tab 3 JSON** | `gui.py` | ✅ Verified Working | Syntax-highlighted ScrolledText viewer with clipboard copy |
| **GUI Worker Crash Guard** | `gui.py` | ✅ Verified Working | Prevents button deadlock on thread exceptions |
| **Cross-Platform File Opener** | `gui.py` | ✅ Verified Working | Platform-aware `_open_file` (Win, macOS, Linux) |
| **CLI `fakex generate`** | `cli/app.py` | ✅ Verified Working | Rich tables, count guards, directory guards, -h and --version |

---

## 🟡 2. Features Scheduled for Stage 5 Hardening (Currently Broken / Defective)

| Feature / Capability | Target Subsystem | Current Defect Status | Planned Fix in Stage 5 |
| :--- | :--- | :---: | :--- |
| **Interactive Batch Table Selection** | `gui.py` | ✅ **RESOLVED** (`DEF-01`) | Implemented `_update_persona_ui` syncing Tab 1 & Tab 3 on row click (Phase 2) |
| **Interactive Batch Table Double-Click**| `gui.py` | ✅ **RESOLVED** (`DEF-01`) | Enabled photo opening / Tab 1 switch on double click (Phase 2) |
| **Single Persona Exporter Support** | `exporters/*` | ✅ **RESOLVED** (`DEF-02`) | Auto-wraps single `Persona` instance into list in all 3 exporters (Phase 1) |
| **Deterministic Seed in Locales** | `locales/*` | ✅ **RESOLVED** (`DEF-03`) | Propagated `self.rng` to providers; replaced global `random` usage (Phase 1) |
| **Global State Isolation in Locales** | `locales/*` | ✅ **RESOLVED** (`DEF-03`) | Prevented `Fakex.generate_persona` from mutating global random state (Phase 1) |
| **Authentic Generic Address Country** | `locales/registry.py` | ✅ **RESOLVED** (`DEF-04`)| Replaced random `faker.country()` with authentic locale country (Phase 1) |
| **Async Single Persona Generation** | `async_engine.py` | ✅ **RESOLVED** (`DEF-05`) | Implemented `async def generate_persona()` on `AsyncFakex` (Phase 3) |
| **Circular Avatar Toggle in GUI** | `gui.py` | ✅ **RESOLVED** (`DEF-06`)| Added `✂️ Circular Avatar (PNG)` checkbutton to Tab 1 & Tab 2 (Phase 2) |
| **Quick Action Feedback Dialogs** | `gui.py` | ✅ **RESOLVED** (`DEF-07`)| Display warning dialog if export clicked before persona is generated (Phase 2) |
| **CLI Direct Parameter Passing** | `cli/app.py` | ✅ **RESOLVED** (`DEF-08`) | Passed `crop_circle` directly into engine stream and batch methods (Phase 3) |
| **Live Batch Photo Progress Bar** | `gui.py` | ✅ **RESOLVED** (`DEF-09`)| Updated progress bar incrementally during async photo downloads (Phase 2) |
| **Batch Tab Age Normalization** | `gui.py` | ✅ **RESOLVED** (`DEF-10`)| Auto-swapped `min > max` and clamped [0, 120] in Tab 2 Batch Seeding (Phase 2) |
| **Clean Test Registry Isolation** | `tests/test_locales.py`| ✅ **RESOLVED** (`DEF-11`)| Added `unregister_provider` and cleaned up `"test_LOC"` in tests (Phase 1) |
| **Clean Packaging Dependencies** | `pyproject.toml` | ✅ **RESOLVED** (`DEF-12`)| Removed orphan `mimesis` declaration from optional dependencies (Phase 3) |

---

## 📈 3. Capability Evolution Summary

```text
Current Verified Working Capabilities: 28 Core Features
Stage 5 Production Defect Fixes:       +12 Remediations (100% Completed)
Target Production Release State:       40 Fully Verified Production Capabilities 🏆
```


## FINAL-HARDEN-01 corrective candidate — Python 3.10 EOL security closure (2026-11-28)

Canonical main d9f00dcce8f726cd7522ec9e6eb898e66877fdfb / ab2f49cf0756c5158eb18c403c2e6f8860c9b381 remains accepted FINAL-FIX-01 baseline (main CI #46110630454); BL-04–08 closed with documented historical native residual risk. Candidate predecessor ae656d1d3c97b54717e6022faa1846681855d8e9 / 0ba7a09b7ff2823dce78205e0c0afc9bbe998a33: #46111114215 594/594 regressions, #46111114315 9/12 qualification jobs. On all three Python 3.10 platforms, installed audit reports identify Pillow 12.3.0 (42 advisory records) and dnspython 2.8.0 (2 records); compatible official patched releases require >=3.11. Historical failure artifacts and source evidence preserved at PR #5 comment 7234574887. Explicit user-authorized support contract retirement (Python 3.10 upstream EOL 2026-10-01), minimum >=3.11, tested matrix 3.11/3.12 on three OSes; require Pillow>=13.0.0 and dnspython>=2.9.2 in distribution metadata, retain known 3.11/3.12 pins, update CI and documentation. No application source changes; all 66 test cases/assertions retained, additional metadata assertions in existing distribution test and build/installed qualification. Historical Windows diagnostics workflow remains unchanged and branch-specific, not a current support declaration. Source findings: S311 x3 mock RNG noncryptographic; S608 x1 SQLite escaped identifiers and bound parameters, tested; S606/S603/S607 x5 local OS file-open and trusted PATH boundary, no confirmed application injection, no blanket suppression. Prior scanner output preserved and new audit required. Build constraints are version pins not a complete artifact hash lock. Governance blocker: available authenticated CLI accounts all return admin=false/push=false; main unprotected, no release environment, no rulesets. GitHub connector lacks required admin/dispatch actions. No permission bypass; merge blocked until owner configures protection and final dispatch is authorized/possible. Corrective CI acceptance PENDING. Version 0.2.1 unchanged, no tag/release/deployment/GitLab mutation.
