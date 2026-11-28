# Local Development Environment Setup

This guide walks developers through setting up a local development environment to contribute to Fakex, build custom locale providers, or test new features.

---

## 🛠️ Prerequisites

* **Python:** `3.11` or `3.12` installed on your system.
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
*Accepted BASELINE-02 reference: 51 collected/passed per CI job, zero lint diagnostics; actual local results may differ.*

---

## CI-RECOVERY-01 environment clarification (accepted; historical)

Install the canonical editable dev package in an isolated environment. Its Pydantic email extra supports the existing EmailStr fields; Ruff is fixed to 0.17.6 for the observed CI contract. Headless Linux GUI testing needs a Tk-enabled selected interpreter, Xvfb and xauth; native Tk preflight is required on Windows/macOS. Accepted CI #46099618052 passed all nine jobs. DEP-01 candidate results remain pending.


---

## DEP-01 install paths

From the repository root in a clean virtual environment, `python -m pip install -r requirements.txt` delegates to the same editable development extra as `python -m pip install -e ".[dev]"`. For the accepted CI-version resolution on Python 3.10–3.12 and Linux/Windows/macOS, use `python -m pip install -c constraints-ci.txt -r requirements.txt` (or `python -m pip install -c constraints-ci.txt -e ".[dev]"`). CI explicitly uses observed pip 26.3 and verifies both paths independently. Public installation from package metadata is not pinned to CI constraints. Constraints are version pins, not an artifact hash lock or build-backend lock; unsupported environments are outside this CI evidence.


## Current support contract (2026-11-28)

Python 3.10 reached upstream end of life on 2026-10-01 and is retired from this development/release candidate. Package metadata requires Python >=3.11; the supported qualification matrix is Python 3.11 and 3.12 on Linux, Windows and macOS. Newer runtimes are not qualified by this matrix. Pillow >=13.0.0 and dnspython >=2.9.2 are required; the accepted 3.11/3.12 dependency inventories retain Pillow 13.0.0 and dnspython 2.9.2. Historical 3.10 results and security failures remain in Git/CI evidence, not current support claims. Corrective acceptance is pending; no production release is authorized.
