# Local Development Environment Setup

This guide walks developers through setting up a local development environment to contribute to Fakex, build custom locale providers, or test new features.

---

## 🛠️ Prerequisites

* **Python:** `3.10`, `3.11`, or `3.12` installed on your system.
* **Git:** Installed and configured.
* **Optional:** `uv` (recommended for high-speed package management).

---

## 🚀 Step-by-Step Setup

### 1. Clone the Repository
```bash
git clone https://github.com/vibtoolshq/fakex.git
cd fakex
```

### 2. Create and Activate a Virtual Environment

#### Standard Python `venv`:
```bash
# On Linux / macOS:
python3 -m venv .venv
source .venv/bin/activate

# On Windows (PowerShell):
python -m venv .venv
.venv\Scripts\Activate.ps1
```

#### Using `uv`:
```bash
uv venv
# On Linux / macOS:
source .venv/bin/activate
# On Windows:
.venv\Scripts\Activate.ps1
```

### 3. Install Development Dependencies in Editable Mode
```bash
pip install -e ".[dev]"
```
This installs `fakex` in editable mode (`-e`), meaning any changes made to files in `src/fakex/` immediately reflect in your Python environment without requiring reinstallation.

### 4. Verify Local Installation
```bash
# Verify unit tests
pytest tests/ -v

# Verify code formatting and linting
ruff check src/ tests/

# Verify CLI binary is linked
fakex version
```
*Expected: 28/28 tests passing, 0 linter errors.*

---

## CI-RECOVERY-01 environment clarification (candidate; acceptance pending)

Install the canonical editable dev package in an isolated environment. Its Pydantic email extra supports the existing EmailStr fields; Ruff is fixed to 0.17.6 for the observed CI contract. Headless Linux GUI testing needs a Tk-enabled selected interpreter, Xvfb and xauth; native Tk preflight is required on Windows/macOS. The CI workflow defines the proposed verification, not a claim of accepted runtime results.
