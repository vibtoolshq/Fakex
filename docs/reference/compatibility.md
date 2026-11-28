# Compatibility Reference

This document outlines the operating system, interpreter, and environment compatibility matrix for `fakex`.

---

## 🐍 Python Version Compatibility

| Python Version | Status | CI Verification | Notes |
| :--- | :--- | :--- | :--- |
| **Python 3.12** | **Tier 1 (Supported)** | Verified | Full feature support. Recommended for best performance. |
| **Python 3.11** | **Tier 1 (Supported)** | Verified | Full feature support. |
| **Python 3.10** | **Retired (EOL)** | Historical only | Not supported by the current contract. |
| **Python 3.9 & older** | **Unsupported** | N/A | Missing modern union type operators (`Path | str`) and Pydantic v2 optimizations. |

---

## 💻 Operating System Compatibility

| Operating System | Architecture | CLI & SDK | Desktop GUI (`fakex gui`) | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Ubuntu / Debian** | x86_64, aarch64 | ✅ Yes | ✅ Yes (Requires `python3-tk`) | Full headless and containerized CI support. |
| **Fedora / RHEL** | x86_64, aarch64 | ✅ Yes | ✅ Yes (Requires `python3-tkinter`) | Supported. |
| **macOS (Sonoma, Ventura)** | Apple Silicon, Intel | ✅ Yes | ✅ Yes | Native Cocoa Tkinter support. |
| **Windows 10 / 11** | x64, ARM64 | ✅ Yes | ✅ Yes | Native Windows GUI support. |
| **Docker Containers** | Any Linux base | ✅ Yes | ⚠️ Headless only | Standard container deployments. |

---

## 🐳 Docker & Headless CI Environments

Fakex is designed to run seamlessly in headless environments like Docker containers, Kubernetes jobs, and CI/CD pipelines (GitHub Actions, GitLab CI, Jenkins).

When running in headless Docker environments, do not invoke `fakex gui`. All other commands (`fakex generate`, Python SDK, and SQLite exporters) execute with zero display server dependencies.


## Current support contract (2026-11-28)

Python 3.10 reached upstream end of life on 2026-10-01 and is retired from this development/release candidate. Package metadata requires Python >=3.11; the supported qualification matrix is Python 3.11 and 3.12 on Linux, Windows and macOS. Newer runtimes are not qualified by this matrix. Pillow >=13.0.0 and dnspython >=2.9.2 are required; the accepted 3.11/3.12 dependency inventories retain Pillow 13.0.0 and dnspython 2.9.2. Historical 3.10 results and security failures remain in Git/CI evidence, not current support claims. Corrective acceptance is pending; no production release is authorized.
