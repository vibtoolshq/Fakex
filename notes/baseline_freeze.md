# Fakex — BASELINE-02 | Accepted development baseline

> **BASELINE-02 — CURRENT AUTHORITATIVE FREEZE (2026-11-28, Asia/Dhaka).** CI-RECOVERY-01 COMPLETE on canonical main; development CI baseline GREEN, production NO-GO. Tested merge SHA `0468c70bafb0fbf7fe0ae68a47f9daba385a9d61`, tree `a13c36f47ee942188c55b2c54e85af7b3b5bc3be`; accepted main CI [#46099618052](https://github.com/vibtoolshq/Fakex/actions/runs/46099618052) SUCCESS, 9/9 jobs, 459/459 regressions, zero Ruff diagnostics. [Closure](https://github.com/vibtoolshq/Fakex/pull/1#issuecomment-7232595986). This documentation-only successor preserves tested source/test/workflow/dependency identity; its own commit/tree are determined from Git after commit, not a separately tested SHA. All earlier RED/PENDING labels below are historical and superseded. BL-04–10 remain open; next phase requires separate scope approval.

## BASELINE-02 verified freeze — CI-RECOVERY-01 closed

- Canonical GitHub main tested merge: `0468c70bafb0fbf7fe0ae68a47f9daba385a9d61`, tree `a13c36f47ee942188c55b2c54e85af7b3b5bc3be` (130 entries, 110 tracked files). Accepted PR head `6d5bc9a09ece087b0036f34f3f6aa3fcfcfe642c` has identical tree. PR #1 closed/merged; five candidate commits preserved; development branch retained.
- Exact accepted immutable paths: src `7eba3832271f406e08c3bc8afb88094fc726b655`, tests `255ed163a3a72f7fec3e408d8b88e5a0812e00d7`, .github `79f5bbe09040f407fb32f6bd35d53976f5f6598d`, pyproject `ae59a92c429ced0f0def22ec44f70206357dba1d`, requirements `86dd556b7a84739c696122c2c27f08dafbaa9098`. Version 0.2.1 unchanged.
- PR CI #46099043989 and main CI #46099618052 both SUCCESS attempt 1: nine OS/Python jobs each, 51 cases/job, 459/459 per run (432 original + 9 email + 18 encoding; 45 GUI included), 18/18 real CLI commands, zero skipped/failed regression cases and zero lint. PR-only original reproduction/AST/JUnit verification PASS on PR, conditionally skipped on main. Main raw logs independently inspected during merge acceptance; metadata reverified for this freeze. No fresh CI required.
- Historical CI: #46095554201 original 155 Ruff diagnostics/job; #46097786256 one I001/job; #46098267931 441/441 tests PASS, 3 Windows CLI cp1252 failures; #46098762863 one I001/job; #46099043989 candidate PASS; #46099618052 main PASS. Historical failures preserved. Original missing email-validator and controlled headless Tk failure reproduced. Windows legacy encoding output fallback and UTF-8 preservation verified.
- BL-01, BL-02, BL-03, BL-11 CLOSED (scoped CI acceptance, merged). BL-04 dependency parity, BL-05 age boundary, BL-06 SQLite identifier/transaction, BL-07 photo download ceiling/resilience, BL-08 locale/seed contract, BL-09 docs manifest, BL-10 governance/security/release remain OPEN/deferred. Production NO-GO; distribution build/security/live external providers/production deployment not accepted.
- Scope approved for baseline freeze: existing notes/baseline_freeze.md, current_plan.md, dev_log.md, phase_execution_tracker.md, MANIFEST.md only. No application/test/workflow/dependency edit, new file, GitLab change, release, tag, deployment, version bump or new CI. GitLab historical main `a96ec40af7dea22258bb974f42e4c4fd00f045d0` unchanged. Use exact post-freeze Git HEAD/tree for next planning; independently verify before changes. Google Drive memory sync separate from Git commit; do not claim verified until remote read-back.

---

## Historical baseline and recovery records (preserved verbatim)

# Fakex — BASELINE-01 | Canonical development freeze

**Audit date:** 2026-11-28 (Asia/Dhaka)  
**Decision:** FROZEN — known RED source baseline; NOT production accepted.  
**Next action:** Scope-lock CI-RECOVERY-01; no implementation authorized by this record.

## 1. Immutable identity and repository policy

| Field | Verified value |
| --- | --- |
| Canonical repository | https://github.com/vibtoolshq/Fakex |
| Canonical branch | `main` |
| Audited application snapshot / parent of this documentation-only record | `a96ec40af7dea22258bb974f42e4c4fd00f045d0` |
| Audited full Git tree | `c4b4587a7d0796d951ce8db8a991edc56face42e` |
| Application subtree `src/` | `17b0c3b08f223f91bfde7207e65a90e7ef0b2d73` |
| Test subtree `tests/` | `28b0cdb7a860ac9648f286dbd5dda55028361a8b` |
| Workflow/community subtree `.github/` | `ed3e03865b8c5c77012b3287de2201de9c6f294e` |
| `pyproject.toml` blob | `ab4eb840e23a7a12a0264e606613cb186702d2fd` |
| `requirements.txt` blob | `86dd556b7a84739c696122c2c27f08dafbaa9098` |
| Package version | `0.2.1`, declared in pyproject and package __init__ |
| Historical source / backup | https://gitlab.com/ivibtools/fakex |
| GitLab main at audit | Same audited SHA; left unchanged |
| GitHub main protection / rulesets at audit | Disabled / no repository rulesets returned |
| GitHub releases / Git tags at audit | 0 / 0 |

[Audited commit](https://github.com/vibtoolshq/Fakex/commit/a96ec40af7dea22258bb974f42e4c4fd00f045d0) · [Historical GitLab commit](https://gitlab.com/ivibtools/fakex/-/commit/a96ec40af7dea22258bb974f42e4c4fd00f045d0).

The repository was migrated without changing the original commit, tree, or history. The pre-documentation audit independently fetched a fresh bare clone, ran `git fsck --full --strict` (exit 0), confirmed GitHub and GitLab branch/tag refs matched, and checked the complete GitHub recursive tree (not truncated). 110 tracked files and 20 directories = 130 tree entries; one original commit, one branch, no tags. This baseline document and the accompanying notes updates deliberately create a docs-only successor on GitHub, not a new application revision. Do not interpret the resulting notes-only divergence from GitLab as application drift. GitLab remains historical, not an automatic write target.

**Avoid self-reference:** The SHA above identifies the exact audited application snapshot. The documentation freeze commit is the Git commit containing this record (its own hash cannot be embedded in its contents). For the next phase, resolve current canonical main, verify it is that documentation-only successor or an explicitly accepted later baseline, and verify the audited application/test/workflow subtrees before any edit. Never reset main to the parent merely because the parent is the tested SHA.

## 2. Evidence policy and audit coverage

- **VERIFIED:** directly observed Git object, file content, CI metadata or log; a static implementation fact is not runtime acceptance.
- **HISTORICAL:** previous local results or completed phases recorded in imported notes; preserve them without treating them as current CI evidence.
- **NOT RUN / SKIPPED:** no current execution evidence; never report PASS or FAIL for a skipped test.
- **OPEN:** confirmed discrepancy or blocker with evidence. **PENDING REPRODUCTION:** source-level risk with no new runtime proof. **UNKNOWN:** evidence not obtained.
- Method: repository-wide Git inventory, Python file/symbol and test-definition inventory, static inspection of major execution boundaries and Stage 5 remediation anchors, review of historical audit/roadmap/tracker/baseline reports, manifests, packaging, and existing CI job/representative raw log. No application imports, GUI sessions, network photo generation, build, dependency audit, or fresh pytest execution performed in this audit. This is not an exhaustive line-by-line security certification or a release qualification. No production claims are inferred from documentation.

### Tracked inventory at audited SHA

| Area | Files | Role |
| --- | ---: | --- |
| Root | 12 | Governance, README, license, packaging and requirements |
| .github | 5 | CI/release and community templates |
| src | 23 | Python application modules |
| tests | 9 | 6 test modules, 2 Python helper/package files, Windows launcher |
| docs | 41 | Public developer documentation |
| notes | 14 | Development evidence, plans and tracking |
| project | 6 | Technical architecture and internal documentation |
| Total | 110 | All Git-tracked files |

No tracked dist/ artifacts or dependency lockfile was found. The original tree contains no new release artifacts; historical dist sizes are not current verified artifacts.

## 3. Architecture and public surfaces

| Boundary | Static implementation / key files | Current acceptance |
| --- | --- | --- |
| Packaging | Hatchling, Python >=3.10, MIT metadata; CLI entry `fakex.cli.app:app` | Install step PASS 9/9; clean wheel runtime NOT RUN |
| Models | `models.py`: Persona, Address, Contact, ProfessionalBio, PhotoDetails, enums; Pydantic v2 | Runtime NOT RUN |
| Sync SDK | `engine.py`: Fakex, generate_persona, stream_personas, generate_batch | Runtime NOT RUN |
| Async SDK | `async_engine.py`: AsyncFakex, single and batch generation, bounded connection semaphore and chunked photo tasks | Runtime NOT RUN |
| Locales | `locales/{base,registry,bd,in_locale,gb}.py`: custom BD/IN/UK providers plus generic Faker provider, registry registration/unregistration, injected RNG | Runtime NOT RUN |
| Photo pipeline | `photos/{providers,fetcher,cropper}.py`: provider fallback, magic-byte check, sync/async downloads, circular PNG crop | Network and image runtime NOT RUN |
| Exporters | `exporters/{json,csv,sqlite}_exporter.py`: single/sequence input, JSON/CSV/SQLite; CSV and SQLite include summary | Runtime NOT RUN |
| CLI | `cli/app.py`, `cli/display.py`, `__main__.py`: generate/version/gui/locales and Rich output | CI SKIPPED |
| Desktop | `gui.py`: Tkinter single persona, batch and JSON tabs; worker threads, crop toggles, export actions | Real GUI NOT RUN |
| Public imports | `__init__.py`: SDK, models, exporters, crop_to_circle, __version__ | Import NOT RUN |

Declared runtime dependencies: Faker >=19, Pydantic >=2, HTTPX >=0.24, Typer >=0.9, Rich >=13, Pillow >=10. Dev extras: pytest >=7, pytest-asyncio >=0.21, Ruff >=0.1. These are lower bounds, not a reproducible resolved lock.

## 4. Current CI — authoritative execution evidence

[GitHub Actions run #46095554201](https://github.com/vibtoolshq/Fakex/actions/runs/46095554201), attempt 1, event push, exact tested SHA `a96ec40af7dea22258bb974f42e4c4fd00f045d0`, status completed, conclusion failure, last updated 2026-11-28 01:57:31 UTC. No other runs returned by run-list query at audit.

| OS / Python | 3.10 job | 3.11 job | 3.12 job |
| --- | --- | --- | --- |
| Ubuntu | 140825953929 | 140825954101 | 140825954132 |
| Windows | 140825954096 | 140825954009 | 140825954051 |
| macOS | 140825954141 | 140825954176 | 140825954171 |

All nine completed with failure: checkout/setup/dependency install succeeded 9/9; Ruff failed 9/9; pytest and CLI checks skipped 9/9. No tests were executed by this run. Do not multiply a single job's diagnostic count by nine.

Representative [Ubuntu/Python 3.12 job log](https://github.com/vibtoolshq/Fakex/actions/runs/46095554201/job/140825954132) directly inspected: Ruff **0.17.6**, `ruff check src/ tests/`, **155 errors**, exit 1. Observed diagnostic codes include BLE001 (broad exception), RUF012 (mutable class defaults), RUF022 (unsorted __all__), PIE790 (unnecessary pass), PIE810 (startswith tuple), RUF100 (unused noqa). This is a sample, not an exhaustive code histogram. Exact counts on the other eight jobs were not separately extracted. Historical Ruff version/configuration and causality of rule changes are not established.

Representative resolved versions from that same job: Faker 40.63.0, Pydantic 2.14.4, HTTPX 0.29.0, Typer 0.29.3, Rich 15.0.0, Pillow 13.0.0, pytest 9.2.0, pytest-asyncio 1.5.0, Ruff 0.17.6. These are observed on one runner, not declared pins or all-matrix versions.

| Test source | Static test function count |
| --- | ---: |
| test_edge_cases.py | 17 |
| test_engine.py | 8 |
| test_exporters.py | 7 |
| test_locales.py | 9 |
| test_models.py | 2 |
| test_photos.py | 5 |
| Total | 48 |

The count comes from tracked Python test definitions, not pytest collection. Collection, pass/fail count, skip count and coverage are UNKNOWN in the current environment. The previous 48/48 claim is historical. Editable installation is not evidence of importability or distribution acceptance.

## 5. Historical phase reconciliation

The imported `current_plan.md`, `phase_execution_tracker.md`, `dev_log.md`, `project/changelog_and_phases.md`, and old baseline document record Stages 1–6 as complete, global history indexed through Phase 28. Stage 4 has four phases and 18 historical BUG IDs, Stage 5 has three phases and 12 DEF IDs, Stage 6 has three phases (version, docs, build). These are historical identifiers, not 28 independently verified current commits (the imported Git history has one commit). The old roadmap is the Stage 5 plan and contains no approved next phase. Do not restart the old phases or announce a new numbered stage as accepted.

| Stage 5 group | Historical status | Current static evidence |
| --- | --- | --- |
| Phase 1: DEF-02/03/04/11 | Reported complete | Single Persona wrappers in all exporters, injected RNG in engines/providers, country map, unregister and test cleanup present |
| Phase 2: DEF-01/06/07/09/10 | Reported complete | GUI update helper, crop controls, warning dialogs, sub-batch progress and age handling exist; actual GUI events unverified |
| Phase 3: DEF-05/08/12 | Reported complete | Async single API, CLI crop forwarding, mimesis removed from pyproject; requirements.txt remains inconsistent |
| Stage 6 phases 1–3 | Reported complete | 0.2.1 metadata present; historical docs/build evidence not equivalent to current release |

Historical baseline reports 39/39 pre-hardening and 48/48 post-hardening, zero Ruff errors, 47,556-byte wheel and 203,012-byte sdist, production-ready. Preserve these verbatim in the historical appendix below. Current CI contradicts current-green interpretation; original artifacts, raw historical run logs and SHA linkage were not independently available. GitHub has no release/tag; PyPI publication status not checked. No claim of unpublished PyPI version is made.

## 6. Open findings and evidence-backed follow-up register

Priority labels here are proposed sequencing, not vulnerability severity or approved scope. No finding fixed during BASELINE-01.

| ID | Priority / status | Evidence and required follow-up |
| --- | --- | --- |
| BL-01 | P0 OPEN — CI blocker | Existing run 9/9 lint failure; representative job 155 Ruff 0.17.6 diagnostics. Capture exact lint contract and full diagnostics; distinguish rule/tool drift from genuine defects before targeted fixes. Do not blindly suppress rules, pin a tool to hide failures, or apply unsafe bulk fixes. |
| BL-02 | P0 PENDING REPRODUCTION — package import | `src/fakex/models.py:7,38` uses Pydantic EmailStr, but pyproject declares plain pydantic without email extra or email-validator; representative resolved install list omits email-validator. Clean import/collection may fail; confirm with isolated runner before changing dependency metadata. |
| BL-03 | P0 PENDING REPRODUCTION — GUI CI prerequisites | `tests/test_edge_cases.py:162,219,238,268,287` creates actual Tk roots. CI runs pytest directly with no display setup in workflow. Headless failure is plausible; verify actual Tk/display support and preserve genuine GUI checks. Two dialog tests directly replace messagebox functions; assess restoration/test isolation. |
| BL-04 | P1 OPEN — dependency contract drift | `requirements.txt` retains mimesis >=11.1.0 and omits Pillow and Ruff, unlike pyproject. No lockfile; CI resolved floating versions. Reconcile intended install paths and reproducibility under separate scope. |
| BL-05 | P1 OPEN — age boundary logic | `engine.py:32–44` and `async_engine.py:42–50` compute lower=max(0,min(...)) and upper=min(120,max(...)). Entirely above 120 or below 0 can still produce lower > upper. This is a static counterexample to universal clamp claims; reproduce with regression tests before fixing. |
| BL-06 | P1 PENDING REPRODUCTION — exporter safety | `sqlite_exporter.py:37–82` interpolates table_name into quoted SQL identifiers without escaping embedded quotes; index names are sanitized separately. Validate identifier edge cases, replace/append behavior and failure atomicity using disposable files only. No demonstrated exploit or data loss claimed. |
| BL-07 | P1 PENDING REPRODUCTION — photo resilience | `photos/fetcher.py:58–122` consumes response.content and checks magic bytes, catches broad exceptions; no explicit response-byte ceiling observed in that path. Verify bounded downloads, decode/format and failure behavior under mocked responses; real provider availability unverified. |
| BL-08 | P1 PENDING REPRODUCTION — locale/seed contract | `locales/registry.py:55–62` defaults unknown country map entries to United States; test supported-but-unmapped locales. `engine.py:67` uses uuid4, birthdate depends on date.today; full record identity is not guaranteed solely by seed. Clarify documented determinism without silently changing public API. |
| BL-09 | P2 OPEN — documentation manifest drift | `docs/MANIFEST.md` lacks catalog rows for docs/README.md, automation-integrations.md, cli.md, getting-started.md, localization.md, photo-providers.md, python-api.md (7 tracked files). project manifest covers all six files. Preserve unrelated docs during freeze; reconcile separately. |
| BL-10 | P2 OPEN — release/governance evidence | Main unprotected, no repository rulesets, no GitHub releases/tags, no independent fresh distribution build, security/advisory or live GUI acceptance. Release workflow permits manual dispatch and tag publication; no publication authorized. Establish controlled gates before release. |

Additional historical error-handling/feature matrices have pre-hardening descriptions and resolved labels; use the source at pinned SHA, not stale headings, as implementation authority. Open items are not a complete vulnerability inventory. No secret scan or dependency CVE assessment was executed; security status UNKNOWN.

## 7. Resume gate and proposed next phase (approval required)

**CI-RECOVERY-01 — Restore trustworthy CI baseline.** Start with BL-01/02/03 in that order of evidence, account for blockers uncovered after lint, and preserve BL-04–10 as separate findings unless explicitly added to scope. Before implementation:

1. Resolve canonical main; confirm the docs-only freeze successor and unchanged application/test/workflow/packaging blobs. Inspect `AGENTS.md` and `AI_INSTRUCTIONS.md`.
2. Write an exact approved file-level scope in `notes/current_plan.md`; identify evidence, acceptance criteria, rollback and explicit exclusions. Do not treat this proposal as approval.
3. Reproduce original lint diagnostics and clean import/test collection in an isolated CI environment. Identify rule/version behavior; preserve all 48 original test definitions and assertions. Any new dependency or workflow change must be justified and scoped.
4. Run one focused approved CI verification. Require actual executed lint, test collection/execution, and CLI checks; report counts and skipped tests per matrix, and inspect real GUI prerequisites. Do not report all-green if checks were bypassed.
5. Review exact diff, update notes/dev_log, relevant technical docs and manifests per AGENTS.md, and record accepted SHA/tree/run. Stop after scope closure; obtain separate approval for broader hardening or release.

**Release gate: NO-GO.** Current evidence is sufficient to freeze a known-bad snapshot, not to accept runtime or production. No deployment, PyPI publication, tag, release, GitLab write, branch protection mutation, dependency install on personal PC, or application/test/workflow change is authorized by BASELINE-01.

## 8. Freeze write scope and verification

This record updates only `notes/baseline_freeze.md`, `notes/current_plan.md`, `notes/MANIFEST.md`, `notes/dev_log.md`, and `notes/phase_execution_tracker.md` in one documentation-only commit. All other files remain unchanged. Existing historical notes are preserved. The commit uses [skip ci] to avoid a redundant source-identical matrix run; the original RED run remains the authoritative execution evidence. Verify the final commit parent, exact changed paths and unchanged application/test/workflow trees after the push. The historical GitLab snapshot stays unchanged.

---

# Historical imported baseline — superseded for current acceptance

The following content is preserved from the audited original file. Its dates, local claims, release-ready assertions and metrics are historical only; sections 1–8 above control current decisions.

# Baseline Freeze: Stage 5 Pre-Hardening Snapshot (`notes/baseline_freeze.md`)

> **Document Type:** Project State Baseline & Verification Snapshot  
> **Timestamp:** 2026-11-18T13:45:00+06:00  
> **Target Version:** `v0.2.0` (Stage 5 Hardening Baseline)  
> **Repository:** `Fakex` (`d:\VibTools_Workspace\08_Open_Source\15_Fakex`)  
> **Author & Maintainer:** Vib Tools (`support@vibtools.io` / `https://vib.tools`)  
> **Status:** FROZEN 🔒 (Pre-Implementation Baseline Snapshot)

---

## 📌 1. Baseline Purpose & Governance

Before executing any code modifications for the 12 verified production defects identified in [`notes/forensic_production_codebase_audit.md`](forensic_production_codebase_audit.md), the current working state of the codebase is formally **FROZEN**.

This baseline freeze establishes three inviolable guarantees:
1. **Zero Regressions:** Any subsequent code modification MUST maintain 100% pass rate across the existing 39 unit and regression tests.
2. **Strict Scope Quarantine:** Each subsequent phase may ONLY touch its explicitly declared target files. No opportunistic refactoring or styling changes outside of the phase scope are permitted.
3. **Execution Reproducibility:** Every test, linter run, and build command must be verified before and after each phase transition.

---

## 📊 2. Verified Baseline Metrics & Quality Gates

### A. Automated Test Suite Status
* **Test Runner:** `pytest 9.1.1` with `pytest-asyncio 0.26.0` on Python 3.12.8 (Windows AMD64)
* **Execution Command:** `python -m pytest tests/ -v`
* **Baseline Result:** **39 Passed in 4.21s (100% Green, 0 Failures)**
  ```text
  tests/test_edge_cases.py::test_crit_01_bengali_script_email_fallback PASSED [  2%]
  tests/test_edge_cases.py::test_crit_03_inverted_and_boundary_age_ranges PASSED [  5%]
  tests/test_edge_cases.py::test_high_03_invalid_locale_fallback PASSED    [  7%]
  tests/test_edge_cases.py::test_med_01_deterministic_photo_seed_crc32 PASSED [ 10%]
  tests/test_edge_cases.py::test_med_02_magic_byte_extension_detection PASSED [ 12%]
  tests/test_edge_cases.py::test_med_03_gender_none_and_case_normalization PASSED [ 15%]
  tests/test_edge_cases.py::test_med_04_tilde_expansion_in_photo_fetcher PASSED [ 17%]
  tests/test_edge_cases.py::test_high_02_async_chunked_batch_generation PASSED [ 20%]
  tests/test_phase_04_cli_boundary_checks PASSED       [ 23%]
  tests/test_crit_02_gui_error_recovery_helper PASSED  [ 25%]
  tests/test_cli_version_and_help_flags PASSED         [ 28%]
  tests/test_gui_cross_platform_opener PASSED          [ 30%]
  tests/test_engine.py::test_fakex_synchronous_generation PASSED           [ 33%]
  tests/test_engine.py::test_fakex_batch_generation PASSED                 [ 35%]
  tests/test_engine.py::test_async_fakex_batch_without_photos PASSED       [ 38%]
  tests/test_engine.py::test_photo_provider_candidate_urls PASSED          [ 41%]
  tests/test_engine.py::test_engine_seed_isolation PASSED                  [ 43%]
  tests/test_engine.py::test_engine_crop_circle_arg PASSED                 [ 46%]
  tests/test_exporters.py::test_sqlite_export_basic PASSED                 [ 48%]
  tests/test_exporters.py::test_sqlite_export_append_mode PASSED           [ 51%]
  tests/test_exporters.py::test_cli_sqlite_export PASSED                   [ 53%]
  tests/test_exporters.py::test_json_and_csv_exporters PASSED              [ 56%]
  tests/test_exporters.py::test_sqlite_hyphenated_table_and_summary PASSED [ 58%]
  tests/test_exporters.py::test_csv_summary_field_persisted PASSED         [ 61%]
  tests/test_locales.py::test_india_locale_provider_generation PASSED      [ 64%]
  tests/test_locales.py::test_india_locale_female_and_male_gender_filter PASSED [ 66%]
  tests/test_locales.py::test_async_fakex_india_batch PASSED               [ 69%]
  tests/test_locales.py::test_uk_locale_provider_generation PASSED         [ 71%]
  tests/test_locales.py::test_uk_locale_male_and_female_gender_filter PASSED [ 74%]
  tests/test_locales.py::test_async_fakex_uk_batch PASSED                  [ 76%]
  tests/test_locales.py::test_locale_registry_methods PASSED               [ 79%]
  tests/test_locales.py::test_bangladesh_locale_bio_companies PASSED       [ 82%]
  tests/test_models.py::test_persona_creation_and_validation PASSED        [ 84%]
  tests/test_models.py::test_photo_provider_enum_pravatar PASSED           [ 87%]
  tests/test_photos.py::test_crop_to_circle_basic PASSED                   [ 89%]
  tests/test_photos.py::test_crop_to_circle_custom_destination PASSED      [ 92%]
  tests/test_photos.py::test_crop_to_circle_nonexistent_file PASSED        [ 94%]
  tests/test_photos.py::test_avif_magic_bytes_detection PASSED             [ 97%]
  tests/test_photos.py::test_crop_to_circle_root_export PASSED             [100%]
  ```

### B. Static Code Analysis (Ruff Linter)
* **Execution Command:** `python -m ruff check src/ tests/`
* **Baseline Result:** **All checks passed! (0 errors, 0 warnings)**

### C. Build & Distribution Artifacts
* **Execution Command:** `python -m build`
* **Artifacts in `dist/`:**
  - `dist/fakex-0.2.0-py3-none-any.whl` (Wheel distribution)
  - `dist/fakex-0.2.0.tar.gz` (Source distribution)
* **Twine Integrity:** Clean metadata, valid description and dependencies.

---

## 🗃️ 3. Source File Inventory at Freeze Point

| Module Path | Lines of Code | Status |
| :--- | :---: | :--- |
| `src/fakex/__init__.py` | 35 | Active Baseline |
| `src/fakex/__main__.py` | 9 | Active Baseline |
| `src/fakex/engine.py` | 134 | Active Baseline |
| `src/fakex/async_engine.py` | 130 | Active Baseline |
| `src/fakex/models.py` | 74 | Active Baseline |
| `src/fakex/gui.py` | 1302 | Active Baseline |
| `src/fakex/cli/app.py` | 182 | Active Baseline |
| `src/fakex/cli/display.py` | 38 | Active Baseline |
| `src/fakex/exporters/json_exporter.py` | 23 | Active Baseline |
| `src/fakex/exporters/csv_exporter.py` | 58 | Active Baseline |
| `src/fakex/exporters/sqlite_exporter.py` | 112 | Active Baseline |
| `src/fakex/locales/base.py` | 63 | Active Baseline |
| `src/fakex/locales/registry.py` | 91 | Active Baseline |
| `src/fakex/locales/bd.py` | 119 | Active Baseline |
| `src/fakex/locales/in_locale.py` | 128 | Active Baseline |
| `src/fakex/locales/gb.py` | 128 | Active Baseline |
| `src/fakex/photos/providers.py` | 79 | Active Baseline |
| `src/fakex/photos/fetcher.py` | 122 | Active Baseline |
| `src/fakex/photos/cropper.py` | 63 | Active Baseline |

---

## 🔒 4. Forensic Defect Matching Matrix (Stage 5 Hardening Target)

| Defect ID | Category | Target File | Impact Summary | Target Phase |
| :---: | :--- | :--- | :--- | :---: |
| `DEF-01` | GUI / Swallowed Error | `src/fakex/gui.py` | Treeview row select/double-click calls nonexistent `_update_persona_ui` | Phase 2 |
| `DEF-02` | Exporters / Polymorphism | `src/fakex/exporters/*` | Single `Persona` raises `AttributeError: tuple has no id` | Phase 1 |
| `DEF-03` | Core Engine / RNG | `src/fakex/engine.py`, `locales/*` | Custom locales use global `random`, breaking seed determinism | Phase 1 |
| `DEF-04` | Locales / Data Integrity | `src/fakex/locales/registry.py` | `faker.country()` assigns random countries (e.g. Zimbabwe) to US cities | Phase 1 |
| `DEF-05` | Async Engine / Public API | `src/fakex/async_engine.py` | Missing `async def generate_persona()` on `AsyncFakex` | Phase 3 |
| `DEF-06` | GUI / Feature Disconnect | `src/fakex/gui.py` | Circular avatar cropping missing in Desktop GUI Studio | Phase 2 |
| `DEF-07` | GUI / User Feedback | `src/fakex/gui.py` | Quick exports silently return without message if persona not loaded | Phase 2 |
| `DEF-08` | CLI / Redundant Code | `src/fakex/cli/app.py` | CLI bypasses engine crop parameter and re-implements loop | Phase 3 |
| `DEF-09` | GUI / Async Reporting | `src/fakex/gui.py` | Batch progress bar stuck at 0% during parallel photo downloads | Phase 2 |
| `DEF-10` | GUI / Input Validation | `src/fakex/gui.py` | Batch tab does not swap inverted age range `min > max` | Phase 2 |
| `DEF-11` | Tests / State Pollution | `tests/test_locales.py` | Permanent mutation of `_CUSTOM_PROVIDERS` without cleanup | Phase 1 |
| `DEF-12` | Packaging / Dead Code | `pyproject.toml` | Orphan `mimesis` optional dependency with zero codebase usage | Phase 3 |

---

## 🔒 5. Baseline Freeze Declaration
The initial pre-hardening codebase was formally frozen at version `0.2.0` with **39/39 tests passing**.

---

## 🏆 6. Production Release Baseline: Version `v0.2.1` Frozen & Verified

- **Release Version:** `v0.2.1` (Official Production Release)
- **Timestamp:** 2026-11-18T16:50:00+06:00
- **Release Status:** PRODUCTION READY 🚀
- **Automated Test Suite:** **48 / 48 PASSED in 4.98s (100% Green)**
- **Static Code Analysis:** `ruff check src/ tests/` → **All checks passed! (0 errors, 0 warnings)**
- **Built Distribution Packages (`dist/`):**
  - `fakex-0.2.1-py3-none-any.whl` (47,556 bytes)
  - `fakex-0.2.1.tar.gz` (203,012 bytes)
- **Defects Remediated:** 12 Forensic Production Defects (`DEF-01` to `DEF-12`) 100% remediated and regression tested.
- **Documentation Alignment:** 100% synchronized across `docs/`, `project/`, and `notes/`. Zero stale references.

---

## Append-only CI-RECOVERY-01 candidate note (2026-11-28)

Approved successor candidate on isolated fix/ci-recovery-01, not canonical main. Main baseline, historical GitLab and original failed run remain unchanged. Original raw logs independently inspected across all nine jobs: Ruff 0.17.6, 155 diagnostics each, 27 files, 15 rules (I001 28, UP006 22, RUF012 21, BLE001 20, UP035 19, UP045 14, S110 10, UP007 6, PIE790 4, RUF022 3, B008 2, SIM102 2, S112 2, PIE810 1, RUF100 1). Historical rule/config drift still unproven. Candidate targets only BL-01–03. Actual original failure reproduction and candidate acceptance required within the one approved CI run; status PENDING. No release authorization.


---

## Append-only CI-RECOVERY-01-A01 continuation (2026-11-28)

Prior candidate 614778eb02abb958506f77517dfd79c56aff103a / 86366f19f1198250a74b35e51ea0d93395482868 tested by CI #46097786256 (9/9 FAILURE): original 155 diagnostics and missing email-validator / controlled no-display Tk reproduced; candidate 9/9 clean import, one I001 remained; pytest/GUI/CLI not run. [Terminal evidence](https://github.com/vibtoolshq/Fakex/pull/1#issuecomment-7232345320). A01 scope is only exact Rich import formatting plus approved documentation. Canonical main unchanged; A01 acceptance PENDING, release NO-GO.


---

## Append-only A02 continuation (2026-11-28)

A01 tested head 5f2391a4a5076eebf574c41e8857215cdf824270 / 153808e774b2f5556860d95e100fcb3e8ef409c0, CI #46098267931: 441/441 regression executions PASS, zero lint, all Tk and email gates PASS, G11 Windows real CLI cp1252 failure across Python 3.10–3.12. [Terminal report](https://github.com/vibtoolshq/Fakex/pull/1#issuecomment-7232414594). A02 candidate only shared CLI encoding boundary and additive subprocess coverage. Canonical main unchanged; acceptance PENDING.


---

## Append-only A02-A01 continuation (2026-11-28)

A02 candidate fb5f3f5f1233323084a221efcf54d683fd0a90dc / 29889fca9c56980a33dbd311e2e98cc103e43d0d, CI #46098762863: clean install/import 9/9 PASS, one I001 per job, runtime gates skipped. [Terminal evidence](https://github.com/vibtoolshq/Fakex/pull/1#issuecomment-7232474628). A02-A01 adds only the Ruff-confirmed blank line and approved documentation. Exact Ruff preflight unavailable in isolated agent environment; candidate acceptance pending. Canonical main unchanged.


---

## DEP-01 continuation (candidate, not a canonical baseline change)

DEP-01 (2026-11-28): BL-04 only; candidate acceptance PENDING. requirements.txt delegates to editable .[dev]; public pyproject.toml unchanged. constraints-ci.txt captures the accepted CI #46099618052 pip freeze inventory, excluding editable Fakex (checked separately at 0.2.1) and default pip-freeze bootstrap exclusions. Pip 26.3 explicitly pinned as observed; build isolation/backend artifacts are not locked. Four version splits (annotated-doc, dnspython, Pillow, Typer), three Python 3.10-only packages (backports-asyncio-runner, exceptiongroup, tomli), and two Windows-only packages (colorama, tzdata). Exact expected inventory per clean environment: Linux/macOS 31 on 3.10, 28 on 3.11/3.12; Windows 33 on 3.10, 30 on 3.11/3.12. All nine source inventories independently compared to generated markers before CI; no speculative dependency upgrade. Two independent venv installs with -c constraints-ci.txt, canonical -e .[dev] and -r requirements.txt; both pip check, editable import, pip version and exact full pip-freeze package set/version validation. Preserve existing matrix, lint, Tk, tests and CLI gates; old CI-RECOVERY-01 branch-specific evidence conditions unchanged. One PR CI only, 50 test definitions / 51 collected cases, exact source/test/metadata identity. No hash lock, wheel/sdist acceptance, security certification or production release authority. Canonical BASELINE-02 main 3ea0642a9b5d7a5335b1002193421f021d2c33b0 / e1d6da0247c6b1c462653f533e46d3c73ecbce65 remains unchanged; new candidate only on fix/dep-01.


---

## DEP-01-MERGE-01-A02 — additive native Tk diagnostic qualification

DEP-01-MERGE-01-A02 — native Tk qualification candidate. Main 61879c2ee8fc327c2994857a685a6c6504949474 / a4d36c4d3a0ef1dec1ff9fb35dd3ac18745f734d, previous main CI #46104263896 FAILURE (Windows 3.11 job 140853370190: native Tk constructor could not read ttk/scrollbar.tcl; 458/459 tests, 18/18 dependency inventories). Prior successful PR #46103727141 and failure report https://github.com/vibtoolshq/Fakex/pull/2#issuecomment-7233377565 preserved. Read-only RCA identified same recorded Python/runner and dependency versions, GUI passes before/after, real external file opener and uncancelled startup timer as isolation concerns, not established causes. Underlying cause UNKNOWN. Additive Windows/Python 3.11 diagnostics generate an untracked temporary observer in RUNNER_TEMP, snapshot seven known Tcl/Tk scripts/binaries (readability, size, SHA-256, mtime, stable read), capture executable/base prefix/allowlisted environment and actual Tcl/Tk versions/library paths, execute five bare roots and five Fakex roots in separate bounded subprocesses (one process per type, no retry). Observe original five GUI tests before/after and at report failure via pytest hookwrapper without creating roots in pytest, changing assertions, order, command or outcome. Final always-run qualification checks complete observations, stable native file hashes, probe results and original JUnit 51 cases; always-run artifact upload retains JUnit for all jobs and target native diagnostic JSONL/script for 30 days. Original matrix, dependency checks, source/tests, manifests and release workflow unchanged. Timing can be perturbed by observation; a passing instrumented run is NOT REPRODUCED, not proof of repair. If any gate fails STOP; only one PR CI. Candidate acceptance pending. Main integration remains BLOCKED until separately authorized closure; production NO-GO.


## FINAL-HARDEN-01 candidate — implementation, acceptance pending

FINAL-FIX-01 main closure d9f00dcce8f726cd7522ec9e6eb898e66877fdfb / ab2f49cf0756c5158eb18c403c2e6f8860c9b381, #46110630454 9/9 PASS, #46110375464 independent 3/3 PASS and A/B causality verified for new environment workflow failure; historical native root cause UNKNOWN accepted as documented residual risk. BL-04–08 closed. BL-09–10 candidate: fixed seven missing docs manifest entries; bounded image pipeline now rejects non-identity HTTP content encoding before decoded buffer (resource boundary; preserve image formats/fallback); explicit build-tool constraints and original 62 regression cases retained with four additive security/manifest/release-contract checks; release workflow tag push auto-publication replaced by explicit dispatch, final successful main qualification, exact provenance/tag/sha and verified artifacts; non-publishing qualification verifies wheel/sdist source identity, Twine, installed SDK/CLI/GUI, bounded stability, actual dependency security and external provider behavior. Current main unprotected; connector has no branch-protection mutation action and PC is read-only, governance gate remains OPEN until authorized admin action/evidence. No blind runtime dependency changes, release, tag, deployment or GitLab mutation. Candidate CI pending. Build constraints are version pins, not full hash lock. No production-ready claim.


## FINAL-HARDEN-01 corrective candidate — Python 3.10 EOL security closure (2026-11-28)

Canonical main d9f00dcce8f726cd7522ec9e6eb898e66877fdfb / ab2f49cf0756c5158eb18c403c2e6f8860c9b381 remains accepted FINAL-FIX-01 baseline (main CI #46110630454); BL-04–08 closed with documented historical native residual risk. Candidate predecessor ae656d1d3c97b54717e6022faa1846681855d8e9 / 0ba7a09b7ff2823dce78205e0c0afc9bbe998a33: #46111114215 594/594 regressions, #46111114315 9/12 qualification jobs. On all three Python 3.10 platforms, installed audit reports identify Pillow 12.3.0 (42 advisory records) and dnspython 2.8.0 (2 records); compatible official patched releases require >=3.11. Historical failure artifacts and source evidence preserved at PR #5 comment 7234574887. Explicit user-authorized support contract retirement (Python 3.10 upstream EOL 2026-10-01), minimum >=3.11, tested matrix 3.11/3.12 on three OSes; require Pillow>=13.0.0 and dnspython>=2.9.2 in distribution metadata, retain known 3.11/3.12 pins, update CI and documentation. No application source changes; all 66 test cases/assertions retained, additional metadata assertions in existing distribution test and build/installed qualification. Historical Windows diagnostics workflow remains unchanged and branch-specific, not a current support declaration. Source findings: S311 x3 mock RNG noncryptographic; S608 x1 SQLite escaped identifiers and bound parameters, tested; S606/S603/S607 x5 local OS file-open and trusted PATH boundary, no confirmed application injection, no blanket suppression. Prior scanner output preserved and new audit required. Build constraints are version pins not a complete artifact hash lock. Governance blocker: available authenticated CLI accounts all return admin=false/push=false; main unprotected, no release environment, no rulesets. GitHub connector lacks required admin/dispatch actions. No permission bypass; merge blocked until owner configures protection and final dispatch is authorized/possible. Corrective CI acceptance PENDING. Version 0.2.1 unchanged, no tag/release/deployment/GitLab mutation.
