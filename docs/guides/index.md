# Developer Guides

This section provides in-depth, task-oriented guides for software architects, backend engineers, QA automation specialists, and developer tooling maintainers integrating Fakex.

---

## 📑 Guides Overview

1. [Basic Usage Guide](basic-usage.md)
   - Synchronous generation lifecycle, streaming generation for memory efficiency, gender filtering, age boundary logic, and Pydantic serialization (`model_dump`, `model_dump_json`).
2. [Advanced Usage Guide](advanced-usage.md)
   - High-concurrency async generation with `AsyncFakex`, connection pooling, chunked batching execution, photo download waterfall fallback, magic-byte inspection, and antialiased circular avatar cropping.
3. [Configuration & Localization Guide](configuration.md)
   - Deterministic seeding with CRC32 fallback, locale architecture, deep localized providers (`bn_BD`, `hi_IN`, `en_GB`), and custom output paths.
4. [Framework & Tool Integration Guide](integration.md)
   - End-to-end integration patterns for:
     - SQLite Database Seeding
     - Django ORM Model Seeding
     - SQLAlchemy / Alembic Database Fixtures
     - Playwright E2E Browser Testing (File upload & form automation)
     - Selenium WebDriver Testing
     - FastAPI Mock API endpoints
