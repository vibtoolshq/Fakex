# Modules Reference

This document maps the complete module hierarchy of the `fakex` package (`src/fakex/`), distinguishing public APIs from internal subpackages.

---

## 🗺️ Module Hierarchy Overview

```
fakex/
├── __init__.py           # Root package namespace & public exports (__all__)
├── __main__.py           # Package executable entry point (python -m fakex)
├── engine.py             # Synchronous generation engine (class Fakex)
├── async_engine.py       # Asynchronous generation engine (class AsyncFakex)
├── models.py             # Pydantic v2 schemas and enumerations
├── gui.py                # Desktop GUI application (Fakex Studio)
│
├── cli/                  # Command-line interface package
│   ├── __init__.py       # CLI package init
│   ├── app.py            # Typer application & CLI commands
│   └── display.py        # Rich console and terminal preview tables
│
├── exporters/            # Data formatting and database seeding package
│   ├── __init__.py       # Exporter public re-exports
│   ├── json_exporter.py  # JSON serialization exporter
│   ├── csv_exporter.py   # Flat CSV tabular exporter
│   └── sqlite_exporter.py# Direct SQLite database exporter
│
├── locales/              # Cultural & geographic localization package
│   ├── __init__.py       # Locales package init
│   ├── base.py           # BaseLocaleProvider abstract base class
│   ├── registry.py       # LocaleRegistry and GenericFakerLocaleProvider
│   ├── bd.py             # BangladeshLocaleProvider (bn_BD)
│   ├── in_locale.py      # IndiaLocaleProvider (hi_IN)
│   └── gb.py             # UKLocaleProvider (en_GB)
│
└── photos/               # Profile picture fetching & processing package
    ├── __init__.py       # Photos package init
    ├── providers.py      # PhotoProvider candidate URL resolver
    ├── fetcher.py        # PhotoFetcher (sync & async downloads + validation)
    └── cropper.py        # crop_to_circle Pillow alpha-masking utility
```

---

## 📦 Module Descriptions

### `fakex`
* **Import:** `import fakex` or `from fakex import ...`
* **Purpose:** Root namespace exposing high-level entry points (`Fakex`, `AsyncFakex`), models (`Persona`, `Address`, etc.), and exporters (`export_json`, `export_csv`, `export_sqlite`).

### `fakex.engine`
* **Import:** `from fakex.engine import Fakex`
* **Purpose:** Implements synchronous persona generation, age calculation logic, memory-efficient streaming, and single-thread batching.

### `fakex.async_engine`
* **Import:** `from fakex.async_engine import AsyncFakex`
* **Purpose:** Implements non-blocking concurrent generation and photo downloading using `asyncio` and `httpx`.

### `fakex.models`
* **Import:** `from fakex.models import Persona, Address, Contact, ProfessionalBio, PhotoDetails, GenderEnum, PhotoProviderEnum`
* **Purpose:** Contains all Pydantic v2 data models, validation constraints, and enums.

### `fakex.exporters`
* **Import:** `from fakex.exporters import export_json, export_csv, export_sqlite`
* **Purpose:** Formatting and database output engines.

### `fakex.locales`
* **Import:** `from fakex.locales.registry import LocaleRegistry`
* **Purpose:** Contains specialized regional providers, seed isolation logic, dynamic locale resolution, and provider unregistration (`LocaleRegistry.unregister_provider`) for test fixtures and dynamic teardown.

### `fakex.photos`
* **Import:** `from fakex.photos.cropper import crop_to_circle`
* **Purpose:** Portrait catalog management, HTTP download pipeline with magic-byte validation, and circular avatar image processing.

### `fakex.cli`
* **Import:** `from fakex.cli.app import app`
* **Purpose:** Typer CLI commands (`generate`, `locales`, `version`, `gui`).
