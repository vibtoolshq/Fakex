# Setup, Packaging & Development Internals

> **Scope:** Guide to setting up the development environment, packaging with Hatchling, testing harnesses, and Windows batch script mechanics.

---

## 🛠️ 1. Development Environment Setup

### Prerequisites:
- Python >=3.11 (current qualification matrix: 3.11/3.12)
- Git

### Cloning & Virtual Environment:
```bash
git clone https://github.com/your-org/fakex.git
cd fakex

# Create virtual environment
python -m venv .venv

# Activate on Windows (PowerShell):
.venv\Scripts\Activate.ps1

# Activate on Linux/macOS:
source .venv/bin/activate
```

---

## 📦 2. Packaging Mechanics (`pyproject.toml`)

Fakex adheres to modern PEP 517 / PEP 621 packaging standards using **Hatchling** as its build backend.

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "fakex"
version = "0.2.1"
...

[project.scripts]
fakex = "fakex.cli.app:app"

[tool.hatch.build.targets.wheel]
packages = ["src/fakex"]
```

### Editable Installation:
To develop locally while having the `fakex` command available globally in your environment:
```bash
pip install -e .
```
This maps `src/fakex` directly into `site-packages` using an editable `.pth` reference.

---

## 🧪 3. Test Runner Configuration

The test suite uses `pytest` and `pytest-asyncio`. In `pyproject.toml`:

```toml
[tool.pytest.ini_options]
pythonpath = ["src"]
testpaths = ["tests"]
asyncio_mode = "auto"
```

### Running Tests:
```bash
# Run all unit tests
pytest

# Verbose execution with timing
pytest tests/ -v
```

---

## 🪟 4. Windows Batch Launcher Mechanics (`tests/run_test_app.bat`)

The double-click batch file enables zero-friction GUI launches on Windows machines:

```bat
@echo off
title Fakex Studio - Live Persona & Bio-Data Lab
...
cd /d "%~dp0"
set PYTHONPATH=%~dp0..\src;%PYTHONPATH%
python gui_app.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [ERROR] Fakex Studio encountered an issue while running.
    pause
)
```

### Technical Details:
- `%~dp0`: Resolves to the absolute path of the directory containing the batch script, ensuring the script behaves identically regardless of how or where it was invoked.
- `set PYTHONPATH=%~dp0..\src;%PYTHONPATH%`: Guarantees that `fakex` is always discoverable even if the user has not run `pip install -e .`.
- `pause` on failure: Prevents the Windows command prompt from instantly disappearing if Python raises an unhandled exception.



---

## DEP-01 development dependency entry points

From the repository root in a clean virtual environment, `python -m pip install -r requirements.txt` delegates to the same editable development extra as `python -m pip install -e ".[dev]"`. For the accepted CI-version resolution on Python 3.10–3.12 and Linux/Windows/macOS, use `python -m pip install -c constraints-ci.txt -r requirements.txt` (or `python -m pip install -c constraints-ci.txt -e ".[dev]"`). CI explicitly uses observed pip 26.3 and verifies both paths independently. Public installation from package metadata is not pinned to CI constraints. Constraints are version pins, not an artifact hash lock or build-backend lock; unsupported environments are outside this CI evidence. DEP-01 (2026-11-28): BL-04 only; candidate acceptance PENDING. requirements.txt delegates to editable .[dev]; public pyproject.toml unchanged. constraints-ci.txt captures the accepted CI #46099618052 pip freeze inventory, excluding editable Fakex (checked separately at 0.2.1) and default pip-freeze bootstrap exclusions. Pip 26.3 explicitly pinned as observed; build isolation/backend artifacts are not locked. Four version splits (annotated-doc, dnspython, Pillow, Typer), three Python 3.10-only packages (backports-asyncio-runner, exceptiongroup, tomli), and two Windows-only packages (colorama, tzdata). Exact expected inventory per clean environment: Linux/macOS 31 on 3.10, 28 on 3.11/3.12; Windows 33 on 3.10, 30 on 3.11/3.12. All nine source inventories independently compared to generated markers before CI; no speculative dependency upgrade. Two independent venv installs with -c constraints-ci.txt, canonical -e .[dev] and -r requirements.txt; both pip check, editable import, pip version and exact full pip-freeze package set/version validation. Preserve existing matrix, lint, Tk, tests and CLI gates; old CI-RECOVERY-01 branch-specific evidence conditions unchanged. One PR CI only, 50 test definitions / 51 collected cases, exact source/test/metadata identity. No hash lock, wheel/sdist acceptance, security certification or production release authority.


## FINAL-HARDEN-01 candidate — implementation, acceptance pending

FINAL-FIX-01 main closure d9f00dcce8f726cd7522ec9e6eb898e66877fdfb / ab2f49cf0756c5158eb18c403c2e6f8860c9b381, #46110630454 9/9 PASS, #46110375464 independent 3/3 PASS and A/B causality verified for new environment workflow failure; historical native root cause UNKNOWN accepted as documented residual risk. BL-04–08 closed. BL-09–10 candidate: fixed seven missing docs manifest entries; bounded image pipeline now rejects non-identity HTTP content encoding before decoded buffer (resource boundary; preserve image formats/fallback); explicit build-tool constraints and original 62 regression cases retained with four additive security/manifest/release-contract checks; release workflow tag push auto-publication replaced by explicit dispatch, final successful main qualification, exact provenance/tag/sha and verified artifacts; non-publishing qualification verifies wheel/sdist source identity, Twine, installed SDK/CLI/GUI, bounded stability, actual dependency security and external provider behavior. Current main unprotected; connector has no branch-protection mutation action and PC is read-only, governance gate remains OPEN until authorized admin action/evidence. No blind runtime dependency changes, release, tag, deployment or GitLab mutation. Candidate CI pending. Build constraints are version pins, not full hash lock. No production-ready claim.


## FINAL-HARDEN-01 corrective candidate — Python 3.10 EOL security closure (2026-11-28)

Canonical main d9f00dcce8f726cd7522ec9e6eb898e66877fdfb / ab2f49cf0756c5158eb18c403c2e6f8860c9b381 remains accepted FINAL-FIX-01 baseline (main CI #46110630454); BL-04–08 closed with documented historical native residual risk. Candidate predecessor ae656d1d3c97b54717e6022faa1846681855d8e9 / 0ba7a09b7ff2823dce78205e0c0afc9bbe998a33: #46111114215 594/594 regressions, #46111114315 9/12 qualification jobs. On all three Python 3.10 platforms, installed audit reports identify Pillow 12.3.0 (42 advisory records) and dnspython 2.8.0 (2 records); compatible official patched releases require >=3.11. Historical failure artifacts and source evidence preserved at PR #5 comment 7234574887. Explicit user-authorized support contract retirement (Python 3.10 upstream EOL 2026-10-01), minimum >=3.11, tested matrix 3.11/3.12 on three OSes; require Pillow>=13.0.0 and dnspython>=2.9.2 in distribution metadata, retain known 3.11/3.12 pins, update CI and documentation. No application source changes; all 66 test cases/assertions retained, additional metadata assertions in existing distribution test and build/installed qualification. Historical Windows diagnostics workflow remains unchanged and branch-specific, not a current support declaration. Source findings: S311 x3 mock RNG noncryptographic; S608 x1 SQLite escaped identifiers and bound parameters, tested; S606/S603/S607 x5 local OS file-open and trusted PATH boundary, no confirmed application injection, no blanket suppression. Prior scanner output preserved and new audit required. Build constraints are version pins not a complete artifact hash lock. Governance blocker: available authenticated CLI accounts all return admin=false/push=false; main unprotected, no release environment, no rulesets. GitHub connector lacks required admin/dispatch actions. No permission bypass; merge blocked until owner configures protection and final dispatch is authorized/possible. Corrective CI acceptance PENDING. Version 0.2.1 unchanged, no tag/release/deployment/GitLab mutation.
