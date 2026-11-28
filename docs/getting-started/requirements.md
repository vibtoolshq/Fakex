# System Requirements & Dependencies

This document provides the exhaustive runtime, hardware, and environment specifications required to build, run, and integrate the `fakex` package (`v0.2.1`).

---

## 🐍 Python Runtime Specifications

Fakex is engineered and strictly typed for modern Python environments. It utilizes Pydantic v2 type annotations and PEP 604 union operators (`Path | str`).

| Runtime | Support Status | Notes |
| :--- | :--- | :--- |
| **Python 3.12** | **Tier 1 (Recommended)** | Primary development and CI baseline. Fastest execution. |
| **Python 3.11** | **Tier 1 (Fully Supported)** | Verified across Linux, macOS, and Windows CI matrices. |
| **Python 3.10** | **Retired (EOL)** | Not supported by current package metadata. Historical results retained. |
| **Python <= 3.9**| **Unsupported** | Unsupported due to missing Pydantic v2 modern union syntax and standard library features. |

---

## 💻 Operating System Support

| Platform | Support Tier | Test Verification |
| :--- | :--- | :--- |
| **Linux (x86_64 / aarch64)** | Tier 1 (Production) | Ubuntu 22.04 LTS / 24.04 LTS via GitHub Actions. |
| **Microsoft Windows (x64)** | Tier 1 (Production) | Windows 10 / 11 and Windows Server via GitHub Actions. |
| **Apple macOS (Apple Silicon / Intel)** | Tier 1 (Production) | macOS 13 (Ventura) and macOS 14 (Sonoma) via GitHub Actions. |

> [!NOTE]
> The Fakex CLI and core generation engine run headlessly in all environments (including Docker containers and CI runners). The optional desktop application (`fakex gui` or `python tests/gui_app.py`) requires standard Tkinter bindings (`python3-tk` on Debian/Ubuntu).

---

## 📦 Runtime Dependencies Matrix

All dependencies are defined in `pyproject.toml` and are automatically resolved during installation:

| Dependency | Minimum Version | Exact Purpose in Fakex |
| :--- | :--- | :--- |
| **`pydantic[email]`** | `>=2.0.0` | Core schema validation, serialization, and type-safety (`Persona`, `Address`, `Contact`, `ProfessionalBio`). |
| **`faker`** | `>=19.0.0` | Base locale provider primitives and fallback synthetic data generation. |
| **`httpx`** | `>=0.24.0` | High-performance asynchronous and synchronous HTTP client for fetching HD profile portraits. |
| **`typer`** | `>=0.9.0` | Modern, type-safe command-line interface engine powering the `fakex` CLI. |
| **`rich`** | `>=13.0.0` | Terminal rendering engine for interactive progress bars, tables, spinners, and formatted output. |
| **`pillow`** | `>=13.0.0` | Image processing engine for antialiased circular avatar masking (`crop_to_circle`, `--crop-circle`). |
| **`dnspython`** | `>=2.9.2` | DNS dependency security floor for email validation. |

---

## 🔧 Optional Dependency Groups (Extras)

Fakex defines optional extras for specialized development and testing workflows:

### 1. `dev` (Testing & Linting)
Includes developer tools for local development, test execution, and static code quality auditing:
* `pytest>=7.0.0`: Primary unit and edge-case testing framework.
* `pytest-asyncio>=0.21.0`: Async fixture support for testing `AsyncFakex`.
* `ruff==0.17.6`: High-speed linter and code quality enforcer.

Install via:
```bash
pip install -e ".[dev]"
```

Mimesis is no longer a declared extra or development dependency.

---

## ⚙️ Hardware & Network Prerequisites

* **Memory (RAM):** 
  - Standard generation (`photo_source="none"`): < 50 MB RAM.
  - Concurrent photo batching (1,000 photos with HTTPX): ~200 MB RAM.
* **Disk Space:**
  - Package installation footprint: ~15 MB.
  - Photo downloads: ~100 KB – 150 KB per cached image (JPEG/PNG/WebP).
* **Network Access:**
  - Required ONLY when `photo_source` is set to `"real"`, `"ai"`, `"pravatar"`, or `"dice"`.
  - Offline-first: When `photo_source="none"`, Fakex runs 100% offline with zero outbound network calls in under 5 milliseconds.

---

## CI-RECOVERY-01 requirements clarification (accepted; historical)

Canonical package installation includes Pydantic's email extra for EmailStr validation. The dev extra fixes Ruff to the observed 0.17.6 version, targeting Python 3.10. Actual Tk support must be provided for the selected Python interpreter, not merely a system Tk package. Linux headless GUI tests require Xvfb and xauth; Windows/macOS use native Tk. No version/support-range change.


---

## DEP-01 reproducible development setup

From the repository root in a clean virtual environment, `python -m pip install -r requirements.txt` delegates to the same editable development extra as `python -m pip install -e ".[dev]"`. For the accepted CI-version resolution on Python 3.10–3.12 and Linux/Windows/macOS, use `python -m pip install -c constraints-ci.txt -r requirements.txt` (or `python -m pip install -c constraints-ci.txt -e ".[dev]"`). CI explicitly uses observed pip 26.3 and verifies both paths independently. Public installation from package metadata is not pinned to CI constraints. Constraints are version pins, not an artifact hash lock or build-backend lock; unsupported environments are outside this CI evidence.


## Current support contract (2026-11-28)

Python 3.10 reached upstream end of life on 2026-10-01 and is retired from this development/release candidate. Package metadata requires Python >=3.11; the supported qualification matrix is Python 3.11 and 3.12 on Linux, Windows and macOS. Newer runtimes are not qualified by this matrix. Pillow >=13.0.0 and dnspython >=2.9.2 are required; the accepted 3.11/3.12 dependency inventories retain Pillow 13.0.0 and dnspython 2.9.2. Historical 3.10 results and security failures remain in Git/CI evidence, not current support claims. Corrective acceptance is pending; no production release is authorized.
