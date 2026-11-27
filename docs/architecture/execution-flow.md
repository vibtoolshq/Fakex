# Execution Flow & Lifecycle

This document traces the exact execution lifecycles and runtime sequence flows inside Fakex.

---

## ⚡ 1. Synchronous Generation Sequence

The following sequence diagram illustrates how a synchronous persona is constructed, validated, and returned:

```mermaid
sequenceDiagram
    autonumber
    actor Caller as Developer / Script
    participant Engine as fakex.engine.Fakex
    participant Registry as fakex.locales.LocaleRegistry
    participant Provider as BaseLocaleProvider
    participant Fetcher as PhotoFetcher (Optional)
    participant Model as pydantic.Persona

    Caller->>Engine: generate_persona(gender, age_range, photo_source)
    Engine->>Engine: _calculate_birthdate(min_age, max_age)
    Note over Engine: Swaps inverted bounds; clamps to [0, 120]
    Engine->>Registry: get_provider(locale, faker_instance)
    Registry-->>Engine: Resolved Locale Provider Instance
    Engine->>Provider: generate_name(resolved_gender)
    Provider-->>Engine: (first_name, last_name, full_name)
    Engine->>Provider: generate_address()
    Provider-->>Engine: Address model
    Engine->>Provider: generate_contact(first, last)
    Provider-->>Engine: Contact model (Latin email guaranteed)
    Engine->>Provider: generate_bio()
    Provider-->>Engine: ProfessionalBio model

    alt photo_source != "none"
        Engine->>Fetcher: fetch_photo_sync(provider, gender, id)
        Fetcher->>Fetcher: Query prioritized candidates
        Fetcher->>Fetcher: Validate magic bytes & true extension
        Fetcher-->>Engine: PhotoDetails model
    else photo_source == "none"
        Note over Engine: Skip network; photo = None
    end

    Engine->>Model: Persona(id, names, age, address, contact, bio, photo)
    Model->>Model: Pydantic v2 Rust validation
    Model-->>Engine: Validated Persona instance
    Engine-->>Caller: Return Persona
```

---

## 🌐 2. Asynchronous Batch Generation Sequence

When handling concurrent photo downloads with `AsyncFakex`:

```mermaid
sequenceDiagram
    autonumber
    actor Caller as Developer / Script
    participant AsyncEngine as AsyncFakex
    participant Worker as Download Worker
    participant HTTPClient as httpx.AsyncClient
    participant Semaphore as asyncio.Semaphore(20)

    Caller->>AsyncEngine: generate_batch(count=100, photo_source="real")
    AsyncEngine->>AsyncEngine: Generate 100 unhydrated Personas in memory (Instant)
    
    loop Chunks of 50 personas
        AsyncEngine->>Worker: Dispatch chunk coroutines
        Worker->>Semaphore: Acquire slot (max 20 concurrent)
        Semaphore-->>Worker: Granted
        Worker->>HTTPClient: GET candidate photo URL
        HTTPClient-->>Worker: 200 OK (image bytes)
        Worker->>Worker: is_valid_image() & write to disk
        Worker->>Semaphore: Release slot
        Worker-->>AsyncEngine: PhotoDetails results
    end

    AsyncEngine->>AsyncEngine: Hydrate personas with PhotoDetails
    AsyncEngine-->>Caller: Return List[Persona]
```

---

## 🗄️ 3. Direct SQLite Exporter Sequence

When persisting persona batches to SQLite with `export_sqlite`:

1. **Path Normalization:** Resolves target path and automatically creates parent directories (`mkdir(parents=True, exist_ok=True)`).
2. **Connection Context:** Opens a connection via Python's standard `sqlite3.connect()`.
3. **Table & Schema Strategy:**
   - If `if_exists="replace"`, executes `DROP TABLE IF EXISTS <table_name>`.
   - Executes `CREATE TABLE IF NOT EXISTS` with 23 typed columns (`id` as PRIMARY KEY).
   - Creates composite B-Tree indexes: `idx_<table_name>_email` and `idx_<table_name>_country`.
4. **Batch Insertion:** Prepares a flattened 23-tuple record for every persona and executes `cursor.executemany(insert_sql, records)`.
5. **Atomic Commit:** Commits transaction and returns the resolved database `Path`.
