# Contributing & Code Standards

We welcome contributions to Fakex! This guide outlines our development workflow, coding standards, and pull request procedures.

---

## 📋 Pull Request Checklist

Before submitting a pull request, ensure:

1. [ ] **All tests pass:** Run `pytest tests/ -v` (100% green required).
2. [ ] **Linting clean:** Run `ruff check src/ tests/` (0 errors, 0 warnings).
3. [ ] **Type hints:** All new functions and methods have complete type annotations.
4. [ ] **Documentation updated:** Any changes to CLI flags, models, or public APIs are reflected in `docs/`.
5. [ ] **No breaking changes:** Public API signatures remain backward-compatible unless explicitly discussed.

---

## 🌿 Branching Workflow

* `main`: Protected production branch.
* `feature/<feature-name>`: New features or locale providers.
* `fix/<bug-description>`: Bug fixes and edge-case mitigations.
* `docs/<topic>`: Documentation enhancements.

---

## 🎨 Code Style & Quality Standards

* **Linter:** [Ruff](https://astral.sh/ruff) is our standard for linting and code formatting.
* **Docstrings:** Use Google-style docstrings with `Args:`, `Returns:`, and `Raises:` sections.
* **Type Annotations:** Use modern Python 3.10+ union syntax (`Path | str` instead of `Union[Path, str]`).
* **Pure Synthetic Data:** Never hardcode real personal names, addresses, or phone numbers in test files or examples. All test data must be synthetic.
