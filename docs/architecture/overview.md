# Architecture Overview

This document provides a high-level architectural blueprint of the `fakex` synthetic persona engine (`v0.2.1`), detailing its design principles, module decoupling, and data flow.

---

## 🏛️ Architectural Principles

Fakex is architected around five core software engineering principles:

1. **Strict Type-Safety:** All entities are backed by compiled Pydantic v2 schemas (`BaseModel`), preventing invalid data from ever reaching downstream consumers.
2. **Dual-Execution Engine:** 
   - Synchronous generator (`Fakex`) optimized for instant, zero-allocation streaming.
   - Asynchronous batch engine (`AsyncFakex`) utilizing non-blocking coroutines and HTTP connection pooling.
3. **Pluggable Localization:** Clear abstraction layer (`BaseLocaleProvider`) decoupling cultural heuristics (naming conventions, postal formats, carrier prefixes) from the core generation pipeline.
4. **Offline-First Resilience:** Zero external network calls when `photo_source="none"`. When photo downloading is enabled, graceful waterfall fallbacks prevent network stalls from failing the generation batch.
5. **Direct Persistence:** Native zero-dependency export pathways into JSON, CSV, and indexed SQLite databases.

---

## 🗺️ High-Level System Architecture Diagram

```mermaid
graph TD
    Client[Developer / CLI / GUI / Script] --> API_Gateway{Fakex Entry Points}

    subgraph "Core Generation Engines"
        API_Gateway -->|Sync Calls| SyncEngine[Fakex Synchronous Engine]
        API_Gateway -->|Async Calls| AsyncEngine[AsyncFakex Engine]
        SyncEngine --> Generator[stream_personas / generate_batch]
        AsyncEngine --> AsyncWorker[Chunked Batching & Semaphore Pool]
    end

    subgraph "Localization System"
        SyncEngine & AsyncEngine --> LocaleReg[LocaleRegistry]
        LocaleReg -->|bn_BD| BDProvider[BangladeshLocaleProvider]
        LocaleReg -->|hi_IN| INProvider[IndiaLocaleProvider]
        LocaleReg -->|en_GB| GBProvider[UKLocaleProvider]
        LocaleReg -->|Other| FakerProvider[GenericFakerLocaleProvider]
    end

    subgraph "Photo Pipeline"
        SyncEngine & AsyncWorker --> Fetcher[PhotoFetcher]
        Fetcher --> Candidates[PhotoProvider Candidate URLs]
        Candidates --> Unsplash[Unsplash Studio CDN]
        Candidates --> Pravatar[Pravatar CDN]
        Candidates --> AI[ThisPersonDoesNotExist]
        Candidates --> Dice[DiceBear Avatars]
        Fetcher --> Validator[Magic-Byte Validator & Extension Inferer]
        Validator --> Cropper[Pillow Circular Cropper]
    end

    subgraph "Type Validation & Models"
        BDProvider & INProvider & GBProvider & FakerProvider --> Pydantic[Pydantic v2 Models]
        Fetcher --> Pydantic
        Pydantic --> PersonaModel[Persona Entity]
    end

    subgraph "Exporters & Storage"
        PersonaModel --> JSONOut[export_json]
        PersonaModel --> CSVOut[export_csv]
        PersonaModel --> SQLiteOut[export_sqlite - Direct DB]
    end
```

---

## 🔄 Component Responsibilities

| Subsystem | Package Path | Primary Responsibility |
| :--- | :--- | :--- |
| **Sync Engine** | `fakex.engine` | Synchronous persona creation, date calculation, generator streaming. |
| **Async Engine** | `fakex.async_engine` | Asynchronous batch execution with chunked concurrency (`chunk_size=50`). |
| **Models** | `fakex.models` | Immutable Pydantic v2 schemas (`Persona`, `Address`, `Contact`, `Bio`). |
| **Locales** | `fakex.locales` | Cultural data providers, mobile phone prefix rules, administrative regions. |
| **Photos** | `fakex.photos` | Portrait download management, HTTP timeout handling, circular alpha cropping. |
| **Exporters** | `fakex.exporters` | Formatted output generation into JSON, CSV, and SQLite tables. |
| **CLI** | `fakex.cli` | Command-line interface with Rich terminal progress and formatting. |
| **GUI** | `fakex.gui` | Desktop interactive studio running on Tkinter with non-blocking worker threads. |
