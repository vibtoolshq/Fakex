# Getting Started with Fakex

Welcome to the **Fakex Developer Onboarding & Getting Started Guide**. Fakex is a production-grade Python library, CLI utility, and developer SDK engineered for generating 100% synthetic, type-safe mock personas and realistic professional bio-data for database seeding, automated testing, browser E2E workflows, and UI prototyping.

---

## 🧭 Navigation Roadmap

The Getting Started suite is divided into focused technical guides to get you from zero to executing your first synthetic data pipeline:

1. [System Requirements](requirements.md)
   - Runtime dependencies, supported Python versions (`>=3.11`), operating system support, and optional dependency extras.
2. [Installation Guide](installation.md)
   - Detailed instructions for installing Fakex using `pip`, `pipx`, `poetry`, `uv`, editable local development checkouts, and wheel verification.
3. [Quickstart Guide](quickstart.md)
   - 5-minute code recipes covering minimal synchronous generation, async high-throughput batching, direct SQLite seeding, and CLI commands.

---

## ⚡ What Makes Fakex Different for Developers?

| Feature | Standard Dummy Generators | Fakex Engine (`v0.2.1`) |
| :--- | :--- | :--- |
| **Data Schema** | Unstructured loose dictionaries | Strictly typed Pydantic v2 Models (`Persona`, `Address`, `Contact`, `Bio`) |
| **Profile Photos** | Fake placeholders or broken links | Crystal-clear 800x800 HD studio portraits, AI faces, or DiceBear avatars |
| **Avatar Processing**| Manual image editing required | Automated Pillow-based circular avatar cropping (`crop_to_circle`, `--crop-circle`) |
| **Database Seeding** | Manual SQL insert scripts | Native zero-dependency SQLite exporter (`export_sqlite`) with automatic table creation & indexing |
| **Deep Localization**| Generic translated strings | Custom rule-based providers with realistic carrier prefixes and administrative divisions (`bn_BD`, `hi_IN`, `en_GB`) |
| **Execution Speed** | Synchronous only | Dual-mode: Synchronous streaming + Async HTTPX concurrent batching |
| **Privacy Compliance**| Questionable origin | 100% synthetic mock data complying with GDPR, CCPA, and HIPAA test constraints |

---

## 🚀 Instant CLI Run (Zero Installation)

If you have `uv` installed, run Fakex instantly without pre-installing into your global Python environment:

```bash
uvx fakex generate --count 5 --locale en_US --output users.json
```

Or install globally as an isolated CLI utility via `pipx`:

```bash
pipx install fakex
fakex --help
```

---

## 📚 Next Steps

* Ready to install? Head over to the [Installation Guide](installation.md).
* Need immediate code snippets? Jump directly to the [Quickstart Guide](quickstart.md).
* Exploring framework integrations? Check out the [Integration Guides](../guides/integration.md).
