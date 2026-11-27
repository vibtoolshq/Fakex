# Setup, Packaging & Development Internals

> **Scope:** Guide to setting up the development environment, packaging with Hatchling, testing harnesses, and Windows batch script mechanics.

---

## 🛠️ 1. Development Environment Setup

### Prerequisites:
- Python 3.10+ (tested up to Python 3.12.8)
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

