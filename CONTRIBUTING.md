# Contributing to Fakex

Thank you for your interest in contributing to **Fakex**! As an open-source project maintained by **[Vib Tools](https://vib.tools/)**, we welcome contributions from developers, QA specialists, and automation engineers worldwide.

---

## 📜 Code of Conduct

By participating in this project, you agree to abide by our [Code of Conduct](CODE_OF_CONDUCT.md). Please report unacceptable behavior to [support@vibtools.io](mailto:support@vibtools.io).

---

## 🛠️ Development Setup

1. **Fork and Clone the Repository:**
   ```bash
   git clone https://github.com/your-username/fakex.git
   cd fakex
   ```

2. **Create a Virtual Environment:**
   ```bash
   python -m venv .venv
   # Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   # Linux/macOS:
   source .venv/bin/activate
   ```

3. **Install Dependencies in Editable Mode:**
   ```bash
   pip install -e ".[dev]"
   ```

4. **Verify Tests:**
   ```bash
   pytest
   ```

---

## 🚀 Contribution Workflow

1. **Check Existing Issues:** Before writing code, search our [Issue Tracker](https://github.com/vibtoolshq/fakex/issues) to avoid duplicate work.
2. **Create a Feature Branch:**
   ```bash
   git checkout -b feature/my-awesome-improvement
   ```
3. **Follow Architectural Conventions:**
   - Adhere strictly to the three-tier documentation structure described in [AGENTS.md](AGENTS.md).
   - Any new model must be strictly typed using Pydantic v2.
   - Any new locale must inherit from `BaseLocaleProvider` in `src/fakex/locales/base.py`.
   - Never commit API keys or credentials.
4. **Run Tests & Linters:**
   ```bash
   pytest tests/ -v
   ```
5. **Commit with Clear Messages:**
   - Use conventional commit formats:
     - `feat: add Indian mobile number validation to hi_IN`
     - `fix: resolve thumbnail antialiasing in Fakex Studio`
     - `docs: update Playwright upload code recipes`
6. **Submit a Pull Request:** Open a PR against the `main` branch using our pull request template.

---

## 🏢 Questions & Help

If you need guidance or have questions regarding architecture or scope, feel free to reach out:
- **Email:** [support@vibtools.io](mailto:support@vibtools.io)
- **Website:** [https://vib.tools/](https://vib.tools/)



## Release gates

Changes must pass canonical regression CI and the non-publishing production qualification checks. Do not publish from a tag push or ordinary PR. Explicit final qualification and separate release approval are required. Repository governance protections are verified as a release gate.
