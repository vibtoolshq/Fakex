# Dependencies & License Compatibility

This document provides the exhaustive dependency inventory for `fakex` (`v0.2.1`), including package versions, license compatibility, and justification for each library.

---

## 📦 Direct Runtime Dependencies

| Package | Minimum Version | License | Justification |
| :--- | :--- | :--- | :--- |
| **`pydantic`** | `>=2.0.0` | MIT | High-performance schema validation, type safety, and serialization. |
| **`faker`** | `>=19.0.0` | MIT | Underlying synthetic data primitives and fallback internationalization. |
| **`httpx`** | `>=0.24.0` | BSD-3-Clause | Synchronous and asynchronous HTTP client for HD photo downloading. |
| **`typer`** | `>=0.9.0` | MIT | Type-driven CLI argument parsing, flags, and help screen generator. |
| **`rich`** | `>=13.0.0` | MIT | Terminal rendering engine for progress bars, spinners, and tables. |
| **`pillow`** | `>=10.0.0` | HPND | Image processing engine for antialiased circular avatar masking. |

---

## 🔧 Optional Extras Dependencies

| Extra Group | Package | Version | License | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **`dev`** | `pytest` | `>=7.0.0` | MIT | Test framework. |
| **`dev`** | `pytest-asyncio` | `>=0.21.0` | Apache-2.0 | Asynchronous test fixture orchestration. |
| **`dev`** | `ruff` | `>=0.1.0` | MIT / Apache-2.0 | Ultra-fast linter and code quality auditor. |

---

## ⚖️ License Compatibility Analysis

* **Fakex Core License:** MIT License (`Copyright (c) 2026 Vib Tools`).
* **Permissive Stack:** All direct and transitive runtime dependencies use permissive, OSI-approved open-source licenses (MIT, BSD-3-Clause, HPND, Apache-2.0).
* **Zero Copyleft Contamination:** Fakex contains zero GPL, AGPL, or restrictive copyleft dependencies. It is 100% safe for integration into proprietary commercial software, SaaS platforms, enterprise test suites, and internal QA infrastructure.

---

## CI-RECOVERY-01 dependency contract (candidate; acceptance pending)

Canonical package metadata declares `pydantic[email]>=2.0.0`: the email extra supplies email-validator for the existing EmailStr model field. Dev lint uses observed `ruff==0.17.6` and py310 target. This is not a full dependency lock or requirements.txt reconciliation (BL-04 deferred).
