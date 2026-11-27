# Release & Packaging Process

This document describes the release engineering, versioning strategy, and automated PyPI deployment pipeline for Fakex.

---

## 🏷️ Versioning Strategy

Fakex adheres strictly to [Semantic Versioning (SemVer 2.0.0)](https://semver.org/):

$$\text{MAJOR}.\text{MINOR}.\text{PATCH}$$

* **MAJOR:** Breaking changes to the public API contracts (`Fakex`, `Persona`, `export_*`).
* **MINOR:** Backward-compatible new features (e.g. new locale providers, exporters, image utilities).
* **PATCH:** Backward-compatible bug fixes, edge-case hardening, and documentation updates.

The single source of truth for the package version is:
* `pyproject.toml`: `version = "0.2.1"`
* `src/fakex/__init__.py`: `__version__ = "0.2.1"`

---

## ⚙️ Automated CI/CD Publishing Pipeline

Releases are fully automated via GitHub Actions in [`.github/workflows/release.yml`](../../.github/workflows/release.yml):

```mermaid
graph LR
    PushTag[Push Git Tag v*.*.*] --> Trigger[Trigger release.yml]
    Trigger --> Build[python -m build]
    Build --> Verify[twine check dist/*]
    Verify --> PyPI[Publish to PyPI via Token]
    Verify --> GHRelease[Create GitHub Release with Assets]
```

---

## 🚀 Release Execution Checklist

When preparing a new release:

1. **Update Release Version:**
   - Update `version = "x.y.z"` in `pyproject.toml`.
   - Update `__version__ = "x.y.z"` in `src/fakex/__init__.py`.
2. **Update Changelog:**
   - Add new version header and bulleted release notes in `CHANGELOG.md`.
3. **Verify Locally:**
   ```bash
   python -m ruff check src/ tests/
   python -m pytest tests/ -v
   python -m build
   twine check dist/*
   ```
4. **Push Git Tag:**
   ```bash
   git tag v0.2.1
   git push origin v0.2.1
   ```
5. **Verify GitHub Actions:**
   - Monitor the `Release to PyPI & GitHub` workflow runner.
   - Verify that the package appears immediately on [PyPI](https://pypi.org/project/fakex/).
