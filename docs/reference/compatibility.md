# Compatibility Reference

This document outlines the operating system, interpreter, and environment compatibility matrix for `fakex`.

---

## 🐍 Python Version Compatibility

| Python Version | Status | CI Verification | Notes |
| :--- | :--- | :--- | :--- |
| **Python 3.12** | **Tier 1 (Supported)** | Verified | Full feature support. Recommended for best performance. |
| **Python 3.11** | **Tier 1 (Supported)** | Verified | Full feature support. |
| **Python 3.10** | **Tier 1 (Supported)** | Verified | Minimum supported Python version. |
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
