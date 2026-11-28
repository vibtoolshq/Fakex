<div align="center">

# 🎭 Fakex
### *High-Performance Synthetic Persona & Mock Bio-Data Generator for Software Testing, QA Automation, and Database Seeding*

[![PyPI Version](https://img.shields.io/badge/pypi-v0.2.1-blue.svg?style=for-the-badge&logo=pypi&logoColor=white)](https://pypi.org/project/fakex/)
[![Python Versions](https://img.shields.io/badge/python-3.11%20%7C%203.12-3776AB.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg?style=for-the-badge)](LICENSE)
[![Tests Passing](https://img.shields.io/badge/tests-28%2F28%20passing-success.svg?style=for-the-badge&logo=pytest&logoColor=white)](tests/)
[![Type Safety](https://img.shields.io/badge/types-Pydantic%20v2-E92063.svg?style=for-the-badge&logo=pydantic&logoColor=white)](https://docs.pydantic.dev/)
[![Code Style: Ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg?style=for-the-badge&logo=ruff&logoColor=white)](https://astral.sh/ruff)
[![Crafted by Vib Tools](https://img.shields.io/badge/Crafted%20by-Vib%20Tools-0284C7.svg?style=for-the-badge)](https://vib.tools/)

<p align="center">
  <b>100% Privacy-Preserving Synthetic Test Fixtures • Ultra-HD Studio Headshots • Direct SQLite Database Seeding • Dual Sync/Async Engines • Desktop Studio GUI & Rich CLI</b>
</p>

[Key Features](#-key-features) •
[Use Cases](#-intended-use-cases) •
[Installation](#-installation) •
[Quickstart](#-quickstart) •
[Direct SQLite Seeding](#-direct-sqlite-database-seeding) •
[Desktop Studio GUI](#-desktop-studio-gui) •
[CLI Reference](#-cli-usage) •
[Automation Recipes](#-browser-automation-recipes) •
[Documentation](#-documentation) •
[Author & Company](#-author--company)

---

</div>

> [!IMPORTANT]
> **🔒 100% Synthetic & Privacy-Preserving Data:**  
> **Fakex** is an open-source development and QA testing utility designed strictly for local database seeding, automated end-to-end testing (Playwright, Selenium, Cypress), and UI prototyping. All generated names, telephone patterns, addresses, and professional bios are entirely synthetic, non-confidential mock records created to comply with global privacy frameworks (GDPR, CCPA, HIPAA) by avoiding the use of real customer PII (Personally Identifiable Information) in staging and test environments.

---

## 📌 What is Fakex?

**Fakex** is an open-source Python library and desktop studio engineered by **[Vib Tools](https://vib.tools/)** to solve one of the most frustrating bottlenecks in modern software testing: **generating realistic, culturally coherent, and strictly validated test data**.

Standard mock generators often produce disjointed string dictionaries and dead image URLs that break automated pipelines. **Fakex** bridges this gap by providing:
1. **Strict Type Safety:** Native **Pydantic v2** models with runtime validation for RFC-compliant emails, normalized age bounds, and ISO dates.
2. **Verified High-Resolution Photos:** Automatically downloads and verifies **800x800 to 1024x1024** studio portraits on your local filesystem, returning real `pathlib.Path` objects for 1-click test file uploads.
3. **Pillow Circular Avatar Cropping:** Automatic anti-aliased circular alpha-mask PNG clipping for modern user interface testing.
4. **Direct SQLite Database Seeding:** Zero-dependency, atomic database generation with indexed tables (`email`, `country`) ready for immediate SQL queries.
5. **Deep Cultural Localization:** Specialized authentic datasets for Bangladesh (`bn_BD`), India (`hi_IN`), United Kingdom (`en_GB`), and 40+ international regions.
6. **Dual Synchronous & Asynchronous Engines:** Generator streaming (`Fakex.stream_personas()`) for zero-memory spikes on 1M records, and chunked concurrent I/O (`AsyncFakex`) for 20x faster bulk operations.

---

## 🎯 Intended Use Cases

| Domain | How Fakex Accelerates Your Workflow |
| :--- | :--- |
| **🧪 QA & E2E Test Automation** | Supply Playwright, Selenium, or Cypress with realistic names, mobile numbers, and valid local photo file paths for form-submission tests. |
| **🗄️ Database Seeding & Stress Testing** | Seed local SQLite, PostgreSQL, MySQL, or MongoDB instances with thousands of realistic records in seconds. |
| **🎨 Frontend UI & Wireframe Prototyping** | Populate Figma, Storybook, React, or Vue interfaces with diverse, human-looking personas rather than repetitive "John Doe" placeholders. |
| **🛡️ Privacy Compliance (GDPR/HIPAA)** | Keep real customer data out of development, QA, and CI/CD pipelines by replacing production dumps with synthetic mock fixtures. |
| **⚡ Microservice & API Benchmarking** | Generate high-throughput mock JSON payloads to test API latency, pagination, and database indexing. |

---

## 🌟 Comparison: Standard Faker vs. Fakex

| Capability | Standard Faker | Fakex 🎭⚡ |
| :--- | :---: | :---: |
| **Strict Type Safety** | ❌ Loose strings / dicts | ✅ **Pydantic v2 Models (`Persona`, `Address`, `Contact`)** |
| **Verified Profile Photos** | ❌ Dummy URLs (often 404) | ✅ **800x800 & 1024x1024 Verified Local Image Files** |
| **Circular Avatar Cropping** | ❌ None | ✅ **Native Pillow Alpha-Masked Circular PNGs** |
| **Direct SQLite Database Seeding**| ❌ Manual SQL scripts | ✅ **Native `export_sqlite()` with auto-indexed columns** |
| **Automation File Paths** | ❌ None | ✅ **Absolute `pathlib.Path` for 1-click file upload** |
| **Deep Regional Realism** | ⚠️ Generic random words | ✅ **Authentic operators, postcodes, & division data** |
| **Interactive Desktop Studio** | ❌ None | ✅ **Built-in Compact `Fakex Studio` (Tkinter + PIL)** |
| **Terminal Experience** | ❌ Basic text output | ✅ **Rich CLI with live progress bars & tables** |
| **Bulk Seeding Speed** | ⚠️ Sequential & Slow | ✅ **Async I/O (`httpx` + `asyncio`) with connection pooling** |
| **Export Formats** | ⚠️ Manual conversion | ✅ **Native SQLite (`.db`), JSON, and flat CSV** |

---

## 🚀 Key Features

- 🌍 **Culturally Accurate Locales:** Specialized providers for Bangladesh (`bn_BD` dual-script & telecom prefixes `017`, `018`, `019`), India (`hi_IN` authentic states, PIN codes, & IT bios), United Kingdom (`en_GB` valid postcodes, mobile series, & FinTech bios), plus 40+ international locales.
- 📸 **High-Resolution Photo Pipeline:** Asynchronously downloads **800x800 studio portraits** (Unsplash CDN) and **1024x1024 AI faces** (ThisPersonDoesNotExist) with binary magic-byte sniffing (JPEG, PNG, WebP) to reject corrupted payloads.
- ✂️ **Circular Avatar Auto-Cropping:** Built-in Pillow utility generates transparent circular PNG avatars with 2x supersampled Lanczos anti-aliasing (`--crop-circle`).
- 💾 **Direct SQLite Database Exporter:** Seed `.db` or `.sqlite` files directly using Python's standard library with primary keys and indexed query fields.
- 🛡️ **Pydantic v2 Runtime Validation:** Validates RFC-compliant email formatting, clamps age ranges safely `[0, 120]`, and ensures clean serialization.
- ⚡ **Zero-Memory Streaming:** Stream 100,000+ records via generator pipelines without memory exhaustion.
- 🖥️ **Compact Desktop Studio GUI:** Sleek 920x640 visual lab with a 2-column balanced grid, 1-click clipboard copy, and zero UI freezes.
- 💻 **Modern Terminal CLI:** Powered by Typer and Rich with ANSI color tables, spinners, and live progress bars.

---

## 📦 Installation

Install Fakex using `pip`:

```bash
pip install fakex
```

### Modern Package Managers (Fastest):

```bash
# Using uv (recommended)
uv add fakex

# Using poetry
poetry add fakex
```

### Standalone CLI Application (Zero Dependency Conflicts):

To install Fakex purely as a global command-line tool in an isolated environment:

```bash
# Using pipx
pipx install fakex

# Using uv tool
uv tool install fakex
```

### Zero-Install Instant Run (via `uvx`):

```bash
uvx fakex generate -c 3 -l en_US
```

---

## ⚡ Quickstart

### 1. Python API (Single Synthetic Persona)

```python
import fakex

# Generate a complete synthetic persona with an Ultra-HD portrait
persona = fakex.generate(
    locale="bn_BD",
    gender="female",
    age_range=(22, 35),
    photo_source="real",  # "real" (800x800), "ai" (1024x1024), "dice" (512x512), "none"
    download_dir="./downloads/photos",
)

print(f"Name: {persona.full_name}")
print(f"Phone: {persona.contact.phone}")            # e.g., "01712345678"
print(f"Email: {persona.contact.email}")            # e.g., "nusrat.jahan22@example.com"
print(f"Address: {persona.address.full_address}")  # e.g., "Dhanmondi, Road #7, Dhaka 1205, Bangladesh"
print(f"Photo on Disk: {persona.photo.local_path}") # Absolute Path ready for file uploads!
```

### 2. High-Speed Async Batch Generation

Download dozens or hundreds of personas and profile photos concurrently:

```python
import asyncio
from fakex import AsyncFakex

async def main():
    afx = AsyncFakex(locale="en_GB", max_connections=25)

    # Concurrently generate 50 UK personas with HD portraits in seconds
    personas = await afx.generate_batch(
        count=50,
        age_range=(25, 40),
        photo_source="real",
        download_dir="./profiles"
    )

    print(f"Successfully generated {len(personas)} personas.")
    print(f"First persona photo saved at: {personas[0].photo.local_path}")

asyncio.run(main())
```

---

## 🗄️ Direct SQLite Database Seeding

Seed test databases directly without writing boilerplate SQL scripts or installing third-party ORMs:

```python
from fakex import Fakex, export_sqlite

fx = Fakex(locale="hi_IN")
personas = fx.generate_batch(count=500, photo_source="none")

# Export directly to an indexed SQLite database file
db_path = export_sqlite(personas, file_path="seed_users.db", table_name="users")
print(f"Seeded SQLite database at: {db_path}")
```

### Querying the Seeded Database:

```sql
SELECT full_name, email, city, country, job_title 
FROM users 
WHERE country = 'India' 
LIMIT 5;
```

---

## ✂️ Circular Avatar Auto-Cropping

Generate transparent, circular PNG avatars for modern web applications:

```python
from fakex import Fakex
from fakex.photos import crop_to_circle

fx = Fakex()
user = fx.generate_persona(photo_source="real")

# Automatically generate a transparent circular PNG avatar
if user.photo and user.photo.local_path:
    circle_avatar = crop_to_circle(user.photo.local_path)
    print(f"Circular PNG Avatar: {circle_avatar}")
    # e.g., ./downloads/photos/38499cd6_female_circle.png
```

---

## 🖥️ Desktop Studio GUI

Fakex includes **Fakex Studio**, an interactive desktop application for manual QA testing, real-time persona generation, and visual photo inspection.

### Launch the GUI:

```bash
# Option 1: Direct CLI Command
fakex gui

# Option 2: Python module launcher
python -m fakex.gui

# Option 3: QA Test launcher
python tests/gui_app.py
```

### Studio Features:
- **Compact 920x640 Grid Layout:** Eliminates screen overflow on standard 1366x768 laptop displays.
- **Zero UI Freeze Architecture:** Instant offline boot (<0.005s) with background image processing.
- **Symmetrical 2-Column Grid:** Balanced cards for Contact & Identifiers alongside Location & Address.
- **1-Click Copy Buttons:** Dedicated clipboard buttons for Phone, Email, Username, Full Address, and Automation File Path.
- **Batch Seeding Studio:** Generate 10 to 1,000+ records with a live progress bar, zebra-striped table, and CSV/JSON export.
- **Raw JSON Inspector:** Dark-themed syntax viewer for Pydantic serialized JSON.

---

## 💻 CLI Usage

Fakex provides a first-class terminal interface built with **Typer** and styled with **Rich**:

### Generate Personas via Terminal:

```bash
# 1. Quick terminal preview of 3 personas
fakex generate -c 3 -l bn_BD

# 2. Seed an SQLite database with 1,000 records
fakex generate -c 1000 -l en_US -o dev_users.sqlite --no-preview

# 3. Download real HD headshots with automatic circular avatar cropping
fakex generate -c 10 -p real --crop-circle -o users.csv

# 4. High-speed bulk generation (5,000 records to JSON in < 2 seconds)
fakex generate -c 5000 -l hi_IN -o bulk_users.json --no-preview
```

### CLI Flags & Options:

| Flag | Short | Type | Default | Description |
| :--- | :---: | :---: | :---: | :--- |
| `--count` | `-c` | Integer | `1` | Number of personas to generate (must be >= 1). |
| `--locale` | `-l` | String | `en_US` | Country/locale code (`bn_BD`, `hi_IN`, `en_GB`, `en_US`, etc.). |
| `--gender` | `-g` | Choice | `random` | Gender filter (`male`, `female`, `random`). |
| `--min-age` | | Integer | `18` | Minimum age threshold (auto-clamped between 0 and 120). |
| `--max-age` | | Integer | `65` | Maximum age threshold. |
| `--photo` | `-p` | Choice | `none` | Profile photo type (`none`, `real`, `ai`, `dice`). |
| `--photo-dir` | | Path | `./downloads/photos` | Local directory to save downloaded photos. |
| `--crop-circle` | | Boolean | `False` | Automatically crop headshots into transparent circular PNG avatars. |
| `--output` | `-o` | Path | `None` | Export destination (supports `.sqlite`, `.db`, `.json`, `.csv`). |
| `--preview / --no-preview` | | Boolean | `True` | Display a stylized Rich table in the terminal. |
| `--seed` | `-s` | Integer | `None` | Seed value for deterministic output. |

---

## 🤖 Browser Automation Recipes

Because Fakex returns verified **absolute filesystem paths** for every downloaded image, integrating photo uploads into browser automation tests requires only **1 line of code**:

### Playwright (Python):

```python
from playwright.sync_api import sync_playwright
import fakex

user = fakex.generate(locale="bn_BD", photo_source="real")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://app.example.com/signup")

    page.fill("#name", user.full_name)
    page.fill("#email", user.contact.email)
    page.fill("#phone", user.contact.phone)

    # 1-Line Photo File Upload using verified absolute path!
    page.set_input_files("#avatar-input", str(user.photo.local_path))

    page.click("#submit")
    browser.close()
```

### Selenium WebDriver:

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
import fakex

user = fakex.generate(locale="en_GB", photo_source="real")

driver = webdriver.Chrome()
driver.get("https://app.example.com/signup")

driver.find_element(By.ID, "email").send_keys(user.contact.email)
# Direct send_keys to HTML file input element
driver.find_element(By.ID, "profile_pic").send_keys(str(user.photo.local_path))
driver.find_element(By.ID, "btn-submit").click()
driver.quit()
```

---

## 🗺️ Documentation

Comprehensive documentation is available in the [`docs/`](docs/) directory:

- [Documentation Hub](docs/index.md)
- [Getting Started Guide](docs/getting-started.md)
- [Fakex Studio Desktop GUI Manual](docs/gui-user-guide.md)
- [Python API Reference](docs/python-api.md)
- [CLI Reference Guide](docs/cli.md)
- [Photo Providers & Caching Engine](docs/photo-providers.md)
- [Smart Localization & Cultural Datasets](docs/localization.md)
- [Automation & Database Seeding Integrations](docs/automation-integrations.md)

---

## 🤝 Contributing

We welcome contributions from the global open-source community! Please review our [Contribution Guidelines](CONTRIBUTING.md) and [Code of Conduct](CODE_OF_CONDUCT.md) before submitting pull requests.

---

## 🔒 Security & Privacy

For security vulnerability reporting and responsible disclosure protocols, please see [SECURITY.md](SECURITY.md) or contact our security team at [support@vibtools.io](mailto:support@vibtools.io).

---

## 🏢 Author & Company

**Fakex** is an open-source project actively engineered and maintained by **[Vib Tools](https://vib.tools/)**.

- **Author & Maintainer:** **[Vib Tools](https://vib.tools/)** (Vib Tools Open Source Team)
- **Official Website:** [https://vib.tools/](https://vib.tools/)
- **General Inquiries:** [hello@vibtools.io](mailto:hello@vibtools.io)
- **Technical Support:** [support@vibtools.io](mailto:support@vibtools.io)
- **Phone / WhatsApp:** [+880 1795-470603](https://wa.me/8801795470603)
- **Head Office:** 5660 Kochakata, Nageswari, Kurigram, Rangpur, Bangladesh

### Connect with Vib Tools:
[![GitHub](https://img.shields.io/badge/GitHub-vibtoolshq-181717?style=flat-square&logo=github)](https://github.com/vibtoolshq)
[![Website](https://img.shields.io/badge/Website-vib.tools-0284C7?style=flat-square&logo=google-chrome&logoColor=white)](https://vib.tools/)
[![X / Twitter](https://img.shields.io/badge/X-@vibtools-000000?style=flat-square&logo=x)](https://x.com/vibtools)
[![Facebook](https://img.shields.io/badge/Facebook-vib.tools-1877F2?style=flat-square&logo=facebook)](https://www.facebook.com/vib.tools)
[![Instagram](https://img.shields.io/badge/Instagram-@vib.tools-E4405F?style=flat-square&logo=instagram)](https://www.instagram.com/vib.tools/)

---

## 📄 License

This project is open-source software licensed under the terms of the [MIT License](LICENSE).  
Copyright © 2026 **[Vib Tools](https://vib.tools/)**. All rights reserved.


## Current support contract (2026-11-28)

Python 3.10 reached upstream end of life on 2026-10-01 and is retired from this development/release candidate. Package metadata requires Python >=3.11; the supported qualification matrix is Python 3.11 and 3.12 on Linux, Windows and macOS. Newer runtimes are not qualified by this matrix. Pillow >=13.0.0 and dnspython >=2.9.2 are required; the accepted 3.11/3.12 dependency inventories retain Pillow 13.0.0 and dnspython 2.9.2. Historical 3.10 results and security failures remain in Git/CI evidence, not current support claims. Corrective acceptance is pending; no production release is authorized.
