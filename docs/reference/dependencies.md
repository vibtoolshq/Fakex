# Dependencies & License Compatibility

This document provides the exhaustive dependency inventory for `fakex` (`v0.2.1`), including package versions, license compatibility, and justification for each library.

---

## 📦 Direct Runtime Dependencies

| Package | Minimum Version | License | Justification |
| :--- | :--- | :--- | :--- |
| **`pydantic[email]`** | `>=2.0.0` | MIT (Pydantic) | Schema validation, serialization and EmailStr support via email-validator. |
| **`faker`** | `>=19.0.0` | MIT | Underlying synthetic data primitives and fallback internationalization. |
| **`httpx`** | `>=0.24.0` | BSD-3-Clause | Synchronous and asynchronous HTTP client for HD photo downloading. |
| **`typer`** | `>=0.9.0` | MIT | Type-driven CLI argument parsing, flags, and help screen generator. |
| **`rich`** | `>=13.0.0` | MIT | Terminal rendering engine for progress bars, spinners, and tables. |
| **`pillow`** | `>=13.0.0` | HPND | Image processing engine for antialiased circular avatar masking. |
| **`dnspython`** | `>=2.9.2` | ISC | Security minimum for email-validation DNS dependency. |

---

## 🔧 Optional Extras Dependencies

| Extra Group | Package | Version | License | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **`dev`** | `pytest` | `>=7.0.0` | MIT | Test framework. |
| **`dev`** | `pytest-asyncio` | `>=0.21.0` | Apache-2.0 | Asynchronous test fixture orchestration. |
| **`dev`** | `ruff` | `==0.17.6` | MIT / Apache-2.0 | Ultra-fast linter and code quality auditor. |

---

## ⚖️ License Compatibility Analysis

* **Fakex Core License:** MIT License (`Copyright (c) 2026 Vib Tools`).
* **Permissive Stack:** All direct and transitive runtime dependencies use permissive, OSI-approved open-source licenses (MIT, BSD-3-Clause, HPND, Apache-2.0).
* **Zero Copyleft Contamination:** Fakex contains zero GPL, AGPL, or restrictive copyleft dependencies. It is 100% safe for integration into proprietary commercial software, SaaS platforms, enterprise test suites, and internal QA infrastructure.

---

## CI-RECOVERY-01 dependency contract (accepted; historical)

Canonical package metadata declares `pydantic[email]>=2.0.0`: the email extra supplies email-validator for the existing EmailStr model field. Dev lint uses observed `ruff==0.17.6` and py310 target. This is not a full dependency lock or requirements.txt reconciliation (BL-04 deferred).


---

## DEP-01 development constraints

From the repository root in a clean virtual environment, `python -m pip install -r requirements.txt` delegates to the same editable development extra as `python -m pip install -e ".[dev]"`. For the accepted CI-version resolution on Python 3.10–3.12 and Linux/Windows/macOS, use `python -m pip install -c constraints-ci.txt -r requirements.txt` (or `python -m pip install -c constraints-ci.txt -e ".[dev]"`). CI explicitly uses observed pip 26.3 and verifies both paths independently. Public installation from package metadata is not pinned to CI constraints. Constraints are version pins, not an artifact hash lock or build-backend lock; unsupported environments are outside this CI evidence. Mimesis is not a declared extra. The current phase does not independently audit transitive licenses or certify security; historical license claims are not a new acceptance.


## FINAL-HARDEN-01 candidate build and security controls

`constraints-build.txt` adds explicit build-backend/frontend and qualification-tool version constraints; pip's build-constraint option is used for isolated builds. Runtime dependency metadata and accepted CI runtime pins are unchanged. Build and audit tooling is isolated from application installs, resolved inventories retained, and security scans cover actual installed third-party dependencies. This is a version-constrained build, not a complete hash lock or a guarantee of zero future advisories. Qualification is pending.


## Current support contract (2026-11-28)

Python 3.10 reached upstream end of life on 2026-10-01 and is retired from this development/release candidate. Package metadata requires Python >=3.11; the supported qualification matrix is Python 3.11 and 3.12 on Linux, Windows and macOS. Newer runtimes are not qualified by this matrix. Pillow >=13.0.0 and dnspython >=2.9.2 are required; the accepted 3.11/3.12 dependency inventories retain Pillow 13.0.0 and dnspython 2.9.2. Historical 3.10 results and security failures remain in Git/CI evidence, not current support claims. Corrective acceptance is pending; no production release is authorized.
