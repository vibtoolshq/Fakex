# Codebase Structure

This document details the internal organization, file structure, and technical layout of the `fakex` repository.

---

## 📁 Repository Directory Layout

```
15_Fakex/
├── src/                      # Production source package
│   └── fakex/                # Core library root
│       ├── __init__.py       # Public package exports
│       ├── __main__.py       # Package execution entry point
│       ├── engine.py         # Synchronous generator class
│       ├── async_engine.py   # Asynchronous batch generator class
│       ├── models.py         # Pydantic v2 schemas and models
│       ├── gui.py            # Desktop GUI studio application
│       ├── cli/              # Command-line interface subpackage
│       │   ├── __init__.py
│       │   ├── app.py        # Typer CLI application definition
│       │   └── display.py    # Rich formatting and terminal tables
│       ├── exporters/        # Storage and file exporters subpackage
│       │   ├── __init__.py
│       │   ├── json_exporter.py
│       │   ├── csv_exporter.py
│       │   └── sqlite_exporter.py
│       ├── locales/          # Localization providers subpackage
│       │   ├── __init__.py
│       │   ├── base.py       # BaseLocaleProvider abstract class
│       │   ├── registry.py   # LocaleRegistry & GenericFakerLocaleProvider
│       │   ├── bd.py         # BangladeshLocaleProvider
│       │   ├── in_locale.py  # IndiaLocaleProvider
│       │   └── gb.py         # UKLocaleProvider
│       └── photos/           # Photo fetching and image processing
│           ├── __init__.py
│           ├── providers.py  # PhotoProvider URL resolver
│           ├── fetcher.py    # PhotoFetcher download manager
│           └── cropper.py    # crop_to_circle Pillow circular cropper
│
├── tests/                    # Comprehensive automated test suite
│   ├── test_engine.py        # Synchronous and async engine tests
│   ├── test_models.py        # Pydantic schema validation tests
│   ├── test_locales.py       # Regional provider tests (BD, IN, GB)
│   ├── test_photos.py        # Photo fetcher and circular cropper tests
│   ├── test_exporters.py     # JSON, CSV, and SQLite exporter tests
│   ├── test_edge_cases.py    # Critical edge-case tests (CRIT-01 to MED-04)
│   └── gui_app.py            # Standalone GUI development runner
│
├── .github/                  # CI/CD and automation workflows
│   └── workflows/
│       ├── ci.yml            # Multi-OS & Multi-Python test matrix
│       └── release.yml       # Automated PyPI & GitHub release pipeline
│
├── docs/                     # Production Developer Documentation Suite
├── notes/                    # Development-time tracking and dev logs
├── project/                  # Internal architecture archive & deep dives
│
├── pyproject.toml            # Hatchling build metadata and dependencies
├── LICENSE                   # Official MIT License
├── README.md                 # Public repository homepage
├── CHANGELOG.md              # Historical version release notes
├── SECURITY.md               # Security policy & synthetic data disclosures
├── CONTRIBUTING.md           # Developer contribution guide
└── SUPPORT.md                # Community support channels
```

---

## 🎯 Key Entry Points

### 1. Python Library Entry Point
* **Module:** `fakex` (`src/fakex/__init__.py`)
* **Exports:** `Fakex`, `AsyncFakex`, `Persona`, `Address`, `Contact`, `ProfessionalBio`, `PhotoDetails`, `GenderEnum`, `PhotoProviderEnum`, `export_csv`, `export_json`, `export_sqlite`.

### 2. Standalone CLI Executable
* **Console Script:** `fakex = "fakex.cli.app:app"`
* **Direct Execution:** `python -m fakex --help` (routed via `src/fakex/__main__.py`).

### 3. Desktop GUI Application
* **Command:** `fakex gui` or `python -m fakex.gui` or `python tests/gui_app.py`.
* **Engine:** Built with Python's standard `tkinter` and `ttk` with a custom flat design system and background worker threads.
