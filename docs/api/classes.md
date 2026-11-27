# Classes Reference

This reference documents all public and core internal classes in the `fakex` library.

---

## 🏛️ `fakex.engine.Fakex`

Core synchronous persona and bio-data generator.

```python
class Fakex:
    def __init__(self, locale: str = "en_US", seed: Optional[int] = None)
```

### Constructor Parameters
* **`locale`** (`str`, default: `"en_US"`): Target locale code (e.g. `"bn_BD"`, `"hi_IN"`, `"en_GB"`, `"en_US"`). Falls back to `"en_US"` if invalid.
* **`seed`** (`Optional[int]`, default: `None`): Deterministic random seed.

### Methods

#### `generate_persona(...) -> Persona`
Generates a single validated `Persona` model.

```python
def generate_persona(
    self,
    gender: str = "random",
    age_range: Tuple[int, int] = (18, 65),
    photo_source: str = "none",
    download_dir: Path | str = "./downloads/photos"
) -> Persona
```
* **Parameters:**
  * `gender` (`str`): Target gender (`"male"`, `"female"`, `"random"`). Case-insensitive. Empty or `None` defaults to `"random"`.
  * `age_range` (`Tuple[int, int]`): Minimum and maximum age tuple. Inverted ranges are automatically swapped; clamped to `[0, 120]`.
  * `photo_source` (`str`): Photo provider (`"none"`, `"real"`, `"ai"`, `"dice"`, `"pravatar"`).
  * `download_dir` (`Path | str`): Destination path for downloaded profile photos. Supports tilde (`~`) expansion.
* **Returns:** `Persona` instance.

#### `stream_personas(...) -> Generator[Persona, None, None]`
Memory-efficient generator yielding personas one by one.

```python
def stream_personas(
    self,
    count: int,
    gender: str = "random",
    age_range: Tuple[int, int] = (18, 65),
    photo_source: str = "none",
    download_dir: Path | str = "./downloads/photos"
) -> Generator[Persona, None, None]
```
* **Parameters:** Same as `generate_persona`, plus `count` (`int`).
* **Yields:** `Persona` instances one by one.

#### `generate_batch(...) -> List[Persona]`
Generates an in-memory batch list of personas.

```python
def generate_batch(
    self,
    count: int,
    gender: str = "random",
    age_range: Tuple[int, int] = (18, 65),
    photo_source: str = "none",
    download_dir: Path | str = "./downloads/photos"
) -> List[Persona]
```
* **Returns:** `List[Persona]`.

---

## ⚡ `fakex.async_engine.AsyncFakex`

Asynchronous persona generator engineered for high-concurrency non-blocking I/O and batch downloads.

```python
class AsyncFakex:
    def __init__(
        self,
        locale: str = "en_US",
        seed: Optional[int] = None,
        max_connections: int = 20,
        timeout: float = 10.0
    )
```

### Constructor Parameters
* **`locale`** (`str`, default: `"en_US"`): Target locale code.
* **`seed`** (`Optional[int]`, default: `None`): Deterministic random seed.
* **`max_connections`** (`int`, default: `20`): Maximum concurrent HTTP sockets.
* **`timeout`** (`float`, default: `10.0`): HTTP connection and read timeout in seconds.

### Methods

#### `async generate_persona(...) -> Persona`
Asynchronously generates a single validated `Persona` instance with optional non-blocking photo download and circular avatar cropping (`DEF-05`, `v0.2.1+`).

```python
async def generate_persona(
    self,
    gender: str = "random",
    age_range: Tuple[int, int] = (18, 65),
    photo_source: str = "none",
    download_dir: Path | str = "./downloads/photos",
    crop_circle: bool = False
) -> Persona
```
* **Parameters:**
  * **`gender`** (`str`, default: `"random"`): `"male"`, `"female"`, or `"random"`.
  * **`age_range`** (`Tuple[int, int]`, default: `(18, 65)`): Minimum and maximum age bounds (auto-swapped if inverted).
  * **`photo_source`** (`str`, default: `"none"`): Photo provider (`"real"`, `"ai"`, `"dice"`, `"pravatar"`, `"none"`).
  * **`download_dir`** (`Path | str`, default: `"./downloads/photos"`): Output directory for downloaded images.
  * **`crop_circle`** (`bool`, default: `False`): Auto-crop image to circular transparent PNG with 2x antialiasing.
* **Returns:** `Persona`.

#### `async generate_batch(...) -> List[Persona]`
Concurrently generates personas and downloads profile photos in regulated chunks of 50.

```python
async def generate_batch(
    self,
    count: int,
    gender: str = "random",
    age_range: Tuple[int, int] = (18, 65),
    photo_source: str = "none",
    download_dir: Path | str = "./downloads/photos",
    crop_circle: bool = False
) -> List[Persona]
```
* **Returns:** `List[Persona]`.

---

## 📸 `fakex.photos.fetcher.PhotoFetcher`

Handles downloading crystal-clear HD profile photos (800x800 to 1024x1024) to local absolute paths.

```python
class PhotoFetcher:
    def __init__(
        self,
        download_dir: Path | str = "./downloads/photos",
        timeout: float = 12.0,
        max_connections: int = 20
    )
```

### Methods
* **`fetch_photo_sync(provider: str, gender: str, persona_id: str) -> PhotoDetails`**: Synchronously retrieves photo using prioritized URL candidates with magic-byte validation.
* **`async fetch_photo_async(client: httpx.AsyncClient, provider: str, gender: str, persona_id: str) -> PhotoDetails`**: Asynchronously downloads photo via shared HTTPX client.

---

## 🖼️ `fakex.photos.providers.PhotoProvider`

Generates direct high-resolution profile image URLs (800x800 to 1024x1024).

### Class Methods
* **`get_candidate_urls(cls, provider: str, gender: str, seed: Optional[str] = None) -> List[str]`**:
  Returns a prioritized list of high-resolution candidate URLs for download with automatic fallback.
* **`get_url(cls, provider: str, gender: str, seed: Optional[str] = None) -> str`**:
  Returns the primary candidate URL.

---

## 🌐 `fakex.locales.registry.LocaleRegistry`

Registry mapping locale codes to provider classes.

### Class Methods
* **`get_provider(cls, locale: str, faker_instance: Faker) -> BaseLocaleProvider`**:
  Resolves the specialized locale provider (`bn_BD`, `hi_IN`, `en_GB`) or returns `GenericFakerLocaleProvider`.

---

## 🧱 `fakex.locales.base.BaseLocaleProvider`

Abstract base class for locale-specific data generation.

```python
class BaseLocaleProvider(ABC):
    def __init__(self, locale: str, faker_instance: Faker)
```

### Abstract Methods
* **`generate_name(self, gender: str) -> Tuple[str, str, str]`**: Returns `(first_name, last_name, full_name)`.
* **`generate_address(self) -> Address`**: Returns localized `Address` instance.
* **`generate_contact(self, first_name: str, last_name: str) -> Contact`**: Returns localized `Contact` instance.

### Concrete Methods
* **`generate_bio(self) -> ProfessionalBio`**: Returns realistic professional bio, employer, industry, and skills.
