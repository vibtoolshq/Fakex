# Architecture Overview & Design Patterns

> **Scope:** High-level architectural design, subsystem interaction, data flow, and dependency choices for **Fakex**.

---

## 🏛️ 1. High-Level Architecture Diagram

```mermaid
flowchart TD
    User([User / Developer / QA]) --> Entry{Entry Point}
    
    Entry -->|Python Script| API[Python API: Fakex / AsyncFakex]
    Entry -->|Terminal Command| CLI[Typer CLI: fakex generate]
    Entry -->|Desktop App| GUI[Tkinter GUI: Fakex Studio]
    
    subgraph CoreEngine [Core Persona Engine]
        API --> Engine[Engine Controller]
        CLI --> Engine
        GUI --> Engine
        
        Engine --> Registry[LocaleRegistry]
        Registry -->|bn_BD| BDProvider[BangladeshLocaleProvider]
        Registry -->|hi_IN| INProvider[IndiaLocaleProvider]
        Registry -->|en_GB| GBProvider[UKLocaleProvider]
        Registry -->|Other Locales| GenericProvider[GenericFakerLocaleProvider]
        
        BDProvider --> Generator[Persona Assembler]
        INProvider --> Generator
        GBProvider --> Generator
        GenericProvider --> Generator
    end
    
    subgraph PhotoSubsystem [Async Photo & Avatar Pipeline]
        Generator --> PhotoFetcher[PhotoFetcher Engine]
        PhotoFetcher --> ProviderSelect[PhotoProvider Catalog]
        
        ProviderSelect -->|real| Unsplash[Unsplash HD 800x800]
        ProviderSelect -->|ai| GANFace[ThisPersonDoesNotExist 1024x1024]
        ProviderSelect -->|pravatar| Pravatar[Pravatar HD 800x800]
        ProviderSelect -->|dice| DiceBear[DiceBear Avatar 512x512]
        
        Unsplash --> MagicByte[Magic-Byte Validator]
        GANFace --> MagicByte
        Pravatar --> MagicByte
        DiceBear --> MagicByte
        
        MagicByte --> DiskSave[(Local Filesystem: Absolute Path)]
        DiskSave --> Cropper[Pillow Circular Cropper: crop_to_circle]
    end
    
    DiskSave --> ModelValidation[Pydantic v2 Persona Validation]
    Generator --> ModelValidation
    
    subgraph OutputPipelines [Outputs & Exporters]
        ModelValidation --> PythonObj[Validated Persona Object]
        ModelValidation --> SQLiteOut[Direct SQLite Database Exporter]
        ModelValidation --> JSONOut[JSON Serializer]
        ModelValidation --> CSVOut[Flattened CSV Exporter]
        ModelValidation --> GUICard[Live Tkinter Card & Photo Preview]
        ModelValidation --> RichTable[Rich Terminal Table]
    end
```

---

## ⚙️ 2. Subsystem Breakdown

| Subsystem | Responsibilities | Key Files |
| :--- | :--- | :--- |
| **Data Contracts** | Strict typing, RFC email validation, date parsing, model serialization | `src/fakex/models.py` |
| **Generation Engine** | Coordinate providers, birthdate/age offset calculation, sync/async execution | `src/fakex/engine.py`, `src/fakex/async_engine.py` |
| **Localization** | Regional names, authentic phone prefix mapping, division datasets (`bn_BD`, `hi_IN`, `en_GB`) | `src/fakex/locales/*` |
| **Photo Pipeline** | Multi-source HD CDN catalog, non-blocking HTTPX downloads, magic-byte checking, circular alpha-masking | `src/fakex/photos/*` |
| **CLI & Terminal** | Argument parsing, flags, interactive console progress bars, color output | `src/fakex/cli/*` |
| **Desktop Studio** | Threaded graphical interface, compact 920x640 grid layout, live thumbnail rendering, one-click clipboard | `src/fakex/gui.py` |
| **Serialization** | Conversion to direct SQLite `.db`, clean UTF-8 JSON, and spreadsheet-ready flat CSV | `src/fakex/exporters/*` |

---

## 💡 3. Dependency Technical Justifications

| Package | Selected Alternative | Why Selected? | Why Others Were Rejected? |
| :--- | :--- | :--- | :--- |
| **Pydantic v2** | `dataclasses`, `attrs`, `marshmallow` | Rust-based `pydantic-core` is up to 20x faster; built-in `EmailStr` and automated JSON schema serialization. | Standard `dataclasses` lack runtime coercion and validation; `marshmallow` is significantly slower. |
| **HTTPX** | `requests`, `aiohttp`, `urllib` | Supports both synchronous (`httpx.Client`) and modern async (`httpx.AsyncClient`) with HTTP/2 and connection pooling. | `requests` lacks native `async/await` support; `aiohttp` has complex boilerplate for simple sync scripts. |
| **Faker** | `mimesis`, custom regex | Massive worldwide locale dictionary and battle-tested address/name generation. | Building 40+ country dictionaries from scratch would cause maintenance bloat. |
| **Typer** | `argparse`, `click` | Built on top of Click, uses Python 3.10+ type hints for automatic help generation and autocompletion. | `argparse` requires verbose boilerplate; pure `click` lacks automatic type hint inference. |
| **Rich** | `colorama`, `curses` | Industry standard for beautiful terminal styling, live progress bars, spinners, and Unicode tables. | `colorama` only handles basic ANSI colors without tables or progress animations. |
| **Tkinter + ttk** | `PyQt6`, `PySide6`, `wxPython` | Standard library inclusion (0 MB extra download, zero C++ binary compilation issues on clean machines). | `PyQt6`/`PySide6` add 80+ MB of dependencies, complicating lightweight open-source distribution. |
| **Pillow (PIL)** | `opencv-python`, `scikit-image` | Lightweight image decoding, antialiased Lanczos thumbnail resizing, and circular alpha-mask PNG clipping. | `opencv` is an overkill 100MB+ dependency for basic image processing. |
