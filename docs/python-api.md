# Python API Reference

Fakex provides both synchronous (`Fakex`) and asynchronous (`AsyncFakex`) entry points, along with top-level shortcut functions (`fakex.generate`, `fakex.generate_batch`). Every generated persona is strictly validated by Pydantic v2 schemas.

---

## 🏛️ Schemas & Data Models

All generated personas conform to strict Pydantic v2 models:

```python
from datetime import date
from pathlib import Path
from typing import List, Optional
from pydantic import BaseModel, EmailStr

class Address(BaseModel):
    street: str
    city: str
    state_or_division: str
    postal_code: str
    country: str
    full_address: str

class Contact(BaseModel):
    email: EmailStr
    phone: str
    username: str

class ProfessionalBio(BaseModel):
    job_title: str
    company: str
    industry: str
    skills: List[str]
    summary: str

class PhotoDetails(BaseModel):
    provider: str                      # "real", "ai", "pravatar", "dice", "none"
    url: Optional[str] = None          # Remote CDN source
    local_path: Optional[Path] = None  # Verified absolute path on local disk

class Persona(BaseModel):
    id: str                            # UUID v4
    first_name: str
    last_name: str
    full_name: str
    gender: str                        # "male", "female"
    birthdate: date
    age: int                           # Auto-calculated from birthdate
    address: Address
    contact: Contact
    bio: ProfessionalBio
    photo: Optional[PhotoDetails] = None
```

---

## 🚀 Quick Shortcut Functions

```python
import fakex

# Generate single persona
user = fakex.generate(locale="bn_BD", gender="male", photo_source="none")

# Generate batch list
users = fakex.generate_batch(count=50, locale="hi_IN", photo_source="none")
```

---

## ⚙️ `Fakex` (Synchronous Client)

Best suited for unit tests, local test fixtures, and synchronous database seeders.

```python
from fakex import Fakex

fx = Fakex(locale="en_US", seed=42)
```

### Parameters:
- `locale` (*str*, default `"en_US"`): Country/region locale code (e.g., `"bn_BD"`, `"en_US"`, `"hi_IN"`, `"en_GB"`).
- `seed` (*Optional[int]*, default `None`): Seed integer for reproducible test outputs.

### Methods:

#### `generate_persona(...) -> Persona`
```python
persona = fx.generate_persona(
    gender="female",                   # "male", "female", or "random"
    age_range=(22, 38),                # Tuple[int, int] - auto-swapped and clamped [0, 120]
    photo_source="real",               # "real" (800x800), "ai" (1024x1024), "pravatar", "dice", "none"
    download_dir="./downloads/photos"  # Target directory on disk
)
```

#### `generate_batch(...) -> List[Persona]`
```python
personas = fx.generate_batch(
    count=100,
    gender="random",
    age_range=(18, 65),
    photo_source="none"
)
```

#### `stream_personas(...) -> Generator[Persona, None, None]`
High-efficiency generator for massive datasets (100,000+ items) with zero RAM bloat:

```python
for persona in fx.stream_personas(count=50000, photo_source="none"):
    db_insert(persona)
```

---

## ⚡ `AsyncFakex` (Asynchronous Client)

Engineered for concurrent I/O, asynchronous test suites, and high-speed photo downloads.

```python
import asyncio
from fakex import AsyncFakex

async def run():
    afx = AsyncFakex(locale="en_GB", max_connections=25, timeout=12.0)
    
    # Concurrently downloads 50 personas and their photos in parallel chunks
    personas = await afx.generate_batch(
        count=50,
        age_range=(21, 40),
        photo_source="real",
        download_dir="./profiles"
    )
    return personas

personas = asyncio.run(run())
```

---

## ✂️ Circular Avatar Cropping (`crop_to_circle`)

Generate transparent circular PNG avatars with 2x supersampled Lanczos anti-aliasing:

```python
from fakex.photos import crop_to_circle

# Converts rectangular image to transparent circular PNG (<name>_circle.png)
circle_path = crop_to_circle(user.photo.local_path)
print(f"Circular avatar: {circle_path}")
```

---

## 📤 Exporters

### 1. Direct SQLite Exporter (`export_sqlite`)

Provisions a normalized SQLite database with primary keys and index creation:

```python
from fakex import export_sqlite

# Writes to SQLite database file
db_path = export_sqlite(personas, file_path="users.db", table_name="personas", if_exists="replace")
```

### 2. JSON & CSV Exporters

```python
from fakex.exporters import export_json, export_csv

# Formatted UTF-8 JSON
export_json(personas, file_path="users.json", indent=2)

# Tabular flattened CSV
export_csv(personas, file_path="users.csv")
```


### Runtime boundaries (FINAL-FIX-01 candidate)

Age endpoints saturate to 0–120. Offline seed reproducibility applies to generated fields with the same locale, dependency versions and date, not UUIDs or external photos. Locale region determines country; unrecognized regions are labelled Unknown. SQLite exports quote identifiers and roll back failed writes. Photo downloads reject invalid images, responses above 10 MiB and images above 16 million pixels. Cross-platform acceptance pending.
