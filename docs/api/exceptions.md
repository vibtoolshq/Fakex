# Exceptions & Failure Modes Reference

This document catalogs all exceptions raised by Fakex, error conditions, boundary failure guards, and automatic recovery mechanisms.

---

## 🛑 Exceptions Raised by Fakex

Fakex adheres to standard Python exception practices, raising built-in exceptions when unrecoverable preconditions are violated.

| Exception Class | Raising Function / Method | Trigger Condition | Mitigation / Resolution |
| :--- | :--- | :--- | :--- |
| **`RuntimeError`** | `crop_to_circle(...)` | Pillow library is not installed in the current environment. | Run `pip install pillow` or `pip install "fakex[dev]"`. |
| **`FileNotFoundError`** | `crop_to_circle(...)` | The source `image_path` does not exist on the filesystem. | Ensure profile photo was downloaded successfully before cropping. |
| **`pydantic.ValidationError`** | `Persona(...)` / `Contact(...)` | Constructing models with invalid email strings or ages outside `[0, 120]`. | Pass valid RFC email formats or use the engine's built-in generator. |
| **`typer.Exit(code=1)`** | `fakex generate` CLI | User passes `--count <= 0` or specifies an existing directory as `--output`. | Specify `--count >= 1` and provide a file path (e.g. `-o users.json`). |
| **`OSError` / `PermissionError`**| `export_json`, `export_csv`, `export_sqlite` | Destination directory is write-protected or disk is full. | Check filesystem permissions for the target output path. |

---

## 🛡️ Built-in Resilience & Automatic Recovery (Zero Crash Policies)

Rather than failing abruptly on edge cases or network fluctuations, Fakex incorporates fault-tolerant heuristics across all modules:

### 1. Bengali Script Email Transliteration (`CRIT-01`)
* **Risk:** Pydantic's `EmailStr` rejects non-ASCII Unicode characters (e.g. `রফিক.আহমেদ@gmail.com`).
* **Recovery:** The provider sanitizes first and last names, transliterating or falling back to clean Latin characters (`rafiq.ahmed42@gmail.com`), guaranteeing zero validation errors.

### 2. Inverted Age Range Auto-Correction (`CRIT-03`)
* **Risk:** Passing `age_range=(65, 18)` would cause Python's `random.randint(65, 18)` to crash with `ValueError: empty range for randrange()`.
* **Recovery:** Swaps lower and upper values:
  ```python
  lower = max(0, min(min_age, max_age))
  upper = min(120, max(min_age, max_age))
  ```

### 3. Invalid Locale Fallback (`HIGH-03`)
* **Risk:** Passing an unsupported or misspelled locale (e.g. `locale="non_existent"`) crashes Faker with `AttributeError` or `ValueError`.
* **Recovery:** Caught gracefully; logs a warning and falls back to `"en_US"`.

### 4. Empty or None Gender Handling (`MED-03`)
* **Risk:** Passing `None` or `""` for gender.
* **Recovery:** Coerces input to `"random"` and selects between `"male"` or `"female"`.

### 5. HTTP Network Failures & Photo Candidate Waterfall
* **Risk:** External CDN unavailability or rate limiting during photo download.
* **Recovery:** Sequentially tries prioritized candidate URLs (Unsplash → Pravatar). If all fail, returns `PhotoDetails(local_path=None)` without terminating the persona generation batch.
