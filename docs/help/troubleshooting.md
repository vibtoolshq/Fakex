# Troubleshooting Guide

This guide provides actionable solutions for common issues, runtime warnings, and environment errors encountered when using Fakex.

---

## 🛠️ Common Issues & Resolutions

### 1. `RuntimeError: Pillow is required for circular avatar cropping`
* **Root Cause:** Calling `crop_to_circle()` or using the CLI flag `--crop-circle` when Pillow is not installed in the active virtual environment.
* **Resolution:** Install Pillow into your environment:
  ```bash
  pip install pillow
  # Or install with dev extras
  pip install "fakex[dev]"
  ```

---

### 2. `[Fakex] Warning: Invalid locale '...'. Falling back to 'en_US'.`
* **Root Cause:** An unrecognized or misspelled locale code was supplied to `Fakex` or `AsyncFakex`.
* **Behavior:** Fakex's fault-tolerant guard (`HIGH-03`) catches the error, outputs this warning, and safely initializes `"en_US"` to prevent the application from crashing.
* **Resolution:** Pass a supported locale code (e.g. `"bn_BD"`, `"hi_IN"`, `"en_GB"`, `"en_US"`, or any valid Faker locale string). Run `fakex locales` to inspect available specialized locales.

---

### 3. Photo Downloads Are Slow or Timing Out
* **Root Cause:** External CDN latency or restrictive network firewalls blocking image downloads.
* **Resolutions:**
  1. **Instant Offline Mode:** If photos are not strictly required for your test, set `photo_source="none"`. Generation will complete in under 5 milliseconds with zero network requests.
  2. **Increase HTTP Timeout:** When using `AsyncFakex`, increase the timeout and adjust connection concurrency:
     ```python
     engine = AsyncFakex(timeout=25.0, max_connections=10)
     ```

---

### 4. `Error: --output '...' is an existing directory`
* **Root Cause:** In the CLI, passing a folder path (e.g. `-o ./data/`) rather than a target file path.
* **Resolution:** Provide a complete file name with a supported extension:
  ```bash
  # Valid file paths
  fakex generate -o ./data/personas.json
  fakex generate -o ./data/personas.csv
  fakex generate -o ./data/personas.sqlite
  ```

---

### 5. `ModuleNotFoundError: No module named '_tkinter'` on Headless Linux / Docker
* **Root Cause:** Running `fakex gui` in a headless Docker container or minimal Linux installation without Tkinter installed.
* **Resolution:** 
  - For automated CI/CD and Docker containers, use `fakex generate` or the Python SDK headlessly (Tkinter is not required).
  - If you need to run the GUI on Debian/Ubuntu:
    ```bash
    sudo apt-get update && sudo apt-get install -y python3-tk
    ```

---

### 6. SQLite Table Collision
* **Issue:** Overwriting or appending records to an existing SQLite table.
* **Resolution:** Use the `if_exists` parameter on `export_sqlite`:
  ```python
  # Drops and recreates the table
  export_sqlite(personas, "db.sqlite", table_name="users", if_exists="replace")

  # Preserves existing rows and appends new personas
  export_sqlite(personas, "db.sqlite", table_name="users", if_exists="append")
  ```
