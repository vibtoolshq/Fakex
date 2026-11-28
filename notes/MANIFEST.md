# Manifest: `notes/` Directory

> **BASELINE-02 — CURRENT AUTHORITATIVE FREEZE (2026-11-28, Asia/Dhaka).** CI-RECOVERY-01 COMPLETE on canonical main; development CI baseline GREEN, production NO-GO. Tested merge SHA `0468c70bafb0fbf7fe0ae68a47f9daba385a9d61`, tree `a13c36f47ee942188c55b2c54e85af7b3b5bc3be`; accepted main CI [#46099618052](https://github.com/vibtoolshq/Fakex/actions/runs/46099618052) SUCCESS, 9/9 jobs, 459/459 regressions, zero Ruff diagnostics. [Closure](https://github.com/vibtoolshq/Fakex/pull/1#issuecomment-7232595986). This documentation-only successor preserves tested source/test/workflow/dependency identity; its own commit/tree are determined from Git after commit, not a separately tested SHA. All earlier RED/PENDING labels below are historical and superseded. BL-04–10 remain open; next phase requires separate scope approval.

This manifest tracks all files and subdirectories located within the `notes/` workspace.

| File / Subfolder | Category | Description | Current Status | Last Updated |
| :--- | :--- | :--- | :---: | :---: |
| `README.md` | Overview | Folder purpose, usage rules, and guidelines for developers | Active | 2026-11-17 |
| `MANIFEST.md` | Inventory | Catalog of all files, descriptions, and statuses in `notes/` | Active | 2026-11-18 |
| `forensic_production_codebase_audit.md` | Production Audit | Exhaustive forensic source audit: 12 verified defects, empirical proofs & roadmap | Active 🔬 | 2026-11-18 |
| `baseline_freeze.md` | Baseline Snapshot | Canonical BASELINE-02 accepted CI freeze, historical BASELINE-01 and findings | Active (CI FROZEN / RELEASE NO-GO) | 2026-11-28 |
| `production_hardening_plan.md` | Hardening Plan | Stage 5 hardening plan: 12 verified defects, root causes & strict scope locks | Active 🛡️ | 2026-11-18 |
| `phased_implementation_roadmap.md`| Roadmap | Stage 5 A-Z master roadmap: 3 sequential phases, step-by-step execution | Active 🚀 | 2026-11-18 |
| `phase_execution_tracker.md` | Progress Tracker| Historical Stage 5/6 tracker with BASELINE-02 closure override | Active | 2026-11-28 |
| `error_handling_matrix.md` | Error Handling | Production error handling matrix: existing boundaries vs target guards | Active 🛡️ | 2026-11-18 |
| `feature_working_status.md` | Feature Registry| Production feature matrix: 40 working capabilities, 12 remediations completed | Active 🟢 | 2026-11-18 |
| `current_plan.md` | Action Plan | Current resume gate; CI-RECOVERY-01 closed; next scope pending | Active | 2026-11-28 |
| `forensic_codebase_audit_report.md` | Forensic Audit (Stage 4) | Stage 4 forensic audit report (18 defects archived) | Archived 📜 | 2026-11-18 |
| `forensic_audit_report.md` | Security & QA | Comprehensive forensic codebase audit, vulnerability analysis, and bug taxonomy | Active | 2026-11-17 |
| `dev_log.md` | Execution Log | Chronological phase logs plus BASELINE-01/02 evidence records | Active | 2026-11-28 |
| `VIB_TOOLS_COMPANY_AUTHOR_MASTER_CONTEXT.md` | Context | Master company and author context source of truth (Vib Tools) | Active 🏛️ | 2026-11-16 |

---

*Note: Whenever a new note or plan is created in this folder, it must be indexed here immediately.*

---

## CI-RECOVERY-01 tracking (2026-11-28)

Existing documents only: current_plan.md records approved scope, dev_log.md records candidate changes and outcome, phase_execution_tracker.md tracks gates, baseline_freeze.md preserves original baseline and append-only recovery evidence. No new notes file. Candidate acceptance PENDING.


---

## DEP-01 tracking (2026-11-28)

Existing notes only; current_plan.md records exact approved scope, dev_log.md candidate implementation, phase_execution_tracker.md D01–D15, baseline_freeze.md historical continuation. New root constraints-ci.txt is a dependency constraints file, not a new notes document. Candidate acceptance pending; BASELINE-02 remains canonical.


## FINAL-HARDEN-01 candidate — implementation, acceptance pending

FINAL-FIX-01 main closure d9f00dcce8f726cd7522ec9e6eb898e66877fdfb / ab2f49cf0756c5158eb18c403c2e6f8860c9b381, #46110630454 9/9 PASS, #46110375464 independent 3/3 PASS and A/B causality verified for new environment workflow failure; historical native root cause UNKNOWN accepted as documented residual risk. BL-04–08 closed. BL-09–10 candidate: fixed seven missing docs manifest entries; bounded image pipeline now rejects non-identity HTTP content encoding before decoded buffer (resource boundary; preserve image formats/fallback); explicit build-tool constraints and original 62 regression cases retained with four additive security/manifest/release-contract checks; release workflow tag push auto-publication replaced by explicit dispatch, final successful main qualification, exact provenance/tag/sha and verified artifacts; non-publishing qualification verifies wheel/sdist source identity, Twine, installed SDK/CLI/GUI, bounded stability, actual dependency security and external provider behavior. Current main unprotected; connector has no branch-protection mutation action and PC is read-only, governance gate remains OPEN until authorized admin action/evidence. No blind runtime dependency changes, release, tag, deployment or GitLab mutation. Candidate CI pending. Build constraints are version pins, not full hash lock. No production-ready claim.


## FINAL-HARDEN-01 corrective candidate — Python 3.10 EOL security closure (2026-11-28)

Canonical main d9f00dcce8f726cd7522ec9e6eb898e66877fdfb / ab2f49cf0756c5158eb18c403c2e6f8860c9b381 remains accepted FINAL-FIX-01 baseline (main CI #46110630454); BL-04–08 closed with documented historical native residual risk. Candidate predecessor ae656d1d3c97b54717e6022faa1846681855d8e9 / 0ba7a09b7ff2823dce78205e0c0afc9bbe998a33: #46111114215 594/594 regressions, #46111114315 9/12 qualification jobs. On all three Python 3.10 platforms, installed audit reports identify Pillow 12.3.0 (42 advisory records) and dnspython 2.8.0 (2 records); compatible official patched releases require >=3.11. Historical failure artifacts and source evidence preserved at PR #5 comment 7234574887. Explicit user-authorized support contract retirement (Python 3.10 upstream EOL 2026-10-01), minimum >=3.11, tested matrix 3.11/3.12 on three OSes; require Pillow>=13.0.0 and dnspython>=2.9.2 in distribution metadata, retain known 3.11/3.12 pins, update CI and documentation. No application source changes; all 66 test cases/assertions retained, additional metadata assertions in existing distribution test and build/installed qualification. Historical Windows diagnostics workflow remains unchanged and branch-specific, not a current support declaration. Source findings: S311 x3 mock RNG noncryptographic; S608 x1 SQLite escaped identifiers and bound parameters, tested; S606/S603/S607 x5 local OS file-open and trusted PATH boundary, no confirmed application injection, no blanket suppression. Prior scanner output preserved and new audit required. Build constraints are version pins not a complete artifact hash lock. Governance blocker: available authenticated CLI accounts all return admin=false/push=false; main unprotected, no release environment, no rulesets. GitHub connector lacks required admin/dispatch actions. No permission bypass; merge blocked until owner configures protection and final dispatch is authorized/possible. Corrective CI acceptance PENDING. Version 0.2.1 unchanged, no tag/release/deployment/GitLab mutation.
