# Fakex Developer Documentation Portal

Welcome to the official developer documentation for **Fakex** (`v0.2.1`) — the high-performance synthetic persona and mock bio-data generator engineered by **[Vib Tools](https://vib.tools/)** for software architects, backend developers, QA automation engineers, and DevOps specialists.

---

## 🧭 Documentation Portal Navigation

```
docs/
├── getting-started/       # Onboarding, requirements, installation, and quickstart
├── guides/                # Task-oriented guides: basic, advanced, config, integrations
├── api/                   # Comprehensive public API reference (classes, functions, types, exceptions)
├── architecture/          # Architecture blueprints, codebase structure, execution flows, internals
├── reference/             # CLI reference, configuration, dependencies, compatibility, glossary
├── development/           # Local setup, testing, debugging, contributing, release process
└── help/                  # Troubleshooting guide and frequently asked questions
```

---

## 📂 Section Directory

### 🚀 1. [Getting Started](getting-started/index.md)
* [System Requirements](getting-started/requirements.md): Supported Python versions (`3.11–3.12`), OS support, and optional dependency extras.
* [Installation Guide](getting-started/installation.md): Installation via `pip`, `uv`, `pipx`, `poetry`, source checkout, and build verification.
* [Quickstart Guide](getting-started/quickstart.md): 5-minute executable examples for synchronous generation, async batching, SQLite seeding, and CLI commands.

### 📖 2. [Developer Guides](guides/index.md)
* [Basic Usage Guide](guides/basic-usage.md): The synchronous lifecycle, streaming generation, boundary safeguards, and Pydantic serialization.
* [Advanced Usage & Concurrency](guides/advanced-usage.md): Asynchronous batching with `AsyncFakex`, connection pooling, magic-byte inspection, and circular avatar cropping.
* [Configuration & Localization](guides/configuration.md): Deterministic seeding, locale architecture, specialized regional providers (`bn_BD`, `hi_IN`, `en_GB`).
* [Framework Integrations](guides/integration.md): Copy-pasteable recipes for SQLite, Playwright E2E, Selenium, Django ORM, SQLAlchemy, and FastAPI.

### 🏛️ 3. [Public API Reference](api/index.md)
* [Modules Reference](api/modules.md): Complete module hierarchy and package boundary definitions.
* [Classes Reference](api/classes.md): Signatures, methods, and lifecycle for `Fakex`, `AsyncFakex`, `PhotoFetcher`, `PhotoProvider`, etc.
* [Functions Reference](api/functions.md): Standalone utilities: `export_json`, `export_csv`, `export_sqlite`, `crop_to_circle`, `is_valid_image`.
* [Types & Models Reference](api/types.md): Pydantic v2 schemas: `Persona`, `Address`, `Contact`, `ProfessionalBio`, `PhotoDetails`, Enums.
* [Exceptions Reference](api/exceptions.md): Exception hierarchies, failure conditions, boundary sanitization, and automatic fallbacks.

### 📐 4. [Architecture & Systems](architecture/overview.md)
* [Architecture Overview](architecture/overview.md): High-level system design, separation of concerns, and Mermaid architecture diagrams.
* [Codebase Structure](architecture/codebase-structure.md): Comprehensive package layout, entry points, and responsibilities.
* [Execution Flow & Lifecycles](architecture/execution-flow.md): Sequence diagrams for synchronous, asynchronous, and database export flows.
* [Internal Systems & Algorithms](architecture/internal-systems.md): Binary magic-byte validation, CRC32 seed hashing, supersampled Lanczos circular cropping.

### 📑 5. [Technical Reference](reference/index.md)
* [Configuration & CLI Reference](reference/configuration.md): CLI flags, options, defaults, and constructor parameter matrices.
* [Dependencies & Licensing](reference/dependencies.md): Dependency tree, version constraints, and MIT license compatibility.
* [Compatibility Reference](reference/compatibility.md): Platform matrix, headless vs desktop execution, Docker environments.
* [Technical Glossary](reference/glossary.md): Clear definitions for synthetic personas, seeding, magic bytes, supersampling, and more.

### 🛠️ 6. [Development & Maintenance](development/local-setup.md)
* [Local Development Setup](development/local-setup.md): Cloning, virtual environments, and editable installation (`pip install -e ".[dev]"`).
* [Testing & Quality Assurance](development/testing.md): Automated testing with `pytest`, test categories, and edge-case testing philosophy.
* [Debugging & Diagnostics](development/debugging.md): Model inspection, photo pipeline isolation, and CLI troubleshooting.
* [Contributing Guide](development/contributing.md): Code style, Ruff linting rules, and pull request checklist.
* [Release Process](development/release-process.md): SemVer strategy, GitHub Actions CI/CD, and PyPI publishing automation.

### 🆘 7. [Help & Support](help/troubleshooting.md)
* [Troubleshooting Guide](help/troubleshooting.md): Solutions for Pillow dependencies, invalid locales, network timeouts, and Docker issues.
* [Frequently Asked Questions (FAQ)](help/faq.md): Compliance (GDPR/HIPAA), generation throughput, custom locales, and database formats.

---

## 🎨 Interactive Desktop Studio Guide
* [Fakex Studio Desktop GUI Guide](gui-user-guide.md): Visual user guide for the Tkinter desktop GUI studio.
