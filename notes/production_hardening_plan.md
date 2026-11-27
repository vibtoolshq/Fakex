# Production Hardening Plan: Stage 5 Remediation & Scope Lock

> **Document Type:** Production Engineering Hardening Plan & Scope Quarantine Specification  
> **Timestamp:** 2026-11-18T13:46:00+06:00  
> **Target Release:** `v0.2.1` Production Release  
> **Repository:** `Fakex` (`d:\VibTools_Workspace\08_Open_Source\15_Fakex`)  
> **Author & Maintainer:** Vib Tools (`support@vibtools.io`)  
> **Status:** Scope-Locked & Approved for Documentation 🔒

---

## 📌 1. Executive Summary & Hardening Policy

This plan defines the exact technical remediation for all **12 verified defects** discovered during the forensic audit of Fakex. Every defect is mapped to a designated phase with an impenetrable **Scope Lock**.

### The Scope Lock Contract:
1. **Quarantined Boundaries:** During Phase `N`, the engineer/agent may ONLY touch files explicitly listed under `Allowed Files for Phase N`.
2. **Untouched UI & Contracts:** Existing UI styling, layouts, color schemes, and working Pydantic models must not be altered.
3. **Sequential Quality Gates:** Phase `N+1` cannot commence until Phase `N` passes:
   - Zero ruff lint errors (`python -m ruff check src/ tests/`)
   - 100% pytest pass rate with zero regressions
   - Targeted empirical verification of all phase-specific defects.

---

## 🛠️ 2. Detailed Technical Remediations by Phase

### 📦 Phase 1: Core Engine, Locales & Exporter Hardening (Defects 2, 3, 4, 11)

#### `DEF-02`: Exporters Crash on Single `Persona` Instance
- **Affected Files:**
  - `src/fakex/exporters/json_exporter.py` (lines 10-23)
  - `src/fakex/exporters/csv_exporter.py` (lines 9-58)
  - `src/fakex/exporters/sqlite_exporter.py` (lines 10-112)
- **Root Cause:** All exporters iterate over `personas` assuming it is a sequence. Passing a single Pydantic `Persona` instance causes Python to iterate over model field tuples `(field_name, field_value)`, raising `AttributeError`.
- **Target Solution:**
  At the top of each exporter function, insert:
  ```python
  if isinstance(personas, Persona):
      personas = [personas]
  ```
  Update type annotations to `Union[Persona, Sequence[Persona]]`.

#### `DEF-03`: Custom Locales Non-Deterministic Seed & Global State Contamination
- **Affected Files:**
  - `src/fakex/locales/base.py` (lines 14-63)
  - `src/fakex/locales/registry.py` (lines 84-91)
  - `src/fakex/locales/bd.py` (lines 43-119)
  - `src/fakex/locales/in_locale.py` (lines 57-128)
  - `src/fakex/locales/gb.py` (lines 56-128)
  - `src/fakex/engine.py` (lines 27-31)
  - `src/fakex/async_engine.py` (lines 35-39)
- **Root Cause:** `LocaleRegistry.get_provider()` only accepts `(locale, faker_instance)`. `self.rng` is never passed to `BaseLocaleProvider`. The locale providers directly call Python's global `random.choice`, `random.randint`, `random.sample`.
- **Target Solution:**
  1. Update `BaseLocaleProvider.__init__` to accept `rng: Optional[random.Random] = None`, storing `self.rng = rng or random`.
  2. Update `LocaleRegistry.get_provider(locale, faker_instance, rng=None)` to pass `rng`.
  3. Update `engine.py` and `async_engine.py` to pass `rng=self.rng` when instantiating providers.
  4. In `bd.py`, `in_locale.py`, `gb.py`, and `base.py`, replace all `random.choice`, `random.randint`, and `random.sample` calls with `self.rng.choice`, `self.rng.randint`, and `self.rng.sample`.

#### `DEF-04`: Generic Locales Address Country Distortion
- **Affected File:** `src/fakex/locales/registry.py` (lines 32-48)
- **Root Cause:** Line 37 calls `country = self.faker.country()`. In Faker, `.country()` generates a random country from anywhere in the world.
- **Target Solution:**
  Map known Faker locale country codes to authentic country names, or extract the country from the locale suffix (e.g. `US` -> `United States`, `DE` -> `Germany`, `JP` -> `Japan`, `CA` -> `Canada`, `FR` -> `France`). Fallback to `United States` only when unknown.

#### `DEF-11`: Test Suite Isolation Mutation in `test_locales.py`
- **Affected File:** `tests/test_locales.py` (line 104)
- **Root Cause:** `test_locale_registry_methods` registers `"test_LOC"` in `LocaleRegistry._CUSTOM_PROVIDERS` and never unregisters it.
- **Target Solution:**
  Implement `LocaleRegistry.unregister_provider(locale: str)` or restore original dictionary state in `test_locales.py` fixture/teardown.

#### 🔒 Phase 1 Scope Lock Boundary
- **Allowed Target Files (Only 8 files):**
  - `src/fakex/exporters/json_exporter.py`
  - `src/fakex/exporters/csv_exporter.py`
  - `src/fakex/exporters/sqlite_exporter.py`
  - `src/fakex/locales/base.py`
  - `src/fakex/locales/registry.py`
  - `src/fakex/locales/bd.py`
  - `src/fakex/locales/in_locale.py`
  - `src/fakex/locales/gb.py`
  - `src/fakex/engine.py`
  - `src/fakex/async_engine.py`
  - `tests/test_exporters.py`
  - `tests/test_locales.py`
  - `tests/test_engine.py`
- **Strictly Forbidden Files:**
  - `src/fakex/gui.py` (LOCKED 🔒)
  - `src/fakex/cli/app.py` (LOCKED 🔒)
  - `pyproject.toml` (LOCKED 🔒)

---

### 🎨 Phase 2: Desktop GUI Studio Recovery & Interactivity (Defects 1, 6, 7, 9, 10)

#### `DEF-01`: Broken Row Select and Double-Click in Batch Table
- **Affected File:** `src/fakex/gui.py` (lines 1153-1190)
- **Root Cause:** `_on_tree_row_select` and `_on_tree_row_double_click` call nonexistent `self._update_persona_ui(persona)`.
- **Target Solution:**
  1. Define `_update_persona_ui(self, persona: Persona)` on `FakexStudioApp`.
  2. In `_update_persona_ui`:
     - Set `self.current_persona = persona`.
     - Update all Tab 1 identity, contact, address, bio, and vitals labels.
     - Process thumbnail if photo exists on disk and update `self.lbl_photo`.
     - Update Tab 3 Raw JSON inspector.
  3. Ensure double-clicking row opens photo or switches to Tab 1 (`self.notebook.select(0)`).

#### `DEF-06`: Missing Circular Avatar Toggle in Desktop GUI Studio
- **Affected File:** `src/fakex/gui.py` (Tab 1 controls & Tab 2 controls)
- **Root Cause:** No checkbutton exists in the GUI to pass `crop_circle=True` to the generation routines.
- **Target Solution:**
  1. Add a clean modern checkbutton in Tab 1 under Generation Parameters: `self.var_crop_circle = tk.BooleanVar(value=False)` labeled `✂️ Circular Avatar (PNG)`.
  2. Add `self.var_batch_crop_circle = tk.BooleanVar(value=False)` in Tab 2 row 2.
  3. Pass `crop_circle=self.var_crop_circle.get()` to `engine.generate_persona` and `afx.generate_batch`.

#### `DEF-07`: Silent Unresponsive Behavior on Quick Exports
- **Affected File:** `src/fakex/gui.py` (lines 1206-1244)
- **Root Cause:** Quick action export handlers execute `if not self.current_persona: return` with zero feedback.
- **Target Solution:**
  Replace silent returns with:
  ```python
  if not self.current_persona:
      messagebox.showwarning("No Persona", "Please generate a persona first.")
      return
  ```

#### `DEF-09`: Batch Progress Bar Frozen at 0% During Photo Downloads
- **Affected File:** `src/fakex/gui.py` (lines 1073-1085)
- **Root Cause:** `afx.generate_batch()` is awaited as a single block; the progress bar only jumps to 100% after all network downloads complete.
- **Target Solution:**
  Chunk async batch execution or dispatch periodic progress callback events to update `self.progress_batch` incrementally.

#### `DEF-10`: Inverted Age Range Inconsistency in Batch Seeding Tab
- **Affected File:** `src/fakex/gui.py` (lines 1060-1065)
- **Root Cause:** Tab 2 does not swap `min_age` and `max_age` if `min_age > max_age`.
- **Target Solution:**
  Add `if min_age > max_age: min_age, max_age = max_age, min_age` and clamp to `[0, 120]`.

#### 🔒 Phase 2 Scope Lock Boundary
- **Allowed Target Files (Only 2 files):**
  - `src/fakex/gui.py`
  - `tests/test_edge_cases.py`
- **Strictly Forbidden Files:**
  - `src/fakex/engine.py` (LOCKED 🔒)
  - `src/fakex/locales/*` (LOCKED 🔒)
  - `src/fakex/exporters/*` (LOCKED 🔒)
  - `pyproject.toml` (LOCKED 🔒)

---

### ⚡ Phase 3: Async Engine Symmetry, CLI Ergonomics & Packaging (Defects 5, 8, 12)

#### `DEF-05`: Missing `generate_persona` Asynchronous Method on `AsyncFakex`
- **Affected File:** `src/fakex/async_engine.py` (lines 78-130)
- **Root Cause:** `AsyncFakex` lacks single persona generation method.
- **Target Solution:**
  Implement `async def generate_persona(self, gender="random", age_range=(18, 65), photo_source="none", download_dir="./downloads/photos", crop_circle=False) -> Persona:`.

#### `DEF-08`: CLI Redundant Double-Cropping Loop
- **Affected File:** `src/fakex/cli/app.py` (lines 125-160)
- **Root Cause:** CLI does not pass `crop_circle` to engine methods and instead re-implements an ad-hoc post-processing loop.
- **Target Solution:**
  Pass `crop_circle=crop_circle` directly to `engine.stream_personas()` and `afx.generate_batch()`.

#### `DEF-12`: Orphan Optional Dependency `mimesis` in `pyproject.toml`
- **Affected File:** `pyproject.toml` (line 62)
- **Root Cause:** Unused optional dependency declaration.
- **Target Solution:**
  Remove `mimesis = ["mimesis>=11.1.0"]` from `[project.optional-dependencies]`.

#### 🔒 Phase 3 Scope Lock Boundary
- **Allowed Target Files:**
  - `src/fakex/async_engine.py`
  - `src/fakex/cli/app.py`
  - `pyproject.toml`
  - `tests/test_engine.py`
  - `tests/test_edge_cases.py`
- **Strictly Forbidden Files:**
  - `src/fakex/gui.py` (LOCKED 🔒)
  - `src/fakex/locales/*` (LOCKED 🔒)
  - `src/fakex/exporters/*` (LOCKED 🔒)

---

## 🚦 3. Quality Gates & Verification Standards
Each phase will be verified using:
1. `python -m ruff check src/ tests/` -> 0 errors.
2. `python -m pytest tests/ -v` -> 100% passed.
3. Targeted Python empirical tests proving each specific defect is cured.
