# Testing & Quality Assurance Guide

This guide details the automated test suite, testing conventions, and verification procedures for Fakex.

---

## 🧪 Test Suite Organization

All tests are located in the `tests/` directory and use `pytest` with `pytest-asyncio`:

| Test Module | Test Focus & Capabilities |
| :--- | :--- |
| **`tests/test_engine.py`** | Synchronous generation, batching, async execution, candidate URL generation. |
| **`tests/test_models.py`** | Pydantic v2 validation, schema constraints, serialization. |
| **`tests/test_locales.py`** | Specialized providers (`bn_BD`, `hi_IN`, `en_GB`), gender filters, authentic formats. |
| **`tests/test_photos.py`** | Circular avatar cropping (`crop_to_circle`), custom output paths, error conditions. |
| **`tests/test_exporters.py`** | JSON, CSV, and SQLite exporters, append vs replace table strategies, CLI integration. |
| **`tests/test_edge_cases.py`** | 10 critical edge cases (`CRIT-01` to `MED-04`), boundary sanitization, network fallbacks. |

---

## 🏃 Running Tests

### 1. Run the Entire Test Suite
```bash
pytest tests/ -v
```
*Accepted BASELINE-02 reference: 51 collected and passed per job (459 executions across nine jobs), zero skipped regression cases.*

### 2. Run a Targeted Test Module
```bash
# Run only exporter tests
pytest tests/test_exporters.py -v

# Run only locale provider tests
pytest tests/test_locales.py -v
```

### 3. Run a Specific Test Case
```bash
pytest tests/test_edge_cases.py -k test_crit_01_bengali_script_email_fallback -v
```

---

## 🛡️ Edge-Case Testing Philosophy

Fakex maintains a strict zero-regression policy for edge cases:

* **Inverted Age Ranges:** Testing that `(65, 18)` is automatically normalized without `ValueError`.
* **Script Transliteration:** Testing that non-ASCII names produce valid ASCII email addresses.
* **Corrupt Magic Bytes:** Testing that HTML error payloads are rejected as invalid images.
* **Directory Bounds:** Testing that CLI output errors when pointed at an existing folder.

---

## CI-RECOVERY-01 regression gate (accepted; historical)

The frozen original suite contains 48 test functions, including five actual Tk tests; one additional Contact email validation test and one parametrized encoding regression (two cases) are accepted. CI verifies collection, original AST assertions, real Tk initialization, full pytest JUnit outcomes (no skipped original cases), and CLI smoke on Ubuntu/Windows/macOS × Python 3.10/3.11/3.12. Linux uses Xvfb for collection and the full test suite; other platforms use native Tk. PR CI #46099043989 and main CI #46099618052 passed; PR-specific integrity gates ran only in the PR. DEP-01 candidate acceptance is pending.


---

## DEP-01 dependency verification

From the repository root in a clean virtual environment, `python -m pip install -r requirements.txt` delegates to the same editable development extra as `python -m pip install -e ".[dev]"`. For the accepted CI-version resolution on Python 3.10–3.12 and Linux/Windows/macOS, use `python -m pip install -c constraints-ci.txt -r requirements.txt` (or `python -m pip install -c constraints-ci.txt -e ".[dev]"`). CI explicitly uses observed pip 26.3 and verifies both paths independently. Public installation from package metadata is not pinned to CI constraints. Constraints are version pins, not an artifact hash lock or build-backend lock; unsupported environments are outside this CI evidence. Existing test source and assertions are unchanged; the candidate must independently execute all 51 cases per matrix job, including five GUI cases, email validation and two encoding cases, plus real CLI smoke.


## Current support contract (2026-11-28)

Python 3.10 reached upstream end of life on 2026-10-01 and is retired from this development/release candidate. Package metadata requires Python >=3.11; the supported qualification matrix is Python 3.11 and 3.12 on Linux, Windows and macOS. Newer runtimes are not qualified by this matrix. Pillow >=13.0.0 and dnspython >=2.9.2 are required; the accepted 3.11/3.12 dependency inventories retain Pillow 13.0.0 and dnspython 2.9.2. Historical 3.10 results and security failures remain in Git/CI evidence, not current support claims. Corrective acceptance is pending; no production release is authorized.
