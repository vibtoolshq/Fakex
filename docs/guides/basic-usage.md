# Basic Usage Guide

This guide covers the core synchronous generation lifecycle of Fakex, explaining how personas are constructed, validated, filtered, and serialized.

---

## 🏗️ The `Fakex` Generator Class

The primary entry point for synchronous persona generation is `fakex.Fakex`.

```python
from fakex import Fakex

# Initialize engine with a specific locale and optional seed
engine = Fakex(locale="en_US", seed=12345)
```

### Constructor Parameters

* `locale: str` (default: `"en_US"`): Specifies the geographical and cultural profile. If an invalid or uninstalled locale is passed, Fakex safely catches the error (`HIGH-03`) and falls back to `"en_US"` with a diagnostic warning.
* `seed: Optional[int]` (default: `None`): Sets deterministic pseudo-random seeds for both Python's built-in `random` module and the underlying Faker instance.

---

## 👤 Generating a Single Persona

Use `generate_persona()` to create an individual, fully validated `Persona` model:

```python
from fakex import Fakex

engine = Fakex(locale="en_US")

persona = engine.generate_persona(
    gender="female",
    age_range=(25, 40),
    photo_source="none"
)
```

### Parameter Behavior & Edge-Case Protection

1. **Gender Filtering (`gender: str`):**
   - Accepted values: `"male"`, `"female"`, `"random"`.
   - Case-insensitive (`"MALE"`, `"Female"` are normalized).
   - If `None` or an empty string is provided, Fakex automatically defaults to `"random"` without raising an exception (`MED-03`).

2. **Age Range Clamping (`age_range: Tuple[int, int]`):**
   - If an inverted range is passed (e.g. `(50, 20)`), Fakex automatically swaps lower and upper bounds (`CRIT-03`).
   - All ages are strictly clamped between `[0, 120]`.
   - The engine derives both an exact integer `age` and a calendar-consistent `birthdate` based on the current date:
     ```python
     print(persona.age)        # e.g. 32
     print(persona.birthdate)  # e.g. datetime.date(1994, 7, 19)
     ```

---

## 🌊 Memory-Efficient Streaming (`stream_personas`)

When generating massive datasets (e.g. 100,000+ records for database stress testing), storing all `Persona` objects in memory simultaneously can cause high RAM utilization. 

Use `stream_personas()` to yield personas one by one as a Python generator:

```python
from fakex import Fakex

engine = Fakex(locale="en_US")

# Stream 50,000 personas without memory spikes
total_processed = 0
for persona in engine.stream_personas(count=50000, age_range=(21, 65)):
    # Process or pipe to database in small chunks
    total_processed += 1
    if total_processed % 10000 == 0:
        print(f"Processed {total_processed} personas...")
```

---

## 📦 Batch Generation (`generate_batch`)

When working with manageable dataset sizes (< 10,000 records) where having an in-memory `List[Persona]` is desired:

```python
from fakex import Fakex

engine = Fakex(locale="en_GB")

# Generates and returns a Python list of Persona instances
users = engine.generate_batch(
    count=25,
    gender="male",
    age_range=(18, 30)
)

print(f"Generated {len(users)} users.")
```

---

## 🔄 Pydantic v2 Serialization

Because `Persona` is a native Pydantic v2 model, you have full access to high-performance serialization methods:

### 1. Convert to Python Dictionary
```python
# Convert to standard dictionary (dates remain datetime.date objects)
raw_dict = persona.model_dump()

# Convert to JSON-compatible dictionary (dates converted to ISO strings)
json_dict = persona.model_dump(mode="json")
```

### 2. Convert to JSON String
```python
# Raw JSON string
json_str = persona.model_dump_json()

# Formatted JSON string with indentation
pretty_json = persona.model_dump_json(indent=2)
```

---

## 💾 File Exporters

Fakex includes high-speed file exporters for saving collections of personas:

### Exporting to JSON
```python
from fakex import export_json

file_path = export_json(users, "exports/users.json", indent=2)
print(f"Saved: {file_path}")
```

### Exporting to Flat CSV
```python
from fakex import export_csv

# Flattens nested models (address, contact, bio, summary) into a clean tabular structure
file_path = export_csv(users, "exports/users.csv")
print(f"Saved: {file_path}")
```

### Exporting to SQLite Database
```python
from fakex import export_sqlite

# Creates or appends to a SQLite database table with indexed email & country
db_path = export_sqlite(users, "exports/users.db", table_name="test_users", if_exists="replace")
print(f"Database saved: {db_path}")
```
