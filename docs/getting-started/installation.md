# Installation Guide

This guide covers all supported methods for installing, upgrading, and verifying the `fakex` package in your development environment, testing pipelines, and CI/CD runners.

---

## 📦 Standard Installation via PyPI

The simplest way to install Fakex is directly from the Python Package Index ([PyPI](https://pypi.org/project/fakex/)):

```bash
pip install --upgrade fakex
```

### Installing with Specific Package Managers

#### Using `uv` (Fastest Python Package Manager)
```bash
# Add to an active project
uv add fakex

# Or install into the current virtual environment
uv pip install fakex
```

#### Using `poetry`
```bash
poetry add fakex
```

#### Using `pipenv`
```bash
pipenv install fakex
```

---

## 🛠️ Standalone Global CLI Installation (`pipx`)

If you want to use the `fakex` command-line utility globally on your machine without polluting your project virtual environments, install it via [`pipx`](https://pypa.github.io/pipx/):

```bash
pipx install fakex
```

After installation, the `fakex` binary will be available directly on your system `PATH`:

```bash
fakex --help
```

To upgrade later:
```bash
pipx upgrade fakex
```

---

## 🚀 Instant Zero-Install Execution (`uvx`)

You can execute the Fakex CLI immediately without installing anything into your global Python environment:

```bash
uvx fakex generate --count 10 --locale bn_BD --output bengali_users.json
```

---

## 🧑‍💻 Installing for Local Development (Editable Mode)

If you plan to contribute to Fakex, build custom locale providers, or test bleeding-edge changes:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/vibtoolshq/fakex.git
   cd fakex
   ```

2. **Create and activate a virtual environment:**
   ```bash
   # On Linux/macOS
   python3 -m venv .venv
   source .venv/bin/activate

   # On Windows (PowerShell)
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. **Install in editable mode with development dependencies:**
   ```bash
   pip install -e ".[dev]"
   ```

4. **Verify the test suite passes:**
   ```bash
   pytest tests/ -v
   ruff check src/ tests/
   ```

---

## 🏗️ Building & Installing from Source Wheel

To package and install Fakex as a standalone wheel:

```bash
# Install build tool
pip install build

# Build sdist and wheel
python -m build

# Install the built wheel
pip install dist/fakex-0.2.1-py3-none-any.whl
```

---

## 🔍 Verification of Successful Installation

Verify that Fakex is correctly installed and accessible:

### 1. Verify via Python Interpreter
```bash
python -c "import fakex; print(fakex.__version__, fakex.__all__)"
```
*Expected Output:*
```text
0.2.1 ['Fakex', 'AsyncFakex', 'Persona', 'Address', 'Contact', 'ProfessionalBio', 'PhotoDetails', 'GenderEnum', 'PhotoProviderEnum', 'export_csv', 'export_json', 'export_sqlite', '__version__']
```

### 2. Verify via CLI Command
```bash
fakex version
```
*Expected Output:*
```text
Fakex version 0.2.1 🎭⚡
```

### 3. Verify Offline Generation
```bash
fakex generate --count 1 --no-preview
```

---

## 🗑️ Uninstallation

To completely remove Fakex and its dependencies:

```bash
pip uninstall fakex
```
Or if installed via `pipx`:
```bash
pipx uninstall fakex
```


---

## Development installation parity (DEP-01)

From the repository root in a clean virtual environment, `python -m pip install -r requirements.txt` delegates to the same editable development extra as `python -m pip install -e ".[dev]"`. For the accepted CI-version resolution on Python 3.10–3.12 and Linux/Windows/macOS, use `python -m pip install -c constraints-ci.txt -r requirements.txt` (or `python -m pip install -c constraints-ci.txt -e ".[dev]"`). CI explicitly uses observed pip 26.3 and verifies both paths independently. Public installation from package metadata is not pinned to CI constraints. Constraints are version pins, not an artifact hash lock or build-backend lock; unsupported environments are outside this CI evidence.


## Current support contract (2026-11-28)

Python 3.10 reached upstream end of life on 2026-10-01 and is retired from this development/release candidate. Package metadata requires Python >=3.11; the supported qualification matrix is Python 3.11 and 3.12 on Linux, Windows and macOS. Newer runtimes are not qualified by this matrix. Pillow >=13.0.0 and dnspython >=2.9.2 are required; the accepted 3.11/3.12 dependency inventories retain Pillow 13.0.0 and dnspython 2.9.2. Historical 3.10 results and security failures remain in Git/CI evidence, not current support claims. Corrective acceptance is pending; no production release is authorized.
