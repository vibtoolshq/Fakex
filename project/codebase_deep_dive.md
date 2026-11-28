# Codebase Deep Dive: Exhaustive Technical Reference

> **Document Purpose:** An exhaustive, function-by-function, file-by-file, and logic-by-logic technical anatomy ("নাড়ীভুঁড়ি ও খুঁটিনাটি") of the entire **Fakex** codebase.

---

## 🗺️ 1. Complete File & Module Directory Map

```text
src/fakex/
├── __init__.py               # Top-level public package exports and metadata
├── __main__.py               # Direct module CLI entry point (python -m fakex)
├── models.py                 # Pydantic v2 type schemas, validation constraints, and enums
├── engine.py                 # Core synchronous generator client (Fakex)
├── async_engine.py           # Core asynchronous batch client (AsyncFakex)
├── gui.py                    # Complete desktop GUI Studio application (Tkinter + ttk + PIL)
├── cli/
│   ├── __init__.py           # CLI package init
│   ├── app.py                # Typer CLI application entry point and commands
│   └── display.py            # Rich console and table presentation helpers
├── locales/
│   ├── __init__.py           # Locales package exports
│   ├── base.py               # Abstract BaseLocaleProvider contract
│   ├── bd.py                 # Specialized high-accuracy dataset provider for Bangladesh (bn_BD)
│   ├── in_locale.py          # Specialized high-accuracy dataset provider for India (hi_IN)
│   ├── gb.py                 # Specialized high-accuracy dataset provider for United Kingdom (en_GB)
│   └── registry.py           # LocaleRegistry and GenericFakerLocaleProvider fallback
├── photos/
│   ├── __init__.py           # Photos package exports
│   ├── cropper.py            # Pillow circular avatar alpha-masking utility (crop_to_circle)
│   ├── fetcher.py            # PhotoFetcher engine (sync/async download, magic-byte check, disk storage)
│   └── providers.py          # PhotoProvider candidate URL generator (800x800 & 1024x1024 CDN catalogs)
└── exporters/
    ├── __init__.py           # Exporters package exports
    ├── json_exporter.py      # Pydantic-to-JSON file serializer
    ├── csv_exporter.py       # Flattened CSV dictionary writer
    └── sqlite_exporter.py    # Direct SQLite database exporter with indices
```

---

## 🔍 2. Module-by-Module Technical Inspection

### A. Data Schemas: `src/fakex/models.py`
- **Why this module exists:** Guarantees strict type safety across the entire lifecycle of a persona. Prevents unexpected runtime types (e.g. string age instead of integer, invalid email strings) before data is pushed to databases or test runners.
- **Why Pydantic v2 was chosen:** Written in Rust core (`pydantic-core`), Pydantic v2 is up to 20x faster than v1, has native RFC email validation (`EmailStr`), and exports directly to JSON and dicts with zero boilerplate.

#### Classes & Fields:
1. `GenderEnum(str, Enum)`:
   - Values: `MALE = "male"`, `FEMALE = "female"`, `RANDOM = "random"`.
   - Purpose: Enforces valid gender arguments across CLI, GUI, and Python API.
2. `PhotoProviderEnum(str, Enum)`:
   - Values: `NONE = "none"`, `REAL = "real"`, `AI = "ai"`, `DICE = "dice"`, `PRAVATAR = "pravatar"`.
3. `Address(BaseModel)`:
   - Fields: `street (str)`, `city (str)`, `state_or_division (str)`, `postal_code (str)`, `country (str)`, `full_address (str)`.
   - Purpose: Normalized geographic location object.
4. `Contact(BaseModel)`:
   - Fields: `email (EmailStr)`, `phone (str)`, `username (str)`.
   - Validation: `EmailStr` ensures strict syntax compliance (contains `@`, valid domain).
5. `ProfessionalBio(BaseModel)`:
   - Fields: `job_title (str)`, `company (str)`, `industry (str)`, `skills (List[str])`, `summary (str)`.
   - Purpose: Realistic employment and career profile details for mock resumes and QA accounts.
6. `PhotoDetails(BaseModel)`:
   - Fields: `provider (str)`, `url (Optional[str])`, `local_path (Optional[Path])`.
   - Logic: `local_path` is a resolved `pathlib.Path` pointing to the exact file on disk.
7. `Persona(BaseModel)`:
   - Fields: `id (str)` (UUIDv4), `first_name (str)`, `last_name (str)`, `full_name (str)`, `gender (str)`, `birthdate (date)`, `age (int, ge=0, le=120)`, `address (Address)`, `contact (Contact)`, `bio (ProfessionalBio)`, `photo (Optional[PhotoDetails])`.
   - Config: `model_config = ConfigDict(arbitrary_types_allowed=True)`.

---

### B. Synchronous Engine: `src/fakex/engine.py`
- **Why this module exists:** Serves standard scripts, single-user generation, Jupyter Notebooks, and unit tests without requiring an async loop.
- **Where the logic lives:** `src/fakex/engine.py`.

#### Methods:
1. `Fakex.__init__(locale: str = "en_US", seed: Optional[int] = None)`:
   - Initializes `faker.Faker(locale)`.
   - If `seed` is provided, calls `faker.seed_instance(seed)` and initializes an instance-isolated RNG `self.rng = random.Random(seed)` (preventing global process state pollution; `BUG-03`).
   - Resolves provider through `LocaleRegistry.get_provider(locale, self.faker)`.
2. `_calculate_birthdate(min_age: int, max_age: int) -> Tuple[date, int]`:
   - Calculates age uniformly between `min_age` and `max_age`.
   - Offsets days randomly between 0 and 364 days so birthdates do not all align to today's date.
3. `generate_persona(gender, age_range, photo_source, download_dir, crop_circle=False) -> Persona`:
   - Resolves gender (`male` or `female` if `random`).
   - Calls `provider.generate_name()`, `provider.generate_address()`, `provider.generate_contact()`, and `provider.generate_bio()`.
   - If `photo_source != "none"`, delegates to `PhotoFetcher.fetch_photo_sync()`.
   - If `crop_circle=True` and a photo was downloaded, auto-crops to circular alpha-masked PNG (`BUG-11`).
   - Instantiates and validates the `Persona` object.
4. `stream_personas(count, gender, age_range, photo_source, download_dir) -> Generator[Persona, None, None]`:
   - Memory-efficient generator using `yield` for processing 10,000+ personas without holding them all in RAM at once.
5. `generate_batch(count, ...) -> List[Persona]`:
   - Returns full list materialized from `stream_personas()`.

---

### C. Asynchronous Engine: `src/fakex/async_engine.py`
- **Why this module exists:** Handles bulk generation with concurrent network downloads. When generating 100 personas with photos, sequential downloads would take 50+ seconds; `AsyncFakex` completes all 100 in 2-3 seconds using non-blocking HTTP worker pools.
- **Core Library:** `httpx.AsyncClient` with `asyncio.Semaphore` pool limiting.

#### Methods:
1. `AsyncFakex.__init__(locale, seed, max_connections=20, timeout=10.0)`:
   - Configures connection pool limits, HTTP timeouts, and initializes isolated `self.rng = random.Random(seed)` (`BUG-03`).
2. `_create_unhydrated_persona(gender, age_range) -> Persona`:
   - Generates the persona text and address data in-memory without waiting for network photos (`photo=None`).
3. `generate_persona(gender="random", age_range=(18, 65), photo_source="none", download_dir="./downloads/photos", crop_circle=False) -> Persona`:
   - Asynchronously generates a single validated `Persona` instance with optional photo download and circular avatar cropping (`DEF-05`), establishing full API parity with synchronous `Fakex.generate_persona()`.
4. `generate_batch(count, gender, age_range, photo_source, download_dir, crop_circle=False) -> List[Persona]`:
   - Creates `count` unhydrated personas in microseconds.
   - If `photo_source == "none"`, returns immediately.
   - Creates `httpx.AsyncClient` with `httpx.Limits(max_connections=20)`.
   - Spawns concurrent tasks bounded by `asyncio.Semaphore(self.max_connections)`.
   - **Chunked Concurrency Execution (`HIGH-02`):** Rather than scheduling all coroutines at once, processes personas in bounded chunks of 50 via `asyncio.gather(*tasks)` to prevent memory spikes and socket pool exhaustion on large batches.
   - Hydrates each persona with its respective `PhotoDetails`, applying `crop_to_circle` directly if requested.

---

### D. Photo Downloader & Providers: `src/fakex/photos/`
- **Files:** `providers.py` and `fetcher.py`.
- **Why this module exists:** Standard mock libraries return dummy URLs (which break or 404). Fakex downloads verified, high-resolution (800x800 to 1024x1024) images directly to the local filesystem and provides absolute file paths.

#### 1. `PhotoProvider` (`src/fakex/photos/providers.py`):
- `MALE_PORTRAITS` & `FEMALE_PORTRAITS`: Curated lists of 24+ studio-quality, diverse headshots hosted on Unsplash CDN with parameters `w=800&h=800&fit=crop&crop=faces&q=85`.
- `get_candidate_urls(provider, gender, seed) -> List[str]`:
  - Returns a prioritized list of candidate URLs for the requested provider.
  - **Deterministic Indexing (`MED-01`):** Uses `zlib.crc32(seed_val.encode('utf-8')) % len(catalog)` as process-independent hashing, guaranteeing the exact same photo URL for a given seed across separate Python processes regardless of `PYTHONHASHSEED`.
  - `real`: `[Unsplash HD (800x800), Pravatar HD (800x800)]`.
  - `ai`: `[https://thispersondoesnotexist.com/random-person.jpeg (1024x1024), Unsplash HD, Pravatar HD]`.
  - `dice`: `[https://api.dicebear.com/9.x/avataaars/png?seed={seed}&size=512, Pravatar HD]`.
  - `pravatar`: `[https://i.pravatar.cc/800?u={seed}]`.
- `get_url(provider, gender, seed) -> str`: Returns the primary candidate.

#### 2. `PhotoFetcher` (`src/fakex/photos/fetcher.py`):
- `DEFAULT_HEADERS`: Uses standard browser headers (`User-Agent`, `Accept: image/...`) to prevent CDN blocks.
- `__init__(download_dir, timeout, max_connections)`:
  - Resolves path using `Path(download_dir).expanduser().resolve()` (`MED-04`), supporting user home directory paths like `~/photos`.
- `is_valid_image(content: bytes) -> bool`:
  - **Critical Security/Integrity Check:** Inspects the raw magic bytes:
    - JPEG: starts with `\xff\xd8\xff`
    - PNG: starts with `\x89PNG\r\n\x1a\n`
    - WebP: starts with `RIFF....WEBP`
    - GIF: starts with `GIF8`
    - AVIF: ISO BMFF box `content[4:8] == b"ftyp"` with `b"avif"` in brands (`BUG-05`)
  - Rejects any HTML error page or truncated byte buffer before saving to disk.
- `detect_image_extension(content: bytes) -> str` (`MED-02`, `BUG-05`):
  - Returns true extension (`jpg`, `png`, `webp`, `gif`, `avif`) by examining response byte headers rather than relying on assumed or requested extension.
- `fetch_photo_async()` and `fetch_photo_sync()`:
  - Iterates over candidate URLs with automatic fallback.
  - Downloads, verifies magic bytes, determines true extension dynamically, and writes to `download_dir / f"{persona_id}_{gender}.{ext}"`.
  - Returns `PhotoDetails(provider, url, local_path=file_path.resolve())`.

#### 3. `Circular Cropper` (`src/fakex/photos/cropper.py`):
- `crop_to_circle(image_path, output_path=None) -> Path`:
  - Opens image, converts to `RGBA` mode, and performs centered square cropping based on `min(width, height)`.
  - Creates 2x supersampled circular mask with `PIL.ImageDraw.Draw` and scales down using Lanczos interpolation for razor-sharp antialiasing.
  - Applies mask to alpha channel and writes transparent PNG avatar to disk (`<name>_circle.png`).
  - Supports `--crop-circle` flag in Typer CLI.

---

### E. Localization Subsystem: `src/fakex/locales/`
- **Files:** `base.py`, `bd.py`, `in_locale.py`, `registry.py`.
- **Why this module exists:** Generic mock generators produce unrealistic names or fake invalid phone numbers. This subsystem allows deep, country-accurate data rules.

#### 1. `BaseLocaleProvider` (`src/fakex/locales/base.py`):
- Abstract interface requiring:
  - `generate_name(gender) -> Tuple[first, last, full]`
  - `generate_address() -> Address`
  - `generate_contact(first, last) -> Contact`
  - `generate_bio() -> ProfessionalBio`

#### 2. `BangladeshLocaleProvider` (`src/fakex/locales/bd.py`):
- **Why special?** Bangladesh data is notoriously difficult to mock accurately with generic Faker (Faker's bn_BD often produces pure Bengali script which breaks English databases, or uses invalid phone numbers).
- **Datasets:**
  - `MALE_FIRST_NAMES` (Tanvir, Arif, Rafiqul, Farhan, Mehedi, etc.)
  - `FEMALE_FIRST_NAMES` (Nusrat, Sadia, Fatima, Mim, Ayesha, etc.)
  - `SURNAMES` (Ahmed, Chowdhury, Rahman, Hossain, Islam, Khan, etc.)
  - `OPERATOR_PREFIXES`: Exact Bangladeshi mobile operators: `017`, `013` (Grameenphone), `018` (Robi), `019`, `014` (Banglalink), `015` (Teletalk).
  - `BD_DIVISIONS`: Real combinations of division, city, postal code, and famous streets (Dhanmondi 1205, Gulshan-2 1212, Uttara 1230, Agrabad 4100, Zindabazar 3100, etc.).
- **Logic:**
  - Generates 11-digit mobile numbers with valid prefixes.
  - Produces sanitized email addresses and usernames using Latin transliterations.
  - Specialized Bangladeshi tech sector professional bios generating authentic local tech employers (`bKash`, `Pathao`, `Chaldal`, `ShopUp`, `Brain Station 23`, `TigerIT`, `Kona Software Lab`) (`BUG-18`).

#### 3. `IndiaLocaleProvider` (`src/fakex/locales/in_locale.py`):
- **Why special?** Provides authentic Indian mock personas with real telecom operator series, accurate Indian states/cities, and tech hub bios.
- **Datasets:**
  - `MALE_FIRST_NAMES` (Rahul, Amit, Rohit, Rajesh, Suresh, Vikram, Aditya, Arjun, etc.)
  - `FEMALE_FIRST_NAMES` (Priya, Ananya, Neha, Pooja, Sneha, Shreya, Deepika, Sunita, etc.)
  - `SURNAMES` (Sharma, Patel, Verma, Singh, Gupta, Kumar, Joshi, Rao, Reddy, Mehta, etc.)
  - `OPERATOR_PREFIXES`: Authentic Indian mobile series: `98`, `99`, `97`, `96`, `95`, `91`, `88`, `87`, `80`, `79`, `78`, `70`.
  - `IN_DIVISIONS`: 20 real combinations of state, city, PIN code, and prominent landmarks (Colaba Mumbai 400001, Koramangala Bengaluru 560034, Connaught Place Delhi 110001, Hitec City Hyderabad 500081, etc.).
- **Logic:**
  - Generates 10-digit mobile numbers prefixed with `+91 `.
  - Produces sanitized email addresses (`clean_first.clean_last<num>@domain`).
  - Specialized Indian tech sector professional bios (TCS, Infosys, Wipro, Razorpay, Swiggy, Flipkart).

#### 4. `UKLocaleProvider` (`src/fakex/locales/gb.py`):
- **Why special?** Provides authentic British mock personas with real UK mobile numbers, authentic alphanumeric postcodes, and localized tech/FinTech bios.
- **Datasets:**
  - `MALE_FIRST_NAMES` (Oliver, George, Harry, Jack, Noah, Charlie, Jacob, Alfie, Freddie, Oscar, etc.)
  - `FEMALE_FIRST_NAMES` (Olivia, Amelia, Isla, Ava, Emily, Isabella, Mia, Poppy, Ella, Lily, etc.)
  - `SURNAMES` (Smith, Jones, Taylor, Brown, Williams, Wilson, Johnson, Davies, Robinson, Wright, etc.)
  - `OPERATOR_PREFIXES`: Authentic UK mobile series: `71`, `72`, `73`, `74`, `75`, `76`, `77`, `78`, `79`.
  - `UK_DIVISIONS`: 19 real combinations of county/region, city, postal code, and prominent landmarks (Westminster London SW1A 1AA, Oxford Street London W1D 3QU, Piccadilly Manchester M1 1AD, Princes Street Edinburgh EH1 1YZ, etc.).
- **Logic:**
  - Generates 10-digit mobile numbers prefixed with `+44 7XXX XXXXXX`.
  - Produces sanitized email addresses (`clean_first.clean_last<num>@domain`).
  - Specialized UK tech & FinTech bios (Revolut, Monzo, Arm Holdings, DeepMind, Wise, Deliveroo).

#### 5. `LocaleRegistry` (`src/fakex/locales/registry.py`):
- Maps `locale` codes to specialized providers (`"bn_BD" -> BangladeshLocaleProvider`, `"hi_IN" -> IndiaLocaleProvider`, `"en_GB" -> UKLocaleProvider`).
- Supports isolated pseudo-random number generator propagation (`rng: Optional[random.Random] = None`) into all locale providers, preventing global Python `random` pollution and guaranteeing 100% reproducible personas for fixed seeds (`DEF-03`).
- Maintains `LOCALE_COUNTRY_MAP` mapping authentic country names (`en_US` -> `United States`, `de_DE` -> `Germany`, `fr_FR` -> `France`, `ja_JP` -> `Japan`) to generic locales, preventing Faker's default random global country selection (`DEF-04`).
- Public class methods:
  - `list_supported() -> List[str]`: Returns list of all officially registered locale codes (`BUG-14`).
  - `register_provider(locale: str, provider_cls: Type[BaseLocaleProvider]) -> None`: Allows runtime registration or replacement of locale providers by external libraries or plugins (`BUG-14`).
  - `unregister_provider(locale: str) -> None`: Removes custom registered providers, enabling clean test teardown without cross-test state contamination (`DEF-11`).
- Falls back to `GenericFakerLocaleProvider` for any other Faker locale (`en_US`, `de_DE`, `ja_JP`, etc.).

---

### F. Desktop GUI Studio: `src/fakex/gui.py`
- **Why this module exists:** Provides a complete visual interface for developers, QA testers, and non-technical stakeholders to test and generate personas in real-time.
- **Framework:** `tkinter` and `tkinter.ttk` (standard library, zero extra installation) combined with `PIL` (Pillow) for antialiased image thumbnail rendering.

#### Architectural Highlights:
1. **Compact, Production-Grade Grid Layout & Sizing:**
   - Window sized to `900x620` (minsize `840x560`), eliminating overflow on standard 1366x768 laptop displays while providing high information density.
   - Structured 2-column split (Left Parameters Sidebar ~260px | Right Persona Card ~600px).
   - Right card leverages a balanced 2-column grid (`grid(row=..., column=..., sticky="nsew")`):
     - Top Banner: 100x100 thumbnail with resolution meta and full name, title, vitals pill, and UUID.
     - Middle Grid: Column 0 features a compact `📞 Contact & Identifiers` card (Phone, Email, Username with 1-click copy buttons); Column 1 features `📍 Location & Address` card with 1-click copy.
     - Bottom Rows: Full-width `💼 Professional Biography & Skills` card and `🤖 Playwright / Selenium Upload Path` helper card.
   - Quick export actions in sidebar organized as a 2x2 grid (`📋 Copy JSON`, `💾 Save JSON`, `📄 Export CSV`, `📂 Open Dir`).
2. **Threaded Execution & Crash Resilience (`CRIT-02`):**
   - Methods `on_generate_single()` and `on_run_batch()` launch generation inside `threading.Thread(target=worker, daemon=True)`.
   - All worker logic is wrapped in `try...except Exception as exc:`. Any unexpected socket error or exception triggers `self.after(0, lambda: self._handle_gui_error(err, title))`, which restores disabled buttons (`self.btn_generate`, `self.btn_run_batch`) and displays an informative error dialog, eliminating application deadlocks.
   - UI updates are safely scheduled on the main thread via `self.after(0, callback)`.
   - Prevents the Tkinter window from freezing or showing "(Not Responding)" during network downloads.
3. **Accelerated Batch Generation (`HIGH-01`):**
   - In `on_run_batch()`, when profile photos are requested (`real`, `dice`, `ai`, `pravatar`), the worker thread leverages `AsyncFakex.generate_batch()` via `asyncio.run()`, performing concurrent HTTP downloads and slashing generation time for 25 personas from ~45 seconds down to ~2 seconds (a 20x speedup).
4. **Throttled Progress Dispatching (`LOW-01`):**
   - For high-count batches (500+ items), progress bar events are dispatched at calculated intervals (`max(1, count // 50)`) instead of every individual item, preventing saturation of the Tkinter event loop.
5. **Three Studio Tabs & Production Interactivity (Stage 4 & Stage 5 Hardening):**
   - **Tab 1: Single Persona Studio:** Generator sidebar, live card, 100x100 thumbnail, resolution badge (`HD 800x800 • 121 KB`), individual copy buttons, `✂️ Circular Avatar (PNG)` toggle (`DEF-06`), `[ 🔍 View HD ]` cross-platform viewer (`_open_file`), and quick exports including `📋 Copy JSON`, `💾 Save JSON`, `📄 Export CSV`, `🗄 Export SQLite` (`BUG-13`), and `📂 Open Photos Directory`. Photo dropdown default synchronized to `None (Skip Photos - High Speed)` to match 0.002s fast offline boot (`BUG-06`). Quick export and copy buttons surface informative warning dialogs if clicked before generating a persona (`DEF-07`).
   - **Tab 2: Batch Seeding Studio:** Clean 2-row control card featuring `Count`, `Locale`, `Gender` filter, `Age` range min/max controls with automatic inversion swapping and `[0, 120]` clamping (`DEF-10`), `✂️ Circular Avatar (PNG)` toggle (`DEF-06`), full 5-provider `Photo Source` dropdown (`BUG-10`), and action button. Provides live, incremental progress bar updates during async batch downloads via sub-batch execution (`DEF-09`). Fully interactive Treeview table with `<<TreeviewSelect>>` and `<Double-1>` event handlers backed by `_update_persona_ui` (`DEF-01`) syncing rows with Single Studio and JSON viewer. One-click export actions for JSON, CSV, and direct SQLite databases (`BUG-13`).
   - **Tab 3: Raw JSON Inspector:** ScrolledText dark-themed syntax viewer for Pydantic serialized JSON. Automatically live-updates with full formatted batch arrays on batch completion (`BUG-09`), and individual persona JSON on treeview row selection (`DEF-01`).
6. **Cross-Platform System Opener (`BUG-17`):**
   - `_open_file(target_path)` detects host operating system (`platform.system()`) and invokes native shell commands: `os.startfile` on Windows, `subprocess.run(["open", ...])` on macOS, and `subprocess.run(["xdg-open", ...])` on Linux, falling back safely to `webbrowser.open()`.

---

### G. CLI Subsystem: `src/fakex/cli/`
- **Files:** `app.py` and `display.py`.
- **Frameworks:**
  - `typer`: Modern type-hinted CLI framework.
  - `rich`: ANSI colors, spinners, live progress bars, and Unicode tables.

#### Commands in `src/fakex/cli/app.py`:
- **Help Shorthand & Top-Level Version:**
  - Standard `-h` flag alias supported across all commands via `context_settings={"help_option_names": ["-h", "--help"]}` (`BUG-15`).
  - Eager top-level `--version` / `-v` callback (`app.callback`) outputting version information and exiting cleanly with code 0 (`BUG-15`).
1. `fakex version`: Prints version banner and engine specs.
2. `fakex gui`: Launches `src/fakex/gui.py`.
3. `fakex locales`: Displays list of featured and supported locale codes.
4. `fakex generate`:
   - Flags: `--count/-c`, `--locale/-l`, `--gender/-g`, `--min-age`, `--max-age`, `--photo/-p`, `--photo-dir`, `--output/-o`, `--crop-circle`, `--preview/--no-preview`, `--seed/-s`.
   - `--output/-o` supports `.json`, `.csv`, `.sqlite`, and `.db` extensions for direct database and structured file export (`BUG-16`).
   - **Boundary Guards & Sanitization:**
     - Boundary validation on `--count`: Rejects `<= 0` values with clear error messages and status code 1.
     - Defensive age normalization: Auto-swaps and clamps `--min-age` and `--max-age` into safe `[0, 120]` bounds.
     - Path validation: Rejects directory paths passed to `--output` to prevent `PermissionError` file write crashes.
     - Tilde (`~`) user expansion for both `--photo-dir` and `--output`.
     - Direct Engine Parameter Forwarding (`DEF-08`): Passes `--crop-circle` directly into `stream_personas()` and `AsyncFakex.generate_batch()` without redundant post-generation O(N) secondary loops.
   - Uses `rich.progress.Progress` during execution.
   - Outputs rich ASCII/Unicode tables using `display.render_preview_table()`.

---

### H. Exporters: `src/fakex/exporters/`
Exporters support polymorphic inputs accepting either a single `Persona` instance or a sequence of personas (`Union[Persona, Sequence[Persona]]`), auto-wrapping single personas into a single-element list (`DEF-02`):
1. `export_json(personas, file_path, indent=2) -> Path`:
   - Serializes personas using `p.model_dump(mode="json")` to preserve ISO dates and strings.
   - Encodes with `ensure_ascii=False` to support UTF-8 (Bengali, Japanese, German umlauts, etc.).
2. `export_csv(personas, file_path) -> Path`:
   - Flattens nested models (`address.city`, `contact.email`, `bio.job_title`, `bio.summary`, `photo.local_path`) into clean tabular columns including professional summary headline, ready for spreadsheet viewing or SQL bulk imports.
3. `export_sqlite(personas, file_path, table_name="personas", if_exists="replace") -> Path`:
   - Seeds generated personas directly into a SQLite database file using Python's standard library `sqlite3`.
   - Uses safe identifier double-quoting `"{table_name}"` and non-alphanumeric index sanitization (`clean_idx`) supporting hyphenated/keyword table names (`BUG-01`).
   - Creates normalized `personas` table with UUID primary key, complete `summary` field (`BUG-02`), and indices on `email` and `country`.
   - Ensures reliable database handle closure on all operating systems (including Windows file locking) via `try...finally: conn.close()`.
   - Supports atomic batch transactions and append/replace modes.

---

### I. Test Suite & Verification: `tests/`
- **Files:** `test_engine.py`, `test_models.py`, `test_edge_cases.py`, `test_locales.py`, `test_photos.py`, `test_exporters.py`.
- **Framework:** `pytest` with `pytest-asyncio`.
- **Coverage Highlights:**
  1. `test_models.py`: Pydantic schema validation, invalid age rejection (`age > 120`), nested serialization.
  2. `test_engine.py`: Baseline tests for sync/async batching, operator prefixes, candidate URL resolution.
  3. `test_edge_cases.py` (Phase 5): Comprehensive edge-case suite covering all 11 forensic fixes:
     - `test_crit_01_bengali_script_email_fallback`: Validates fallback to ASCII username/email for non-Latin names.
     - `test_crit_03_inverted_and_boundary_age_ranges`: Validates `[0, 120]` clamping and inverted range auto-swapping.
     - `test_high_03_invalid_locale_fallback`: Validates fallback to `en_US` on nonexistent locale codes.
     - `test_med_01_deterministic_photo_seed_crc32`: Validates process-invariant `zlib.crc32` photo seed indexing.
     - `test_med_02_magic_byte_extension_detection`: Validates JPEG, PNG, WebP, GIF magic byte sniffing.
     - `test_med_03_gender_none_and_case_normalization`: Validates `gender=None`, uppercase, and padded whitespace.
     - `test_med_04_tilde_expansion_in_photo_fetcher`: Validates `~` user home path expansion.
     - `test_high_02_async_chunked_batch_generation`: Validates batch processing over chunk limits (105 items).
     - `test_phase_04_cli_boundary_checks`: Validates CLI rejection of negative counts and directory output targets.
     - `test_crit_02_gui_error_recovery_helper`: Validates GUI thread crash recovery and button restoration.

---

### J. Continuous Integration Pipeline: `.github/workflows/ci.yml`
- **Why this workflow exists:** Guarantees that every pull request or code change is automatically validated across multiple operating systems and Python versions before merging.
- **Matrix Strategy:**
  - Operating Systems: `ubuntu-latest`, `windows-latest`, `macos-latest`
  - Python Versions: `3.11`, `3.12` (3.10 retired; historical evidence preserved)
  - Total Matrix: 9 parallel execution lanes
- **Workflow Steps:**
  1. `actions/checkout@v4`: Clones repository.
  2. `actions/setup-python@v5`: Configures selected Python version with pip caching.
  3. `pip install -e ".[dev]"`: Builds package editable and installs test dependencies.
  4. `ruff check src/ tests/`: Performs automated linting and formatting analysis (strictly zero warnings permitted).
  5. `pytest tests/ -v`: Runs all 28 unit, edge-case, locale, photo, and exporter tests.
  6. CLI Smoke Tests: Verifies `fakex version` and `fakex generate -c 1 --no-preview`.
  7. Package Build Validation: Validates `python -m build` artifact generation.

---

### K. Automated Release & CD Pipeline: `.github/workflows/release.yml`
- **Why this workflow exists:** Enables fully automated, zero-touch compilation and publishing of Fakex packages directly to PyPI and GitHub Releases.
- **Triggers:**
  - **Tag Push:** Triggers automatically upon pushing a version tag matching `v*` (e.g. `v0.2.1`).
  - **Manual Dispatch (`workflow_dispatch`):** Allows maintainers to trigger a release with one click from the GitHub Actions web interface.
- **Security:** Reads `secrets.PYPI_API_TOKEN` stored securely in the GitHub organization settings (`vibtoolshq`).
- **Pipeline Stages:**
  1. Clones repository via `actions/checkout@v4`.
  2. Sets up Python 3.12 via `actions/setup-python@v5`.
  3. Installs `build` and `twine`.
  4. Generates source distribution (`.tar.gz`) and universal wheel (`.whl`) via `python -m build`.
  5. Validates package metadata and distribution bundles via `twine check dist/*`.
  6. Authenticates and uploads wheels directly to PyPI via `twine upload --non-interactive dist/*` using `TWINE_USERNAME: __token__` and `TWINE_PASSWORD: ${{ secrets.PYPI_API_TOKEN }}`.
  7. Creates official GitHub Release and attaches wheel and sdist files as release assets via `softprops/action-gh-release@v2`.

---

## CI-RECOVERY-01 candidate technical delta (2026-11-28)

- Package metadata: Pydantic email extra supplies EmailStr runtime validation; model schema unchanged. Python >=3.10 and public names remain. Ruff is fixed to the version observed in original CI, 0.17.6, targeting py310; no global rule suppression. Original source diagnostics are addressed by import order, equivalent built-in annotations, explicit ClassVar for intentionally shared datasets/registry, and equivalent simple condition cleanup. Exception fallbacks and Typer option defaults retain their runtime behavior through narrow, commented rule exceptions.
- GUI tests: test_edge_cases.py uses scoped messagebox monkeypatching and guaranteed cleanup in the error recovery test. Actual Tk instances remain; Linux CI uses Xvfb, Windows/macOS native Tk. Existing five GUI tests retained. test_models.py adds valid/invalid Contact email coverage.
- CI: three OS / three Python matrix; exact PR head checkout, clean venv, pip check and clean import, Ruff settings and lint, real Tk preflight, collection, full pytest/JUnit, original 48 function/assertion AST integrity and execution evidence, CLI checks. Single Ubuntu 3.12 original snapshot probe for lint/import/collection and controlled no-DISPLAY Tk reproduction. Acceptance pending; old test-count statements are historical, not current execution proof.

Typer-decorated Optional annotations retain their original typing form with narrowly justified UP045 exceptions to preserve compatibility with the declared Typer >=0.9 range; local annotations can use PEP 604. No dependency lower-bound increase.


---

## CI-RECOVERY-01-A01 CLI formatting delta (2026-11-28)

src/fakex/cli/app.py: the rich.progress import uses parenthesized multiline syntax as requested by Ruff I001. Imported names and order, CLI function signatures/defaults, runtime behavior and all other source remain unchanged. Previous CI #46097786256 verified clean import on all nine jobs but blocked remaining tests at lint. A01 runtime acceptance pending existing PR CI.


---

## CI-RECOVERY-01-A02 output boundary (2026-11-28)

In src/fakex/cli/display.py, _EncodingSafeConsole retains the inherited Console.file setter and uses the inherited getter to select the active Rich output stream. _EncodingSafeStream delegates attributes such as encoding, isatty, fileno and flush. write() preflights text with the declared stream encoding; only on UnicodeEncodeError does it encode with backslashreplace and decode back to safe text before actual write. This preserves existing valid Unicode on capable streams, preserves representable characters and avoids partial-write retries, global encoding changes or altered rendering styles. Original application command bodies, public options and all non-output behavior unchanged. Real subprocess regression uses strict cp1252 and UTF-8 child output pipes to exercise version/generation. Local Rich 15.0.0 compatibility probe passed; actual matrix acceptance pending.


---

## CI-RECOVERY-01-A02-A01 formatting delta (2026-11-28)

src/fakex/cli/display.py: exactly one blank line added between the import block and _EncodingSafeStream declaration. No executable statement, stream compatibility logic, public contract, test, dependency or workflow changed. Actual encoding and regression acceptance pending the single existing PR CI run.


---

## DEP-01 dependency boundary (no application code change)

DEP-01 (2026-11-28): BL-04 only; candidate acceptance PENDING. requirements.txt delegates to editable .[dev]; public pyproject.toml unchanged. constraints-ci.txt captures the accepted CI #46099618052 pip freeze inventory, excluding editable Fakex (checked separately at 0.2.1) and default pip-freeze bootstrap exclusions. Pip 26.3 explicitly pinned as observed; build isolation/backend artifacts are not locked. Four version splits (annotated-doc, dnspython, Pillow, Typer), three Python 3.10-only packages (backports-asyncio-runner, exceptiongroup, tomli), and two Windows-only packages (colorama, tzdata). Exact expected inventory per clean environment: Linux/macOS 31 on 3.10, 28 on 3.11/3.12; Windows 33 on 3.10, 30 on 3.11/3.12. All nine source inventories independently compared to generated markers before CI; no speculative dependency upgrade. Two independent venv installs with -c constraints-ci.txt, canonical -e .[dev] and -r requirements.txt; both pip check, editable import, pip version and exact full pip-freeze package set/version validation. Preserve existing matrix, lint, Tk, tests and CLI gates; old CI-RECOVERY-01 branch-specific evidence conditions unchanged. One PR CI only, 50 test definitions / 51 collected cases, exact source/test/metadata identity. No hash lock, wheel/sdist acceptance, security certification or production release authority.


---

## DEP-01-MERGE-01-A02 — additive native Tk diagnostic qualification

DEP-01-MERGE-01-A02 — native Tk qualification candidate. Main 61879c2ee8fc327c2994857a685a6c6504949474 / a4d36c4d3a0ef1dec1ff9fb35dd3ac18745f734d, previous main CI #46104263896 FAILURE (Windows 3.11 job 140853370190: native Tk constructor could not read ttk/scrollbar.tcl; 458/459 tests, 18/18 dependency inventories). Prior successful PR #46103727141 and failure report https://github.com/vibtoolshq/Fakex/pull/2#issuecomment-7233377565 preserved. Read-only RCA identified same recorded Python/runner and dependency versions, GUI passes before/after, real external file opener and uncancelled startup timer as isolation concerns, not established causes. Underlying cause UNKNOWN. Additive Windows/Python 3.11 diagnostics generate an untracked temporary observer in RUNNER_TEMP, snapshot seven known Tcl/Tk scripts/binaries (readability, size, SHA-256, mtime, stable read), capture executable/base prefix/allowlisted environment and actual Tcl/Tk versions/library paths, execute five bare roots and five Fakex roots in separate bounded subprocesses (one process per type, no retry). Observe original five GUI tests before/after and at report failure via pytest hookwrapper without creating roots in pytest, changing assertions, order, command or outcome. Final always-run qualification checks complete observations, stable native file hashes, probe results and original JUnit 51 cases; always-run artifact upload retains JUnit for all jobs and target native diagnostic JSONL/script for 30 days. Original matrix, dependency checks, source/tests, manifests and release workflow unchanged. Timing can be perturbed by observation; a passing instrumented run is NOT REPRODUCED, not proof of repair. If any gate fails STOP; only one PR CI. Candidate acceptance pending. Main integration remains BLOCKED until separately authorized closure; production NO-GO.


## FINAL-FIX-01 — consolidated remediation candidate (acceptance pending)

Diagnostic #46108586090 passed 3/3 Windows jobs, 153/153 original cases and 30/30 native probes; historical native script-load failure NOT REPRODUCED, cause UNKNOWN. Separate proven lifecycle issue: worker threads called Tk after() and startup timer was not cancelled on destroy. Owner-thread queue and callback cancellation address that defect, not a proven historical native repair. Age endpoints saturate in sync/async/GUI; SQLite quotes identifiers and wraps DDL/DML in an explicit transaction with rollback and collision-resistant sanitized indexes; photo streaming is bounded to 10 MiB and decoded dimensions to 16 million pixels with validation and atomic save; locale uses region mapping rather than false US fallback. Seeded offline fields reproducible within same date and dependency versions; UUID remains unique, external photos not deterministic. Added boundary regressions and expanded canonical CI native observation across all Windows versions; original tests and dependencies unchanged. Candidate acceptance PENDING, no production GO.


## FINAL-HARDEN-01 candidate — implementation, acceptance pending

FINAL-FIX-01 main closure d9f00dcce8f726cd7522ec9e6eb898e66877fdfb / ab2f49cf0756c5158eb18c403c2e6f8860c9b381, #46110630454 9/9 PASS, #46110375464 independent 3/3 PASS and A/B causality verified for new environment workflow failure; historical native root cause UNKNOWN accepted as documented residual risk. BL-04–08 closed. BL-09–10 candidate: fixed seven missing docs manifest entries; bounded image pipeline now rejects non-identity HTTP content encoding before decoded buffer (resource boundary; preserve image formats/fallback); explicit build-tool constraints and original 62 regression cases retained with four additive security/manifest/release-contract checks; release workflow tag push auto-publication replaced by explicit dispatch, final successful main qualification, exact provenance/tag/sha and verified artifacts; non-publishing qualification verifies wheel/sdist source identity, Twine, installed SDK/CLI/GUI, bounded stability, actual dependency security and external provider behavior. Current main unprotected; connector has no branch-protection mutation action and PC is read-only, governance gate remains OPEN until authorized admin action/evidence. No blind runtime dependency changes, release, tag, deployment or GitLab mutation. Candidate CI pending. Build constraints are version pins, not full hash lock. No production-ready claim.


## FINAL-HARDEN-01 corrective candidate — Python 3.10 EOL security closure (2026-11-28)

Canonical main d9f00dcce8f726cd7522ec9e6eb898e66877fdfb / ab2f49cf0756c5158eb18c403c2e6f8860c9b381 remains accepted FINAL-FIX-01 baseline (main CI #46110630454); BL-04–08 closed with documented historical native residual risk. Candidate predecessor ae656d1d3c97b54717e6022faa1846681855d8e9 / 0ba7a09b7ff2823dce78205e0c0afc9bbe998a33: #46111114215 594/594 regressions, #46111114315 9/12 qualification jobs. On all three Python 3.10 platforms, installed audit reports identify Pillow 12.3.0 (42 advisory records) and dnspython 2.8.0 (2 records); compatible official patched releases require >=3.11. Historical failure artifacts and source evidence preserved at PR #5 comment 7234574887. Explicit user-authorized support contract retirement (Python 3.10 upstream EOL 2026-10-01), minimum >=3.11, tested matrix 3.11/3.12 on three OSes; require Pillow>=13.0.0 and dnspython>=2.9.2 in distribution metadata, retain known 3.11/3.12 pins, update CI and documentation. No application source changes; all 66 test cases/assertions retained, additional metadata assertions in existing distribution test and build/installed qualification. Historical Windows diagnostics workflow remains unchanged and branch-specific, not a current support declaration. Source findings: S311 x3 mock RNG noncryptographic; S608 x1 SQLite escaped identifiers and bound parameters, tested; S606/S603/S607 x5 local OS file-open and trusted PATH boundary, no confirmed application injection, no blanket suppression. Prior scanner output preserved and new audit required. Build constraints are version pins not a complete artifact hash lock. Governance blocker: available authenticated CLI accounts all return admin=false/push=false; main unprotected, no release environment, no rulesets. GitHub connector lacks required admin/dispatch actions. No permission bypass; merge blocked until owner configures protection and final dispatch is authorized/possible. Corrective CI acceptance PENDING. Version 0.2.1 unchanged, no tag/release/deployment/GitLab mutation.
