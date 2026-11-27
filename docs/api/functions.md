# Functions Reference

This reference documents all standalone public functions and helper utilities available in `fakex`.

---

## 💾 Exporter Functions

### `fakex.exporters.export_json`

Exports a single `Persona` or a sequence of `Persona` instances to a formatted JSON file on disk.

```python
def export_json(
    personas: Union[Persona, Sequence[Persona]],
    file_path: Union[str, Path],
    indent: int = 2
) -> Path
```

* **Parameters:**
  * **`personas`** (`Union[Persona, Sequence[Persona]]`): A single persona or sequence of personas to serialize.
  * **`file_path`** (`Union[str, Path]`): Target output file path (e.g. `"users.json"`). Parent directories are created automatically if missing.
  * **`indent`** (`int`, default: `2`): Indentation spaces for formatted JSON. Set to `None` for compact minified JSON.
* **Returns:** `Path` — Absolute resolved path to the written JSON file.
* **Raises:** `OSError` if the file cannot be written.

#### Example
```python
from fakex import Fakex, export_json

personas = Fakex().generate_batch(5)
output = export_json(personas, "build/personas.json")

# Or export a single persona directly
single_persona = Fakex().generate_persona()
export_json(single_persona, "build/single_persona.json")
```

---

### `fakex.exporters.export_csv`

Exports a single `Persona` or a sequence of personas to a flat, comma-separated tabular CSV file.

```python
def export_csv(
    personas: Union[Persona, Sequence[Persona]],
    file_path: Union[str, Path]
) -> Path
```

* **Parameters:**
  * **`personas`** (`Union[Persona, Sequence[Persona]]`): A single persona or sequence of personas to serialize.
  * **`file_path`** (`Union[str, Path]`): Target output file path (e.g. `"users.csv"`).
* **Returns:** `Path` — Absolute resolved path to the written CSV file.
* **Header Columns:**
  `id`, `full_name`, `first_name`, `last_name`, `gender`, `birthdate`, `age`, `email`, `phone`, `username`, `street`, `city`, `state_or_division`, `postal_code`, `country`, `full_address`, `job_title`, `company`, `industry`, `skills`, `summary`, `photo_provider`, `photo_url`, `photo_local_path`.

---

### `fakex.exporters.export_sqlite`

Directly exports a single `Persona` or a sequence of personas into a SQLite database file, creating tables and indexes automatically.

```python
def export_sqlite(
    personas: Union[Persona, Sequence[Persona]],
    file_path: Union[str, Path],
    table_name: str = "personas",
    if_exists: str = "replace"
) -> Path
```

* **Parameters:**
  * **`personas`** (`Union[Persona, Sequence[Persona]]`): A single persona or sequence of personas to seed.
  * **`file_path`** (`Union[str, Path]`): Path to the target `.db` or `.sqlite` file.
  * **`table_name`** (`str`, default: `"personas"`): SQLite table name.
  * **`if_exists`** (`str`, default: `"replace"`): Table collision strategy:
    * `"replace"`: Drops existing table if present and creates fresh table and indexes.
    * `"append"`: Creates table if not exists and inserts new records without dropping existing rows.
* **Returns:** `Path` — Absolute resolved path to the seeded SQLite database.
* **Indexes Created:**
  * `CREATE INDEX IF NOT EXISTS idx_{table_name}_email ON {table_name}(email)`
  * `CREATE INDEX IF NOT EXISTS idx_{table_name}_country ON {table_name}(country)`

---

## 🖼️ Image Processing Functions

### `fakex.photos.cropper.crop_to_circle`

Crops a rectangular image file into an alpha-masked circular PNG avatar with antialiased edges.

```python
def crop_to_circle(
    image_path: Path | str,
    output_path: Optional[Path | str] = None
) -> Path
```

* **Parameters:**
  * **`image_path`** (`Path | str`): Source image file path.
  * **`output_path`** (`Optional[Path | str]`, default: `None`): Output destination. If omitted, saves adjacent to source as `<stem>_circle.png`.
* **Returns:** `Path` — Absolute path to the generated circular PNG.
* **Raises:**
  * `RuntimeError`: If Pillow is not installed.
  * `FileNotFoundError`: If `image_path` does not exist on disk.

#### Example
```python
from fakex.photos.cropper import crop_to_circle

circle_avatar = crop_to_circle("downloads/photos/user.jpg")
print(f"Created: {circle_avatar}")
```

---

## 🔍 Validation & Inspection Functions

### `fakex.photos.fetcher.is_valid_image`

Inspects raw byte buffer magic bytes to ensure payload is a valid binary image and not an HTML error screen.

```python
def is_valid_image(content: bytes) -> bool
```

* **Parameters:** `content` (`bytes`): Raw HTTP response content.
* **Returns:** `bool` — `True` if bytes match JPEG, PNG, WebP, or GIF magic bytes and length >= 200 bytes; otherwise `False`.

---

### `fakex.photos.fetcher.detect_image_extension`

Infers true file extension from image binary header.

```python
def detect_image_extension(content: bytes) -> str
```

* **Parameters:** `content` (`bytes`): Raw image bytes.
* **Returns:** `str` — `"jpg"`, `"png"`, `"webp"`, or `"gif"`.
