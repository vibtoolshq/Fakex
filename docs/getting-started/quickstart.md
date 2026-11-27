# Developer Quickstart Guide

This quickstart guide gets you productive with Fakex in under 5 minutes. It contains verified, copy-pasteable code examples using the official public API.

---

## ⚡ 1. Minimal Synchronous Generation (Instant Offline)

By default, generating personas with `photo_source="none"` runs 100% offline in under 3 milliseconds with zero network requests.

```python
from fakex import Fakex

# Initialize synchronous generator
engine = Fakex(locale="en_US", seed=42)

# Generate a single type-safe Persona instance
persona = engine.generate_persona(
    gender="female",
    age_range=(24, 35),
    photo_source="none"
)

# Access strictly-typed Pydantic model attributes
print(f"Name:    {persona.full_name} ({persona.gender})")
print(f"Age:     {persona.age} (DOB: {persona.birthdate})")
print(f"Email:   {persona.contact.email}")
print(f"Phone:   {persona.contact.phone}")
print(f"City:    {persona.address.city}, {persona.address.country}")
print(f"Career:  {persona.bio.job_title} at {persona.bio.company}")
print(f"Skills:  {', '.join(persona.bio.skills)}")
```

### Expected Output
```text
Name:    Sarah Jenkins (female)
Age:     28 (DOB: 1996-04-12)
Email:   sarah.jenkins84@gmail.com
Phone:   +1-555-019-2834
City:    Austin, United States
Career:  Senior Software Engineer at CloudScale Labs
Skills:  Python, TypeScript, Docker, SQL
```

---

## 🚀 2. High-Speed Batch Generation & JSON/CSV Export

Generate hundreds of personas in memory and export them to flat CSV or structured JSON:

```python
from fakex import Fakex, export_json, export_csv

engine = Fakex(locale="en_GB")

# Generate 50 UK personas
personas = engine.generate_batch(
    count=50,
    gender="random",
    age_range=(20, 60),
    photo_source="none"
)

# Export to JSON (supports a batch sequence or a single Persona instance)
json_path = export_json(personas, "build/uk_users.json", indent=2)
print(f"Exported JSON to: {json_path}")

# Direct single persona export
single_user = engine.generate_persona()
export_json(single_user, "build/single_user.json")

# Export to flat CSV
csv_path = export_csv(personas, "build/uk_users.csv")
print(f"Exported CSV to:  {csv_path}")
```

---

## 🗄️ 3. Direct SQLite Database Seeding (Zero-Dependency)

Seed personas directly into a SQLite database with indexed `email` and `country` columns:

```python
from fakex import Fakex, export_sqlite

engine = Fakex(locale="hi_IN", seed=101)

# Generate Indian personas
users = engine.generate_batch(count=100, gender="random")

# Export directly into test.db (replaces table if existing)
db_path = export_sqlite(
    personas=users,
    file_path="test_database.db",
    table_name="users",
    if_exists="replace"
)

print(f"Successfully seeded 100 Indian records into SQLite at {db_path}!")
```

You can immediately query it with Python's standard `sqlite3`:

```python
import sqlite3

with sqlite3.connect("test_database.db") as conn:
    cursor = conn.cursor()
    cursor.execute("SELECT full_name, email, city, job_title FROM users LIMIT 3")
    for row in cursor.fetchall():
        print(row)
```

---

## 🌐 4. High-Throughput Asynchronous Generation with Photos

When downloading real HD portraits, use `AsyncFakex` to download photos concurrently using an HTTP connection pool:

```python
import asyncio
from fakex import AsyncFakex

async def main():
    # Initialize async generator with max 15 concurrent connections
    async_engine = AsyncFakex(
        locale="bn_BD",
        seed=2026,
        max_connections=15,
        timeout=10.0
    )

    print("Fetching personas with HD profile photos concurrently...")
    personas = await async_engine.generate_batch(
        count=10,
        gender="female",
        photo_source="real",  # Options: 'real', 'ai', 'dice'
        download_dir="./downloads/avatars"
    )

    for p in personas:
        print(f"✔ {p.full_name} | Photo: {p.photo.local_path} ({p.photo.provider})")

if __name__ == "__main__":
    asyncio.run(main())
```

---

## ✂️ 5. Auto-Cropping Avatars into Circular PNGs

If your frontend or automation test expects circular avatars with a transparent alpha channel:

```python
from fakex import Fakex
from fakex.photos.cropper import crop_to_circle

engine = Fakex(locale="en_US")
persona = engine.generate_persona(photo_source="real", download_dir="./avatars")

if persona.photo and persona.photo.local_path:
    # Generates a transparent circular PNG via 2x antialiased Lanczos sampling
    circle_path = crop_to_circle(persona.photo.local_path)
    print(f"Circular avatar saved to: {circle_path}")
```

---

## 💻 6. Quick CLI Command Cheatsheet

Generate test fixtures directly from your terminal:

```bash
# 1. Generate 5 personas with Rich terminal preview
fakex generate -c 5 -l en_US

# 2. Seed a SQLite database with 100 Bangladesh personas
fakex generate -c 100 -l bn_BD -o db.sqlite

# 3. Generate 10 personas with downloaded HD portraits auto-cropped to circles
fakex generate -c 10 -p real --crop-circle -o users.json

# 4. List all supported custom locales
fakex locales
```
