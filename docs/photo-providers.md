# Photo Providers & Image Pipeline

Fakex includes an asynchronous, non-blocking profile photo engine designed to fetch verified studio headshots and avatars at high speeds without requiring paid API keys.

---

## 📸 Supported Photo Providers

| Provider Identifier | Source | Resolution & Format | File Size | Best For |
| :--- | :--- | :--- | :---: | :--- |
| `real` | Curated Unsplash Studio & Pravatar HD | **800x800 JPEG** | ~80-120 KB | Production-ready profile headshots, high-res web apps |
| `ai` | ThisPersonDoesNotExist GAN | **1024x1024 JPEG** | ~500-600 KB | Photorealistic synthetic personas, privacy-safe QA |
| `pravatar` | Pravatar HD CDN | **800x800 JPEG** | ~80 KB | Fast portrait downloads with deterministic seeding |
| `dice` | DiceBear Avataaars API | **512x512 PNG** | ~15 KB | Vector illustrations, developer dashboards |
| `none` | *Disabled* | N/A | 0 KB | High-speed data-only seeding (100k+ records) |

---

## 🛡️ Image Magic-Byte Verification

Fakex guarantees that every downloaded file is a valid image binary before writing it to disk. It sniffs the initial payload magic bytes:

- **JPEG:** `\xff\xd8\xff`
- **PNG:** `\x89PNG\r\n\x1a\n`
- **WebP:** `RIFF....WEBP`
- **GIF:** `GIF8`

Any HTML error page, 404 response, or truncated buffer is automatically rejected, and the fetcher fails over to alternate candidate URLs without corrupting your local directory.

---

## ✂️ Circular Avatar Cropping

Using the built-in Pillow cropper (`fakex.photos.crop_to_circle`), downloaded rectangular portraits can be converted to transparent circular PNG avatars:

```python
from fakex.photos import crop_to_circle

# Automatically applies 2x supersampled Lanczos anti-aliasing
circle_avatar_path = crop_to_circle("downloads/photos/user_123.jpg")
print(f"Circular avatar saved to: {circle_avatar_path}")
# Output: downloads/photos/user_123_circle.png
```

Via the CLI:
```bash
fakex generate -c 10 -p real --crop-circle
```

---

## ⚡ Concurrency & Network Architecture

Fakex uses `httpx.AsyncClient` along with `asyncio.gather` and chunked concurrency (chunks of 50) to download hundreds of photos in parallel without socket exhaustion:

```
                            ┌──► Worker 1 ──► [HTTP Request] ──► Write photo.jpg
                            ├──► Worker 2 ──► [HTTP Request] ──► Write photo.jpg
[50 Personas Requested] ───┼──► Worker 3 ──► [HTTP Request] ──► Write photo.jpg
                            ├──► Worker 4 ──► [HTTP Request] ──► Write photo.jpg
                            └──► Worker N ──► [HTTP Request] ──► Write photo.jpg
```

---

## 📁 File Storage & Absolute Paths

Every persona's `photo.local_path` is returned as a verified absolute `pathlib.Path`:

```python
from pathlib import Path
from fakex import Fakex

fx = Fakex()
user = fx.generate_persona(photo_source="real", download_dir="./user_photos")

print(type(user.photo.local_path))    # <class 'pathlib.Path'>
print(user.photo.local_path)          # D:\Workspace\Project\user_photos\3fa85f64_female.jpg
print(user.photo.local_path.exists()) # True
```

### Why Absolute Paths?
Web automation tools like **Playwright**, **Selenium**, and **Cypress** require unambiguous absolute paths when setting file inputs (`page.set_input_files()`, `element.send_keys()`). Relative paths frequently fail in CI/CD runners depending on working directory differences.


### Runtime boundaries (FINAL-FIX-01 candidate)

Age endpoints saturate to 0–120. Offline seed reproducibility applies to generated fields with the same locale, dependency versions and date, not UUIDs or external photos. Locale region determines country; unrecognized regions are labelled Unknown. SQLite exports quote identifiers and roll back failed writes. Photo downloads reject invalid images, responses above 10 MiB and images above 16 million pixels. Cross-platform acceptance pending.


### HTTP response resource boundary

The downloader requests identity content encoding and rejects compressed HTTP transfer representations before decoding image content. Image formats themselves (JPEG, PNG, GIF, WebP, AVIF) remain supported subject to the existing 10 MiB and 16 million pixel limits and successful validation. Provider fallback remains available; network service availability is not guaranteed.
