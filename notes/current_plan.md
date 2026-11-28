# Current Implementation Plan & Roadmap (`notes/current_plan.md`)

> **FINAL-PRODUCTION-READINESS-01 / FINAL-FIX-01 — approved consolidated scope.** Starting main `3ff4b76f792e68d0d4135b49339df228521ba2e7`, tree `47af4d2b93f3db18c78e13ac186e724de9bfa371`; main run #46107735175 FAILURE (Windows 3.12 native Tcl auto.tcl, prior Windows 3.11 scrollbar.tcl failure). Production NO-GO. Preserve all historical failures and branches. Phase 02/03 gated on preceding acceptance.

### FINAL-FIX-01 pre-implementation lock

- Target BL-04–08 only. Conditional source scope: src/fakex/{engine.py,async_engine.py,gui.py,exporters/sqlite_exporter.py,locales/{registry,base,bd,gb,in_locale}.py,photos/{fetcher,providers,cropper}.py}; pyproject.toml, requirements.txt, constraints-ci.txt, .github/workflows/ci.yml and conditional .github/workflows/final-fix-diagnostics.yml; tests/{test_edge_cases,test_engine,test_exporters,test_locales,test_photos,gui_app,test_final_fix,conftest}.py. Documentation: approved notes current_plan/dev_log/phase_execution_tracker/baseline_freeze/error_handling_matrix/feature_working_status/MANIFEST; approved project codebase_deep_dive/changelog_and_phases/architecture_overview/setup_and_internals/MANIFEST; related factual docs/** only. All other paths read-only.
- First one bounded diagnostic Windows 3.10/3.11/3.12 matrix on fix/final-fix-01, without app/test edits: same constrained installs and original full suite, observe eight native files including both historical Tcl/Tk scripts and original GUI tests, separate bare/app probes, preserve JUnit and diagnostic logs. No native toolcache repair, no test skip, no rerun. If release-blocking native cause remains unknown after investigation, STOP; no PR merge or next phase. This diagnostic is evidence, not repair.
- Evidence-based fixes only: saturating age bounds in both engines; quoted SQLite identifiers and atomic rollback; bounded photo streaming/decode; supported locale country mapping and honest seed contract; Tk lifecycle/test isolation only when justified. Preserve existing APIs/UX, test assertions and version 0.2.1. One candidate PR run, at most one evidence-based corrective revision, one automatic main CI. Require all mandatory gates (original 459 regressions, 45 GUI, 18 encoding, 18 CLI, 18 install inventories, zero lint/skips, added tests and native qualification all supported Windows versions). No release/tag/deploy/GitLab change or PC builds. Next phases gated on acceptance.

---


> **DEP-01-MERGE-01-A02 — APPROVED native Tk diagnostic scope.** Main `61879c2ee8fc327c2994857a685a6c6504949474`, tree `a4d36c4d3a0ef1dec1ff9fb35dd3ac18745f734d`; main CI #46104263896 FAILURE, Windows/Python 3.11 job 140853370190: missing/unreadable ttk/scrollbar.tcl during native Tk constructor, 458/459 tests and 18/18 dependency inventories. [Preserved evidence](https://github.com/vibtoolshq/Fakex/pull/2#issuecomment-7233377565). Underlying cause UNKNOWN; no corrective application patch authorized.

## A02 exact scope and qualification

- Only .github/workflows/ci.yml additive diagnostics and six existing documentation files: notes/current_plan.md, notes/dev_log.md, notes/phase_execution_tracker.md, notes/baseline_freeze.md, project/codebase_deep_dive.md, project/changelog_and_phases.md. Everything else read-only.
- Windows Python 3.11 only: allowlisted runtime identity/environment, Tcl/Tk library paths, native script/binary readability and SHA-256, bounded subprocess probes (five bare Tk roots and five Fakex roots, each in one fresh process per probe type), before/after snapshots; temporary read-only pytest observer (no test edit) records native file state immediately before and after each original GUI test and on failure. Do not create extra roots in original pytest process. Keep original test command, order and result; use temporary plugin via PYTHONPATH/PYTEST_PLUGINS scoped to the target job. Diagnostic errors fail closed; no retry, repair, toolcache modification or assertion suppression. Preserve diagnostics and JUnit via always-run artifact upload; log failure evidence even if original test fails. No secret environment dump.
- Preserve existing nine-job matrix, both constrained install paths, dependency gates and existing historical branch conditions. One new branch fix/dep-01-tk-diagnostics, one PR CI attempt. Require all diagnostic probes and 18/18 install parity, 459/459 tests (45 GUI, 18 encoding), 18 real CLI commands, zero lint. If failure recurs STOP; if all pass classify NOT REPRODUCED (not proven fixed). No main merge, source/test/dependency/Python changes, runner repair, personal-PC builds, reruns, post-CI patches, GitLab/Drive mutation, deployment or release. Separate integration approval required.

---

> **DEP-01 — APPROVED scope lock (2026-11-28, Asia/Dhaka).** Target BL-04 only. Main `3ea0642a9b5d7a5335b1002193421f021d2c33b0`, tree `e1d6da0247c6b1c462653f533e46d3c73ecbce65`; accepted main CI #46099618052, 9/9 jobs and 459/459 cases. Drive BASELINE-02 read and reverified. Branch fix/dep-01, one PR and one PR-triggered CI; separate merge approval. All older pending plan text is historical.

## DEP-01 exact write scope and gates

- requirements.txt delegates to editable .[dev]; new constraints-ci.txt records accepted direct and transitive resolved versions with Python/platform markers. Public pyproject.toml and build metadata unchanged. Version-resolution reproducibility only, not hash/artifact/build locking.
- .github/workflows/ci.yml: dependency installation and verification only, including cache inputs, independent clean canonical and requirements installs, full inventory equality to observed accepted matrix, pip check/import; preserve matrix and every existing check and condition. No application or test edits.
- Documentation only: notes/current_plan.md, notes/dev_log.md, notes/phase_execution_tracker.md, notes/baseline_freeze.md, notes/MANIFEST.md, project/setup_and_internals.md, project/codebase_deep_dive.md, project/changelog_and_phases.md, docs/reference/dependencies.md, docs/getting-started/requirements.md, docs/getting-started/installation.md, docs/development/local-setup.md, docs/development/testing.md. Other files read-only.
- D01 baseline, D02 scope, D03 metadata identity, D04 both install paths parity, D05 marker correctness, D06 clean installs, D07 complete resolved inventory, D08 pip check/import, D09 zero lint, D10 459 actual regression executions, D11 45 GUI, D12 18 encoding, D13 18 real CLI, D14 original source/tests preserved, D15 docs/terminal evidence. Preserve 50 definitions/51 cases. No main merge, unsupported upgrade, personal-PC builds, unrelated security work, BL-05–10, release workflow, GitLab/Drive mutation, version bump, deployment, publication, tag, release, auto rerun or post-CI patch. STOP on failure.

---

> **BASELINE-02 — CURRENT AUTHORITATIVE FREEZE (2026-11-28, Asia/Dhaka).** CI-RECOVERY-01 COMPLETE on canonical main; development CI baseline GREEN, production NO-GO. Tested merge SHA `0468c70bafb0fbf7fe0ae68a47f9daba385a9d61`, tree `a13c36f47ee942188c55b2c54e85af7b3b5bc3be`; accepted main CI [#46099618052](https://github.com/vibtoolshq/Fakex/actions/runs/46099618052) SUCCESS, 9/9 jobs, 459/459 regressions, zero Ruff diagnostics. [Closure](https://github.com/vibtoolshq/Fakex/pull/1#issuecomment-7232595986). This documentation-only successor preserves tested source/test/workflow/dependency identity; its own commit/tree are determined from Git after commit, not a separately tested SHA. All earlier RED/PENDING labels below are historical and superseded. BL-04–10 remain open; next phase requires separate scope approval.

> **CI-RECOVERY-01-A02-A01 — APPROVED 2026-11-28.** Canonical main `68f0c06723f917d5956111a843546139b5dc171d`; existing PR #1 / fix/ci-recovery-01; candidate `fb5f3f5f1233323084a221efcf54d683fd0a90dc`, tree `29889fca9c56980a33dbd311e2e98cc103e43d0d`. Previous CI #46098762863 terminal FAILURE: one I001 at display.py:3:1 in all nine jobs, clean install/pip check/import 9/9 PASS, runtime gates skipped. [Terminal evidence](https://github.com/vibtoolshq/Fakex/pull/1#issuecomment-7232474628).

## A02-A01 exact scope lock

- Only source edit: add exactly one blank line between `from fakex.models import Persona` and `class _EncodingSafeStream:` in `src/fakex/cli/display.py`, as explicitly suggested by Ruff. Reverse replacement must reproduce the prior file exactly. No logic, test, dependency, workflow or other source changes.
- Documentation only: `notes/current_plan.md`, `notes/dev_log.md`, `notes/phase_execution_tracker.md`, `notes/baseline_freeze.md`, `project/codebase_deep_dive.md`, `project/changelog_and_phases.md`. Other files read-only.
- Preflight exact Ruff 0.17.6 in isolated agent environment if available; otherwise disclose limitation. One scoped commit on existing PR #1; exactly one new PR-triggered nine-job CI. Require zero lint, 51 cases/job including 48 original, one email and two encoding cases, five GUI tests/job, real CLI smoke and G01–G15. Record terminal evidence without changing tested source; STOP on failure. No automatic rerun, post-CI source patch, main merge, GitLab write, version bump, deployment, publication, tag or release. BL-04–10 deferred.

---

> **CI-RECOVERY-01-A02 — APPROVED 2026-11-28.** Canonical main `68f0c06723f917d5956111a843546139b5dc171d`; existing PR #1 / fix/ci-recovery-01; candidate `5f2391a4a5076eebf574c41e8857215cdf824270`, tree `153808e774b2f5556860d95e100fcb3e8ef409c0`. Prior CI #46098267931 FAILURE: 441/441 regression executions, zero lint, all GUI checks PASS; three Windows real CLI smoke failures at cp1252 output. [A01 evidence](https://github.com/vibtoolshq/Fakex/pull/1#issuecomment-7232414594).

## A02 exact scope lock

- Application: `src/fakex/cli/display.py` narrow shared Rich output compatibility; `src/fakex/cli/app.py` only minimal integration if necessary. Preserve Unicode, styling and representable text, CLI options, data generation/export behavior; no process-wide encoding or CI-only workaround. Preserve actual stream encoding and errors other than unrepresentable character handling.
- Additive real subprocess regression only in `tests/test_edge_cases.py`: strict cp1252 and UTF-8 output, actual version/generation commands, original 49 functions/assertions preserved. No workflow/dependency changes.
- Documentation only: `notes/current_plan.md`, `notes/dev_log.md`, `notes/phase_execution_tracker.md`, `notes/baseline_freeze.md`, `project/codebase_deep_dive.md`, `project/changelog_and_phases.md`. Other paths read-only.
- Verify previous failure, minimal correction and exact patch; update existing PR with one scoped commit and exactly one new nine-job PR CI. G01–G15 actual acceptance mandatory. No automatic rerun/post-CI source patch, new PR, main merge, GitLab write, version bump, tag, publication, deployment or release. BL-04–10 deferred. STOP on failure, separate merge approval only after success.

---

> **CI-RECOVERY-01-A01 — APPROVED 2026-11-28.** Canonical main `68f0c06723f917d5956111a843546139b5dc171d`; PR #1, `fix/ci-recovery-01`, candidate `614778eb02abb958506f77517dfd79c56aff103a`, tree `86366f19f1198250a74b35e51ea0d93395482868`. Prior CI #46097786256 completed FAILURE: BL-01–03 baseline probes PASS, clean install/pip check/import 9/9 PASS, one I001 remaining per job, downstream acceptance skipped. See [terminal evidence](https://github.com/vibtoolshq/Fakex/pull/1#issuecomment-7232345320).

## A01 exact scope lock

- Only application edit: replace the single-line `from rich.progress import BarColumn, Progress, SpinnerColumn, TaskProgressColumn, TextColumn` in `src/fakex/cli/app.py` with the exact Ruff-suggested parenthesized multiline import, retaining names/order and all other bytes.
- Documentation write scope: `notes/current_plan.md`, `notes/dev_log.md`, `notes/phase_execution_tracker.md`, `notes/baseline_freeze.md`, `project/codebase_deep_dive.md`, `project/changelog_and_phases.md`. All other files read-only.
- Record this scope before source edit; one scoped commit on existing PR #1, one PR-triggered CI run, no extra PR, manual rerun, post-CI source patch, dependency/workflow/test change, main merge, GitLab write, release, tag, publication or deployment. Preserve original 48 tests and additional email test, all CI gates and earlier evidence.
- G01–G15 require actual zero lint, 9/9 matrix acceptance including original test collection/execution, five Tk tests per job, email validation, CLI and integrity gates. If any fails, preserve exact terminal evidence and STOP; separate approval before any further patch or merge. Canonical main remains unchanged. BL-04–10 deferred.

---

> **CI-RECOVERY-01 — APPROVED 2026-11-28.** Isolated branch `fix/ci-recovery-01`; main `68f0c06723f917d5956111a843546139b5dc171d`, tree `a91af6acda1f6c3f2e49decded932dbe3ff72df3`; original tested application `a96ec40af7dea22258bb974f42e4c4fd00f045d0`. CI #46095554201: nine failures, 155 Ruff diagnostics/job, 48 static original tests. No release authority.

## CI-RECOVERY-01 exact scope lock (S01–S07)

- Mandatory: `pyproject.toml`, `.github/workflows/ci.yml` (lint contract, confirmed email extra, real Tk prerequisites, collection/import/CLI).
- Conditional diagnostics only: `src/fakex/__init__.py`, `engine.py`, `async_engine.py`, `models.py`, `cli/app.py`, `cli/display.py`, `gui.py`, `exporters/__init__.py`, `exporters/json_exporter.py`, `exporters/csv_exporter.py`, `exporters/sqlite_exporter.py`, `locales/__init__.py`, `locales/base.py`, `locales/bd.py`, `locales/in_locale.py`, `locales/gb.py`, `locales/registry.py`, `photos/cropper.py`, `photos/fetcher.py`, `photos/providers.py` (all relative to src/fakex); `tests/gui_app.py`, `tests/test_edge_cases.py`, `tests/test_engine.py`, `tests/test_exporters.py`, `tests/test_locales.py`, `tests/test_models.py`, `tests/test_photos.py`. BL-03 scoped dialog mocks/Tk cleanup, optional added email regression in test_models.py. Preserve original 48 tests/assertions, public contracts, UI/UX and all behavior.
- Documentation only: `notes/current_plan.md`, `notes/dev_log.md`, `notes/phase_execution_tracker.md`, `notes/baseline_freeze.md`, `notes/MANIFEST.md`, `project/codebase_deep_dive.md`, `project/changelog_and_phases.md`, `docs/reference/dependencies.md`, `docs/getting-started/requirements.md`, `docs/development/testing.md`, `docs/development/local-setup.md`. All other files read-only (including requirements.txt, release workflow). BL-04–10 deferred.
- S01 verify exact baseline; S02 identify lint contract and diagnose all original findings; S03 reproduce clean import/collection, declare email extra if confirmed; S04 reproduce Tk prerequisites and isolate mocks; S05 exact patch/test assertion review; S06 exactly one PR-triggered 3 OS × 3 Python CI run, baseline probes isolated within it if necessary; S07 audit terminal evidence, document actual results, STOP. No retries or application patches after CI. No personal-PC builds/heavy tests, GitLab writes, main merge, tag, release, publish, deploy, version bump, unsafe bulk fixes or blanket suppression.
- Acceptance G01–G15: exact baseline, scope integrity, clean installation/pip check/import, zero unresolved lint, all 48 original tests collected and passed (432 executions total minimum), all five Tk tests per job, email validation preserved, CLI smoke, original assertions intact, exact tested SHA/tree and logs, synchronized docs, final candidate audit. Failure or missing baseline reproduction => BLOCKED/FAILED, preserve evidence and STOP; no merge authorization. No production acceptance.
- Rollback: leave canonical main unchanged; preserve candidate branch and PR evidence. Only user-approved separate recovery/merge may follow.

---

> **CURRENT BASELINE OVERRIDE — 2026-11-28 (BASELINE-01):** Read [baseline_freeze.md](baseline_freeze.md) before implementation. Canonical repo is GitHub `vibtoolshq/Fakex` main. Audited source SHA `a96ec40af7dea22258bb974f42e4c4fd00f045d0`. Existing CI [#46095554201](https://github.com/vibtoolshq/Fakex/actions/runs/46095554201): 9/9 jobs failed lint; pytest/CLI skipped. Historical completed phases and 48/48 local claims below are not current runtime acceptance. Next proposed phase: **CI-RECOVERY-01**, awaiting exact scope approval. No release authorization.


This document tracks active engineering objectives, priority tasks, and the development roadmap.

---

## 🎯 Active Milestone: Stage 6 — v0.2.1 Production Release, Documentation Alignment & Package Distribution

- **Target Release:** `v0.2.1` Official Production Release
- **Guiding Policy:** Scope-locked, zero regressions, 100% test pass rate, empirical verification.
- **Baseline Freeze:** 48 / 48 Tests Passing (100% Green ✅)

### 📋 Stage 6 Action Checklist:
- [x] **Phase 1: Release Version Bump & Changelog Formalization (COMPLETED ✅)**
  - [x] Bump version to `0.2.1` in `pyproject.toml` and `src/fakex/__init__.py`.
  - [x] Update PyPI badge in `README.md` to `v0.2.1`.
  - [x] Author formal `[0.2.1] - 2026-11-18` section in `CHANGELOG.md` documenting all 12 hardened capabilities.
- [x] **Phase 2: Developer Documentation Suite Alignment (`docs/`) (COMPLETED ✅)**
  - [x] Update `docs/api/classes.md` and `docs/api/functions.md` with `AsyncFakex.generate_persona()`, `crop_circle`, and single persona exporter polymorphism.
  - [x] Update `docs/getting-started/quickstart.md` and `docs/guides/advanced-usage.md`.
  - [x] Update `docs/api/modules.md` with `LocaleRegistry.unregister_provider()`.
  - [x] Update all references to `v0.2.1` across the entire documentation suite (`index.md`, `installation.md`, `release-process.md`, `requirements.md`, `dependencies.md`, etc.).
- [x] **Phase 3: Clean Distribution Build & Full Multi-Suite Verification (COMPLETED ✅)**
  - [x] Clean previous wheel/sdist artifacts from `dist/`.
  - [x] Run `python -m build` to generate `fakex-0.2.1-py3-none-any.whl` and `fakex-0.2.1.tar.gz`.
  - [x] Verify package integrity and run full automated regression tests (48/48 passed, 0 ruff errors).

---

## 🏆 Completed Milestone: Stage 5 — Production Hardening & 12 Defect Remediations (100% Complete & Production Hardened 🏆)

- **Target Release:** `v0.2.1` Production Release
- **Guiding Policy:** Scope-locked, zero regressions, 100% test pass rate, empirical verification.
- **Governing Audit:** [`notes/forensic_production_codebase_audit.md`](forensic_production_codebase_audit.md)
- **Baseline Freeze:** [`notes/baseline_freeze.md`](baseline_freeze.md) (39/39 Tests Passing)
- **Hardening Plan:** [`notes/production_hardening_plan.md`](production_hardening_plan.md)
- **Implementation Roadmap:** [`notes/phased_implementation_roadmap.md`](phased_implementation_roadmap.md)
- **Phase Tracker:** [`notes/phase_execution_tracker.md`](phase_execution_tracker.md)
- **Error Handling Matrix:** [`notes/error_handling_matrix.md`](error_handling_matrix.md)
- **Working Status:** [`notes/feature_working_status.md`](feature_working_status.md)

### 📋 Stage 5 Action Checklist:
- [x] **Phase 1: Core Engine, Locales & Exporter Hardening (COMPLETED ✅)**
  - [x] Auto-wrap single `Persona` instances in all 3 exporters (`DEF-02`).
  - [x] Pass `self.rng` to `BaseLocaleProvider` and eliminate global `random` usage in custom providers (`DEF-03`).
  - [x] Map authentic country names to generic locales instead of random world countries (`DEF-04`).
  - [x] Add `LocaleRegistry.unregister_provider` and clean up `"test_LOC"` in tests (`DEF-11`).
- [x] **Phase 2: Desktop GUI Studio Recovery & Interactivity (COMPLETED ✅)**
  - [x] Implement `_update_persona_ui` on `FakexStudioApp` to restore batch table row click and double-click (`DEF-01`).
  - [x] Add circular avatar checkbutton to Tab 1 and Tab 2 (`DEF-06`).
  - [x] Show warning dialog on quick exports if `self.current_persona` is None (`DEF-07`).
  - [x] Provide incremental progress bar updates during async batch photo downloads (`DEF-09`).
  - [x] Auto-swap and normalize inverted age ranges in Tab 2 Batch Seeding (`DEF-10`).
- [x] **Phase 3: Async Engine Symmetry, CLI Ergonomics & Packaging (COMPLETED ✅)**
  - [x] Add `async def generate_persona()` to `AsyncFakex` (`DEF-05`).
  - [x] Pass `crop_circle` directly into engine generators in CLI and remove redundant loop (`DEF-08`).
  - [x] Remove dead `mimesis` optional dependency in `pyproject.toml` (`DEF-12`).
  - [x] Author comprehensive regression tests covering all 12 defects (expanded suite to 48 passing tests).

---

## 🏆 Completed Milestone: Stage 4 — Production Hardening & 18 Defect Remediations (100% Complete & Production Hardened 🏆)

- **Target Release:** `v0.2.1` / Production Readiness
- **Guiding Policy:** Scope-locked, zero regressions, 100% test pass rate, empirical verification.
- **Governing Audit:** [`notes/forensic_codebase_audit_report.md`](forensic_codebase_audit_report.md)
- **Baseline Freeze:** [`notes/baseline_freeze.md`](baseline_freeze.md) (28/28 Tests Passing)
- **Hardening Plan:** [`notes/production_hardening_plan.md`](production_hardening_plan.md)
- **Implementation Roadmap:** [`notes/phased_implementation_roadmap.md`](phased_implementation_roadmap.md)
- **Phase Tracker:** [`notes/phase_execution_tracker.md`](phase_execution_tracker.md)
- **Error Handling Matrix:** [`notes/error_handling_matrix.md`](error_handling_matrix.md)
- **Working Status:** [`notes/feature_working_status.md`](feature_working_status.md)

### 📋 Stage 4 Action Checklist:
- [x] **Phase 1: Core Engine, Exporter & Data Loss Hardening (COMPLETED ✅)**
  - [x] Quote SQLite table identifiers and sanitize index names in `sqlite_exporter.py` (`BUG-01`).
  - [x] Add `summary` field to CSV headers/rows and SQLite schema/insert tuple (`BUG-02`).
  - [x] Replace global `random.seed()` with instance-bound `random.Random(seed)` in `engine.py` & `async_engine.py` (`BUG-03`).
  - [x] Add `PRAVATAR = "pravatar"` to `PhotoProviderEnum` in `models.py` (`BUG-04`).
  - [x] Add AVIF magic byte detection to `is_valid_image()` in `fetcher.py` (`BUG-05`).
- [x] **Phase 2: Core SDK Extensibility, Cropping & Localization (COMPLETED ✅)**
  - [x] Add `crop_circle: bool = False` parameter to `Fakex` and `AsyncFakex` generation methods (`BUG-11`).
  - [x] Re-export `crop_to_circle` in root package `__init__.py` and include in `__all__` (`BUG-12`).
  - [x] Implement `LocaleRegistry.list_supported()` and `register_provider()` methods (`BUG-14`).
  - [x] Implement authentic Bangladeshi tech companies in `BangladeshLocaleProvider.generate_bio()` (`BUG-18`).
- [x] **Phase 3: Desktop GUI Studio Production Refinement & Interactivity (COMPLETED ✅)**
  - [x] Synchronize initial startup photo combobox with offline persona state (`BUG-06`).
  - [x] Add Gender Filter and Age Range spinboxes to Batch Seeding tab (`BUG-07`).
  - [x] Bind row selection and double-click events in the batch treeview (`BUG-08`).
  - [x] Dynamically update Raw JSON tab on batch completion and row selection (`BUG-09`).
  - [x] Harmonize photo provider dropdown between Tab 1 and Tab 2 (`BUG-10`).
  - [x] Add direct SQLite export button in GUI Tab 1 and Tab 2 (`BUG-13`).
  - [x] Cross-platform folder and photo opening on Linux/macOS (`BUG-17`).
- [x] **Phase 4: CLI Ergonomics & Comprehensive Test Suite Expansion (COMPLETED ✅)**
  - [x] Add `-h` alias and top-level `--version` callback in `app.py` (`BUG-15`).
  - [x] Update CLI `--output` help text to reflect `.db` and `.sqlite` paths (`BUG-16`).
  - [x] Author regression test suite covering all 18 bugs in `tests/` (39/39 passing).

---

## 🏆 Completed Milestone: Stage 3 — Universal Developer Documentation Engine (100% Complete ✅)

- **Target Deliverable:** Complete, production-grade, project-adaptive Developer Documentation Suite inside `docs/`.
- **Guiding Policy:** Zero hallucination, 100% verified executable code examples, exhaustive public API coverage, exact parameter types and return signatures.
- **Architectural Scope:** Developer documentation (NOT end-user application documentation).

### 📋 Stage 3 Action Checklist:
- [x] **Phase 1: Pre-Audit & Architecture Planning**
  - [x] Complete forensic audit of `src/fakex` codebase (modules, exports, models, functions, CLI, GUI, tests).
  - [x] Establish directory structure inside `docs/` matching the requested hierarchy.
- [x] **Phase 2: Getting Started & Developer Guides Suite**
  - [x] Author `docs/getting-started/` (`index.md`, `installation.md`, `requirements.md`, `quickstart.md`).
  - [x] Author `docs/guides/` (`index.md`, `basic-usage.md`, `advanced-usage.md`, `configuration.md`, `integration.md`).
- [x] **Phase 3: Exhaustive Public API Reference**
  - [x] Author `docs/api/` (`index.md`, `modules.md`, `classes.md`, `functions.md`, `types.md`, `exceptions.md`).
- [x] **Phase 4: Architecture & Internal Systems Mapping**
  - [x] Author `docs/architecture/` (`overview.md`, `codebase-structure.md`, `execution-flow.md`, `internal-systems.md`).
- [x] **Phase 5: Technical Reference, Development & Help Suites**
  - [x] Author `docs/reference/` (`index.md`, `configuration.md`, `dependencies.md`, `compatibility.md`, `glossary.md`).
  - [x] Author `docs/development/` (`local-setup.md`, `testing.md`, `debugging.md`, `contributing.md`, `release-process.md`).
  - [x] Author `docs/help/` (`troubleshooting.md`, `faq.md`).
- [x] **Phase 6: Documentation Portal, Manifest & Final QA**
  - [x] Update `docs/index.md` as the unified Developer Documentation Portal.
  - [x] Compile comprehensive `docs/MANIFEST.md` indexing all documentation artifacts.
  - [x] Update `project/changelog_and_phases.md` and `notes/dev_log.md`.
  - [x] Verify test suite and code quality (`pytest tests/ -v`, `ruff check src/ tests/`).

---

## 🏆 Completed Milestone: Stage 2 — Production Polish & Feature Expansion (100% Complete ✅)

- **Target Release:** `v0.2.0`
- **Guiding Policy:** Scope-locked, zero regressions, 100% test pass rate.

### 📋 Stage 2 Action Checklist:
- [x] **Phase 1: Linter & Code Cleanliness Polish**
  - [x] Remove unused import `typing.List` in `src/fakex/exporters/json_exporter.py`.
  - [x] Remove unused import `sys` and unused variable `e` in `src/fakex/gui.py`.
  - [x] Remove unused import `faker.Faker` in `src/fakex/locales/bd.py`.
  - [x] Remove unused import `typing.Optional` in `src/fakex/photos/fetcher.py`.
  - [x] Clean up imports in `tests/gui_app.py`.
  - [x] Remove `--exit-zero` from `.github/workflows/ci.yml`.
- [x] **Phase 2: Documentation & Plan Synchronization**
  - [x] Update all notes checklists and synchronize `notes/MANIFEST.md`.
- [x] **Phase 3: India Deep Regional Localization (`hi_IN`)**
  - [x] Author `src/fakex/locales/in_locale.py` (`IndiaLocaleProvider`).
  - [x] Add authentic Indian mobile prefixes (`+91 98`, `+91 70`, etc.) and 20+ states/cities/PINs.
  - [x] Register in `LocaleRegistry` and add unit tests (`tests/test_locales.py`).
- [x] **Phase 4: United Kingdom Deep Localization (`en_GB`)**
  - [x] Author `src/fakex/locales/gb.py` (`UKLocaleProvider`).
  - [x] Add authentic UK mobile format (`+44 7xxx`) and valid postal codes.
  - [x] Register in `LocaleRegistry` and add unit tests (`tests/test_locales.py`).
- [x] **Phase 5: Pillow Circular Avatar Auto-Cropping Utility**
  - [x] Author `src/fakex/photos/cropper.py` with Pillow circular alpha-masking.
  - [x] Add `--crop-circle` flag to CLI `fakex generate`.
  - [x] Add unit test assertions (`tests/test_photos.py`).
- [x] **Phase 6: Direct SQLite Database Exporter**
  - [x] Author `src/fakex/exporters/sqlite_exporter.py` (`export_sqlite`).
  - [x] Support `.db` and `.sqlite` paths in CLI `-o / --output`.
  - [x] Add unit tests for SQLite table creation and record count (`tests/test_exporters.py`).
- [x] **Phase 7: Final PyPI Packaging & Multi-OS CI Verification**
  - [x] Bump version to `0.2.0` in `pyproject.toml` and `src/fakex/__init__.py`.
  - [x] Fixed TOML structure in `pyproject.toml` (separated `dependencies` from `[project.urls]`) and added `pillow>=10.0.0`.
  - [x] Created `src/fakex/__main__.py` entry point for direct package CLI execution (`python -m fakex`).
  - [x] Updated `CHANGELOG.md` with `[0.2.0]` release notes.
  - [x] Verified clean wheel and sdist build: `python -m build` -> generated `fakex-0.2.0-py3-none-any.whl` and `fakex-0.2.0.tar.gz`.
  - [x] Verified full test suite: 28/28 tests passing (`pytest tests/ -v`).

---

## 🏆 Completed Milestone: Stage 1 — Core Hardening & Quality System (100% Complete ✅)

- **Completed Hardening Phases:**
  - [x] **Phase 1: Core Engine & Data Hardening** (`CRIT-01`, `CRIT-03`, `HIGH-03`, `MED-03`)
  - [x] **Phase 2: Photo Pipeline & Concurrency Hardening** (`MED-01`, `MED-02`, `MED-04`, `HIGH-02`)
  - [x] **Phase 3: Desktop GUI Studio Resilience** (`CRIT-02`, `HIGH-01`, `LOW-01`)
  - [x] **Phase 4: CLI Input Sanitization & Boundary Guards** (negative counts, directory output guard, age normalization)
  - [x] **Phase 5: Exhaustive Edge-Case Test Suite Expansion** (10 new edge-case tests, 15/15 passing)
  - [x] **Phase 6: GitHub Actions Automated CI Workflow** (`.github/workflows/ci.yml`, 3 OSes x 3 Python versions)

---

## 🏛️ Completed Milestone: Community Health & GitHub SEO Optimization (100% Complete ✅)
- [x] Project-level agent operating instructions in `AGENTS.md`.
- [x] Three-tier documentation architecture: `notes/`, `project/`, `docs/`.
- [x] Interactive user guide in `docs/gui-user-guide.md`.
- [x] Company author entity (`Vib Tools`) in `pyproject.toml`.
- [x] Open-source community files: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `SUPPORT.md`, `CHANGELOG.md`, and `.github/` templates.
- [x] Complete forensic codebase audit and baseline freeze documents.


## FINAL-FIX-01 — consolidated remediation continuation (user authorized)

Proceed with independent BL-05–08 and proven GUI lifecycle defects despite unresolved historical native Tk RCA; retain BL-04 integration as an open release gate until justified by evidence. Same branch and exact previously approved write scope. No new diagnostic-only rerun. One consolidated candidate PR CI, at most the previously authorized evidence-based correction; no merge if mandatory gate unresolved. Preserve original tests and actual GUI roots; no test suppression. Candidate changes: saturating age clamp in sync/async/GUI, SQLite identifier quoting and transactional DDL, bounded streamed and decoded photos, locale region mapping/seed contract, main-thread GUI callback queue and cancellation on destroy. Extend existing CI observer across Windows 3.10–3.12 and enforce original and additive JUnit inventory. Historical constructor-time native script-load failure is not proven caused by GUI lifecycle. Record exact evidence; no production GO while unresolved.


## FINAL-FIX-01 — one bounded corrective candidate: native GUI process isolation

Prior candidate run #46109106469 COMPLETED FAILURE (8/9 jobs, Windows 3.10 job 140868417500). Original test_gui_crop_circle_controls_exist failed inside _tkinter.create with invalid command name "tcl_findLibrary"; 61 passed / 1 failed, all 11 additive cases passed; all eight monitored native files readable and stable during failure, 10/10 repeated bare/app root probes passed. Historical native script-load cause still UNKNOWN; application lifecycle correction alone did not prevent this symptom. Preserve all nine artifacts and prior run logs. Corrective revision changes only CI Windows execution: collect the complete 62-node inventory, run contiguous non-GUI groups in original order and each of six real GUI cases in its own process; no skipped/duplicated/retried node, retain same assertions and native repeated-root probes. Aggregate JUnit and compare exact module/name multiset to collection. Archive individual JUnit files and collection plan. This is process-isolation mitigation of cross-test coupling, not established Tcl root-cause repair. Linux and macOS execution unchanged. One corrective candidate CI only, no automatic rerun or further correction. Acceptance still requires all gates and no unsupported production claim.


## FINAL-FIX-01-CLOSURE — independent Windows qualification (approved)

Exact starting main 3ff4b76f792e68d0d4135b49339df228521ba2e7 / 47af4d2b93f3db18c78e13ac186e724de9bfa371; candidate 274c5653dbe0b30b9aa084a2a5cd907b399170af / e27b1e5237f8bd8c708493ee33116df3b72ef1ae; #46109301403 9/9 SUCCESS. Pre-implementation scope recorded at PR #4 comment 7234363711. Prior Windows 3.11 scrollbar.tcl, 3.12 auto.tcl, 3.10 tcl_findLibrary failures preserved; underlying cause UNKNOWN. One independent matrix using official signed full installers (3.10.11, 3.11.9, 3.12.10) and fresh runner-temp target, explicit native path and DLL checks, same constrained installs, 62 original/additive regressions, exact JUnit and repeated probes. No toolcache fallback. One automatic canonical candidate PR CI for exact resulting tree. Only this note and dedicated diagnostic workflow change; source/test/deps/canonical CI unchanged. User explicitly accepts documented historical residual risk only after independent qualification and mandatory gates pass. Stop on failed/missing gate. No release, tag, deployment or GitLab mutation.


## FINAL-FIX-01-CLOSURE — environment boundary correction (approved)

Starting main 3ff4b76f792e68d0d4135b49339df228521ba2e7; candidate e76a167202b3cfaf79e6475a7abb33b607441af7 / 74b1e4d48a06d7af4c29945bbaf7390d3602ffbc. Canonical CI #46109916599 9/9 PASS; independent #46109913375 0/3 FAIL despite signed install/direct preflight. Runtime logs show empty TCL_LIBRARY/TK_LIBRARY; CPython native fallback requires ERROR_ENVVAR_NOT_FOUND. Historical cause UNKNOWN. Write scope only .github/workflows/final-fix-diagnostics.yml and authorized closure notes/current_plan, dev_log, phase_execution_tracker, baseline_freeze, project/changelog_and_phases. Before any native import, genuinely unset inherited Tcl/Tk/Python overrides; preserve intentional observer PYTHONPATH only during pytest. Add fresh same-venv Win32 empty-vs-unset A/B child processes, assert native environment presence/absence and expected init.tcl failure versus success with correct library paths, archive evidence. Preserve installer signatures, independent DLL identity, fingerprints, repeated probes, all 62 real tests, exact JUnit and CLI. One independent and one exact-tree PR CI, no rerun, stop on missing/failing gate. No source/test/dependency/canonical CI edits, GitLab mutation, publication or deployment. Subsequent phases conditional on acceptance.


## FINAL-HARDEN-01 — approved scope (pre-implementation)

FINAL-FIX-01 closed: PR #4 merge d9f00dcce8f726cd7522ec9e6eb898e66877fdfb tree ab2f49cf0756c5158eb18c403c2e6f8860c9b381, main CI #46110630454 9/9 PASS; independent #46110375464 3/3 PASS, A/B proves new workflow environment defect; historical underlying cause UNKNOWN accepted residual risk. See PR #4 comment 7234489983. Target BL-09–10. Conditional write only previously approved pyproject.toml, requirements.txt, constraints-ci.txt, new constraints-build.txt, .github/workflows/{ci,release,production-qualification}.yml, src/fakex/{engine,async_engine,gui,models}.py, cli/{app,display}.py, exporters/{sqlite_exporter,csv_exporter,json_exporter}.py, photos/{fetcher,providers,cropper}.py, tests/{test_security,test_distribution,test_release_contract,test_edge_cases,test_final_fix}.py, SECURITY.md, CONTRIBUTING.md, README.md, approved notes/project records and factual docs/**. All other paths read-only. Build audit tools isolated from app dependency inventories; no blind upgrades. Nonpublishing production qualification on exact candidate, all original regression gates, clean wheel/sdist installs, SDK/CLI/GUI, provider checks, security evidence, manifest coverage, guarded release contract. Main governance only if authorized admin tooling available, no lockout. No publication or deployment. Stop if required security/governance/acceptance evidence missing. One candidate CI and one evidence-based correction maximum, then one main CI. No local PC builds.


## FINAL-HARDEN-01 corrective closure — approved Python 3.10 retirement

2026-11-28. Exact main d9f00dcce8f726cd7522ec9e6eb898e66877fdfb / ab2f49cf0756c5158eb18c403c2e6f8860c9b381; candidate ae656d1d3c97b54717e6022faa1846681855d8e9 / 0ba7a09b7ff2823dce78205e0c0afc9bbe998a33 verified. #46111114215 9/9 PASS, #46111114315 9/12 PASS; three Python 3.10 security failures, 42 Pillow and 2 dnspython advisory records. User explicitly approves retiring EOL Python 3.10; supported matrix 3.11/3.12, minimum metadata 3.11, Pillow>=13.0.0 and dnspython>=2.9.2. Preserve historical diagnostics, test source/assertions and all 66 cases. Write scope metadata, constraints, canonical CI and production qualification, factual approved docs only; no application changes. One corrective PR CI and qualification, no identical rerun. Governance preflight: all three available CLI accounts have admin=false/push=false, main unprotected, no release environment/rulesets. No bypass; complete candidate verification but do not merge or dispatch final acceptance until mandatory governance is verified. Scope recorded before implementation in PR #5 comment 7237931617 and this plan. No publication, tags, version bump, deployment or GitLab mutation.
