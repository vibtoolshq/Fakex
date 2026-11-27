# Configuration & Localization Guide

This guide details how to configure deterministic reproducibility, regional localizations, custom provider extensions, and filesystem paths in Fakex.

---

## 🎲 Deterministic Reproducibility (`seed`)

In automated testing and continuous integration (CI), non-deterministic test data can produce flaky test runs. Fakex guarantees 100% reproducible test fixtures across all platforms when an integer seed is supplied.

```python
from fakex import Fakex

# Run A
engine_a = Fakex(locale="en_US", seed=999)
user_a = engine_a.generate_persona()

# Run B
engine_b = Fakex(locale="en_US", seed=999)
user_b = engine_b.generate_persona()

assert user_a.full_name == user_b.full_name
assert user_a.contact.email == user_b.contact.email
assert user_a.address.full_address == user_b.address.full_address
```

### Deterministic Photo Catalog Hashing (`MED-01`)
Python's built-in `hash()` function is randomized per-process by design (`PYTHONHASHSEED`). To ensure deterministic photo selection across multiple processes and operating systems, Fakex computes index offsets using `zlib.crc32`:

```python
# Cross-runtime deterministic portrait index
idx = zlib.crc32(seed_val.encode("utf-8")) % len(catalog)
```

---

## 🌍 Deep Localization Architecture

Fakex includes both specialized regional providers with authentic cultural heuristics and generic support for all standard Faker locales.

```mermaid
graph TD
    User([Developer / Caller]) --> Engine[Fakex / AsyncFakex]
    Engine --> Registry{LocaleRegistry.get_provider}
    Registry -- "bn_BD" --> BD[BangladeshLocaleProvider]
    Registry -- "hi_IN" --> IN[IndiaLocaleProvider]
    Registry -- "en_GB" --> GB[UKLocaleProvider]
    Registry -- "Other Valid Locale" --> Generic[GenericFakerLocaleProvider]
    Registry -- "Invalid Locale" --> Fallback[Fallback to en_US with Warning]
```

---

## 🏛️ Specialized Locale Providers

### 1. Bangladesh (`bn_BD`)
* **Provider:** `fakex.locales.bd.BangladeshLocaleProvider`
* **Features:**
  - Authentic Bangladeshi male and female first and last names.
  - Authentic administrative divisions (Dhaka, Chittagong, Rajshahi, Khulna, Barisal, Sylhet, Rangpur, Mymensingh) with realistic 4-digit postal codes.
  - Realistic telecom operator prefixes:
    - Grameenphone: `017`, `013`
    - Robi / Airtel: `018`, `016`
    - Banglalink: `019`, `014`
    - Teletalk: `015`
  - **Latin Email Fallback (`CRIT-01`):** Automatically transliterates Bengali Unicode characters into RFC-compliant ASCII email usernames (`rafiq.ahmed42@gmail.com`), preventing `pydantic.ValidationError` on email validation.

### 2. India (`hi_IN`)
* **Provider:** `fakex.locales.in_locale.IndiaLocaleProvider`
* **Features:**
  - Common Indian names across North, South, East, and West demographics.
  - Realistic 28 states and union territories (Maharashtra, Karnataka, Delhi, Tamil Nadu, West Bengal, Gujarat, etc.) with authentic 6-digit PIN codes.
  - Realistic Indian mobile numbers with `+91` national format and standard telecom operator bands (`98xxx`, `94xxx`, `70xxx`).

### 3. United Kingdom (`en_GB`)
* **Provider:** `fakex.locales.gb.UKLocaleProvider`
* **Features:**
  - Traditional and contemporary British given names and surnames.
  - Royal Mail compliant outward and inward postal code patterns (e.g. `SW1A 1AA`, `EC1A 1BB`, `M1 1AA`, `B1 1AA`).
  - UK mobile format with `+44 7xxx` allocation.

### 4. Standard Global Locales
Any standard Faker locale (e.g. `de_DE`, `ja_JP`, `fr_FR`, `es_ES`, `zh_CN`, `it_IT`, `pt_BR`) is supported out-of-the-box via `GenericFakerLocaleProvider`.

---

## 🛡️ Locale Fallback Guard (`HIGH-03`)

If an unrecognized locale is supplied (e.g. `locale="invalid_LOCALE"`):

```python
engine = Fakex(locale="non_existent_locale")
```
*Console Warning Output:*
```text
[Fakex] Warning: Invalid locale 'non_existent_locale'. Falling back to 'en_US'.
```
The engine automatically recovers, initializes `en_US`, and continues normal execution without crashing.

---

## 📂 Download Paths & Tilde Expansion (`MED-04`)

When specifying download directories for profile photos, Fakex supports relative paths, absolute paths, and home directory tilde (`~`) prefixes:

```python
# Tilde expanded to C:\Users\Username\photos on Windows or /home/username/photos on Linux
engine.generate_persona(
    photo_source="real",
    download_dir="~/my_test_fixtures/avatars"
)
```
Parent directories are created automatically (`mkdir(parents=True, exist_ok=True)`).
