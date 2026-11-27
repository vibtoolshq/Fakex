# A-Z Phased Implementation Roadmap: Stage 5 Production Hardening

> **Document Type:** Master Implementation Roadmap & Step-by-Step Execution Sequence  
> **Target System:** `Fakex` (Open Source Python Mock Persona & Bio-Data Generator)  
> **Timestamp:** 2026-11-18T13:48:00+06:00  
> **Author & Maintainer:** Vib Tools (`support@vibtools.io`)  
> **Status:** Stage 5 Roadmap Active & Scope-Locked 🚀

---

## 🗺️ 1. Master Phased Architecture Overview

```
Stage 5 Master Hardening Lifecycle (12 Verified Defects)
├── Phase 1: Core Engine, Locales & Exporter Hardening (Defects 2, 3, 4, 11)
│   ├── Step 1.1: Exporters polymorphic input handling (single Persona vs sequence)
│   ├── Step 1.2: Instance RNG propagation into BaseLocaleProvider & custom locales
│   ├── Step 1.3: Generic locale country resolution (eliminate "Zimbabwe in US" distortion)
│   ├── Step 1.4: LocaleRegistry unregister/cleanup method & test isolation
│   └── Verification Gate 1: Ruff 0 errors, pytest 100% green, empirical RNG & exporter checks
│
├── Phase 2: Desktop GUI Studio Recovery & Interactivity (Defects 1, 6, 7, 9, 10)
│   ├── Step 2.1: Define `_update_persona_ui` on FakexStudioApp (restore row clicks)
│   ├── Step 2.2: Add circular avatar cropping checkbutton to Tab 1 & Tab 2
│   ├── Step 2.3: Add user warning dialogs on quick exports when persona is None
│   ├── Step 2.4: Incremental progress bar updates during async photo batch downloads
│   ├── Step 2.5: Age range boundary normalization in Tab 2 Batch Seeding
│   └── Verification Gate 2: Tkinter event tests, row select sync, dialog verifications
│
└── Phase 3: Async Engine Symmetry, CLI Ergonomics & Packaging (Defects 5, 8, 12)
    ├── Step 3.1: Add `async def generate_persona()` to AsyncFakex
    ├── Step 3.2: Direct parameter passing of `crop_circle` in CLI `generate_command`
    ├── Step 3.3: Remove orphan `mimesis` optional dependency in `pyproject.toml`
    ├── Step 3.4: Author comprehensive regression tests (expanding suite to 45+ tests)
    └── Verification Gate 3: Ruff 0 errors, pytest 45/45 passed, clean `python -m build`
```

---

## 📋 2. Step-by-Step Execution Steps

### 🟢 Phase 1: Core Engine, Locales & Exporters Hardening
- **Objective:** Secure core data layer, random seed determinism, address integrity, and export polymorphism.
- **Target Defects:** `DEF-02`, `DEF-03`, `DEF-04`, `DEF-11`

#### Step 1.1: Polymorphic Input Support in Exporters (`DEF-02`)
- **Files:** `src/fakex/exporters/json_exporter.py`, `src/fakex/exporters/csv_exporter.py`, `src/fakex/exporters/sqlite_exporter.py`
- **Action:**
  - Import `Persona` from `fakex.models`.
  - Check `if isinstance(personas, Persona): personas = [personas]`.
  - Update type hint to `personas: Union[Persona, Sequence[Persona]]`.
  - Add tests in `tests/test_exporters.py` verifying single `Persona` export in JSON, CSV, and SQLite without tuple crash.

#### Step 1.2: Random Seed Isolation in Custom Locales (`DEF-03`)
- **Files:** `src/fakex/locales/base.py`, `src/fakex/locales/registry.py`, `src/fakex/locales/bd.py`, `src/fakex/locales/in_locale.py`, `src/fakex/locales/gb.py`, `src/fakex/engine.py`, `src/fakex/async_engine.py`
- **Action:**
  - Update `BaseLocaleProvider.__init__(self, locale: str, faker_instance: Faker, rng: Optional[random.Random] = None)`.
  - Assign `self.rng = rng or random`.
  - Update `LocaleRegistry.get_provider(locale, faker_instance, rng=None)` to accept and forward `rng`.
  - Update `engine.py` and `async_engine.py` to pass `rng=self.rng`.
  - Replace all occurrences of `random.choice`, `random.randint`, and `random.sample` in `bd.py`, `in_locale.py`, `gb.py`, and `base.py` with `self.rng.choice`, `self.rng.randint`, and `self.rng.sample`.
  - Add unit test verifying that `Fakex(locale="bn_BD", seed=42)` produces identical personas across separate instances and does not mutate global `random.getstate()`.

#### Step 1.3: Authentic Country Mapping in Generic Locales (`DEF-04`)
- **Files:** `src/fakex/locales/registry.py`
- **Action:**
  - In `GenericFakerLocaleProvider.generate_address()`, replace `self.faker.country()` with authentic locale-to-country mapping (e.g. `{"en_US": "United States", "de_DE": "Germany", "ja_JP": "Japan", "fr_FR": "France", "en_CA": "Canada"}`).
  - Fall back cleanly to `"United States"` or locale-derived country name instead of generating random world countries.
  - Add unit test verifying `Fakex(locale="en_US").generate_persona().address.country == "United States"`.

#### Step 1.4: Registry Unregister Method & Test Isolation (`DEF-11`)
- **Files:** `src/fakex/locales/registry.py`, `tests/test_locales.py`
- **Action:**
  - Add class method `LocaleRegistry.unregister_provider(locale: str) -> None`.
  - In `tests/test_locales.py`, unregister `"test_LOC"` after the assertion so class state remains pristine.

---

### 🎨 Phase 2: Desktop GUI Studio Recovery & Interactivity
- **Objective:** Fix broken table click events, add missing circular avatar toggle, provide export feedback, and sanitize batch age inputs.
- **Target Defects:** `DEF-01`, `DEF-06`, `DEF-07`, `DEF-09`, `DEF-10`

#### Step 2.1: Implement `_update_persona_ui` on `FakexStudioApp` (`DEF-01`)
- **Files:** `src/fakex/gui.py`
- **Action:**
  - Author `_update_persona_ui(self, persona: Persona)` on `FakexStudioApp`.
  - Update all labels across Identity, Contact, Location, and Bio.
  - Compute and load the thumbnail into `self.lbl_photo` if photo exists on disk.
  - Update Tab 3 Raw JSON inspector with individual model JSON.
  - In `_on_tree_row_double_click`, ensure double-clicking opens photo or switches to Tab 1 (`self.notebook.select(0)`).

#### Step 2.2: Circular Avatar Checkbutton in GUI (`DEF-06`)
- **Files:** `src/fakex/gui.py`
- **Action:**
  - Add `self.var_crop_circle = tk.BooleanVar(value=False)` in Tab 1 under Generation Parameters with a styled checkbutton: `✂️ Circular Avatar (PNG)`.
  - Add `self.var_batch_crop_circle = tk.BooleanVar(value=False)` in Tab 2 row 2.
  - Pass `crop_circle=self.var_crop_circle.get()` to `engine.generate_persona()`.
  - Pass `crop_circle=self.var_batch_crop_circle.get()` to `afx.generate_batch()`.

#### Step 2.3: User Warning Dialogs on Quick Action Exports (`DEF-07`)
- **Files:** `src/fakex/gui.py`
- **Action:**
  - In `on_copy_full_json`, `on_save_persona_json`, `on_save_persona_csv`, and `on_save_persona_sqlite`:
  - Show `messagebox.showwarning("No Persona", "Please generate a persona first.")` if `self.current_persona` is None.

#### Step 2.4: Incremental Progress Bar During Photo Downloads (`DEF-09`)
- **Files:** `src/fakex/gui.py`
- **Action:**
  - In `on_run_batch`, chunk the async download or use progress callbacks so `self.progress_batch` increments live per chunk rather than staying at 0% until the end.

#### Step 2.5: Age Range Boundary Normalization in Tab 2 (`DEF-10`)
- **Files:** `src/fakex/gui.py`
- **Action:**
  - In `on_run_batch`, normalize `min_age` and `max_age` with `if min_age > max_age: min_age, max_age = max_age, min_age` and clamp to `[0, 120]`.

---

### ⚡ Phase 3: Async Engine Symmetry, CLI Ergonomics & Packaging
- **Objective:** Symmetric async API, cleaner CLI engine interaction, and dead-code removal.
- **Target Defects:** `DEF-05`, `DEF-08`, `DEF-12`

#### Step 3.1: Asynchronous `generate_persona` in `AsyncFakex` (`DEF-05`)
- **Files:** `src/fakex/async_engine.py`
- **Action:**
  - Implement:
    ```python
    async def generate_persona(
        self,
        gender: str = "random",
        age_range: Tuple[int, int] = (18, 65),
        photo_source: str = "none",
        download_dir: Path | str = "./downloads/photos",
        crop_circle: bool = False,
    ) -> Persona:
        results = await self.generate_batch(
            count=1,
            gender=gender,
            age_range=age_range,
            photo_source=photo_source,
            download_dir=download_dir,
            crop_circle=crop_circle,
        )
        return results[0]
    ```

#### Step 3.2: Direct CLI Parameter Passing (`DEF-08`)
- **Files:** `src/fakex/cli/app.py`
- **Action:**
  - Pass `crop_circle=crop_circle` directly into `engine.stream_personas()` and `afx.generate_batch()`.
  - Remove redundant secondary post-processing loop.

#### Step 3.3: Remove Orphan `mimesis` Dependency (`DEF-12`)
- **Files:** `pyproject.toml`
- **Action:**
  - Remove `mimesis = ["mimesis>=11.1.0"]` from `[project.optional-dependencies]`.

#### Step 3.4: Comprehensive Regression Test Suite Expansion
- **Files:** `tests/test_engine.py`, `tests/test_exporters.py`, `tests/test_locales.py`, `tests/test_edge_cases.py`
- **Action:**
  - Author regression tests covering all 12 defects.
  - Expand test suite to >= 45 unit and regression tests.
  - Verify clean wheel and sdist package build (`python -m build`).
