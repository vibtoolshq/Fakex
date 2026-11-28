# Manifest: `project/` Directory

This manifest tracks all documentation and technical deep-dives inside the `project/` knowledge base.

| File Name | Category | Primary Focus | Status | Last Updated |
| :--- | :--- | :--- | :--- | :--- |
| `README.md` | Overview | Purpose, scope, and engineering guidelines for `project/` | Active | 2026-11-17 |
| `MANIFEST.md` | Inventory | Detailed catalog of all files and modules in this directory | Active | 2026-11-18 |
| `codebase_deep_dive.md` | Code Reference | Exhaustive function-by-function, file-by-file, and logic-by-logic map | Active | 2026-11-18 |
| `architecture_overview.md` | System Design | High-level subsystem architecture, dependency rationale, and flowcharts | Active | 2026-11-17 |
| `setup_and_internals.md` | Build & Packaging | Hatchling packaging, editable installs, pytest setup, and virtual envs | Active | 2026-11-18 |
| `changelog_and_phases.md` | History & Phases | Exhaustive technical phase logs, implementation milestones, and updates | Active | 2026-11-18 |

---

*Note: As per repository rules, every new file created in `project/` must be cataloged here immediately.*



## FINAL-HARDEN-01 corrective candidate — Python 3.10 EOL security closure (2026-11-28)

Canonical main d9f00dcce8f726cd7522ec9e6eb898e66877fdfb / ab2f49cf0756c5158eb18c403c2e6f8860c9b381 remains accepted FINAL-FIX-01 baseline (main CI #46110630454); BL-04–08 closed with documented historical native residual risk. Candidate predecessor ae656d1d3c97b54717e6022faa1846681855d8e9 / 0ba7a09b7ff2823dce78205e0c0afc9bbe998a33: #46111114215 594/594 regressions, #46111114315 9/12 qualification jobs. On all three Python 3.10 platforms, installed audit reports identify Pillow 12.3.0 (42 advisory records) and dnspython 2.8.0 (2 records); compatible official patched releases require >=3.11. Historical failure artifacts and source evidence preserved at PR #5 comment 7234574887. Explicit user-authorized support contract retirement (Python 3.10 upstream EOL 2026-10-01), minimum >=3.11, tested matrix 3.11/3.12 on three OSes; require Pillow>=13.0.0 and dnspython>=2.9.2 in distribution metadata, retain known 3.11/3.12 pins, update CI and documentation. No application source changes; all 66 test cases/assertions retained, additional metadata assertions in existing distribution test and build/installed qualification. Historical Windows diagnostics workflow remains unchanged and branch-specific, not a current support declaration. Source findings: S311 x3 mock RNG noncryptographic; S608 x1 SQLite escaped identifiers and bound parameters, tested; S606/S603/S607 x5 local OS file-open and trusted PATH boundary, no confirmed application injection, no blanket suppression. Prior scanner output preserved and new audit required. Build constraints are version pins not a complete artifact hash lock. Governance blocker: available authenticated CLI accounts all return admin=false/push=false; main unprotected, no release environment, no rulesets. GitHub connector lacks required admin/dispatch actions. No permission bypass; merge blocked until owner configures protection and final dispatch is authorized/possible. Corrective CI acceptance PENDING. Version 0.2.1 unchanged, no tag/release/deployment/GitLab mutation.
