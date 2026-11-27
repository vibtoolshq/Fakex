# Advanced Usage & Concurrency Guide

This guide covers advanced developer capabilities in Fakex: asynchronous execution, high-concurrency photo downloading pipelines, network resilience heuristics, and automated image processing.

---

## ⚡ Asynchronous Generation with `AsyncFakex`

For applications requiring high throughput or downloading large numbers of profile photos concurrently, `fakex.AsyncFakex` provides a non-blocking asynchronous pipeline powered by `httpx` and `asyncio`.

```python
import asyncio
from fakex import AsyncFakex

async def fetch_synthetic_users():
    # Initialize with connection pooling and timeouts
    async_engine = AsyncFakex(
        locale="en_US",
        seed=42,
        max_connections=25,  # Maximum concurrent HTTP sockets
        timeout=12.0          # Per-request HTTP timeout in seconds
    )

    # Concurrently generate personas and fetch HD photos
    personas = await async_engine.generate_batch(
        count=50,
        gender="female",
        age_range=(20, 50),
        photo_source="real",
        download_dir="./downloads/avatars",
        crop_circle=True,
    )

    print(f"Downloaded {len(personas)} personas with photos concurrently.")

    # Or generate a single persona asynchronously without blocking the event loop
    single_user = await async_engine.generate_persona(
        gender="female",
        age_range=(25, 35),
        photo_source="real",
        download_dir="./downloads/avatars",
        crop_circle=True,
    )
    print(f"Generated single async persona: {single_user.full_name}")

if __name__ == "__main__":
    asyncio.run(fetch_synthetic_users())
```

---

## 🛡️ Concurrency & Memory Safeguards

`AsyncFakex` implements two critical safeguards designed to protect production environments from connection timeouts and memory starvation:

### 1. Chunked Batching (`HIGH-02`)
When generating thousands of personas with photos, spawning 1,000+ simultaneous coroutines can overwhelm the operating system's file descriptor table or trigger DNS rate limits.

`AsyncFakex` divides large batches into regulated chunks of 50 tasks:
```python
chunk_size = 50
for i in range(0, len(personas), chunk_size):
    chunk = personas[i : i + chunk_size]
    tasks = [download_worker(p) for p in chunk]
    photo_results = await asyncio.gather(*tasks, return_exceptions=True)
```

### 2. Bounded Semaphores
A concurrency semaphore (`asyncio.Semaphore(max_connections)`) ensures that even within a chunk, active HTTP requests never exceed `max_connections` (default: 20).

---

## 🖼️ The HD Profile Photo Pipeline

Fakex does not use low-quality placeholder boxes or blurry 50x50 avatars. It integrates crystal-clear 800x800 to 1024x1024 studio-grade portraits.

### Available Photo Providers

| Provider Identifier | Image Source & Resolution | Fallback Order |
| :--- | :--- | :--- |
| `"real"` / `"studio"` | High-resolution studio portraits (800x800, Unsplash CDN) | Unsplash → Pravatar |
| `"pravatar"` | Real photography avatars (800x800, Pravatar) | Pravatar → Unsplash |
| `"ai"` | Generative synthetic AI human faces (1024x1024) | AI → Unsplash → Pravatar |
| `"dice"` | Vector illustrated avatars (512x512, DiceBear) | DiceBear → Pravatar |
| `"none"` | Offline generation only. `photo=None`. | None (Instant offline) |

---

## 🔬 Magic-Byte Image Validation (`MED-02`)

External CDNs and APIs occasionally return HTML error pages (e.g. 404 Not Found, 403 Forbidden, Cloudflare challenge screens) with an HTTP 200 status code. Saving these as `.jpg` corrupts downstream image viewers and test automation tools.

Fakex eliminates this issue by validating image buffer magic bytes before writing any file to disk:

```python
def is_valid_image(content: bytes) -> bool:
    if len(content) < 200:
        return False
    return (
        content.startswith(b"\xff\xd8\xff")                  # JPEG
        or content.startswith(b"\x89PNG\r\n\x1a\n")           # PNG
        or (content.startswith(b"RIFF") and b"WEBP" in content[:12]) # WebP
        or content.startswith(b"GIF8")                        # GIF
    )
```

Additionally, `detect_image_extension()` inspects the true binary payload and writes the correct extension (`.jpg`, `.png`, `.webp`, `.gif`), regardless of what URL was requested.

---

## ✂️ Automated Circular Avatar Cropping (`crop_to_circle`)

Modern web applications and mobile apps typically display profile avatars inside circular frames. The `fakex.photos.cropper.crop_to_circle()` function transforms any rectangular portrait into an antialiased circular PNG with a transparent alpha channel.

### Standalone Function Usage

```python
from pathlib import Path
from fakex.photos.cropper import crop_to_circle

# Crops rectangular avatar into transparent circular PNG
circular_png_path = crop_to_circle(
    image_path="downloads/photos/user_male.jpg",
    output_path="downloads/photos/user_male_circular.png"  # Optional
)

print(f"Transformed avatar: {circular_png_path}")
```

### Algorithm Highlights
1. **Centered Square Crop:** Detects `min(width, height)` and extracts a centered 1:1 aspect ratio square.
2. **2x Supersampled Antialiasing:** Draws an elliptical mask at `2x` dimensions and downscales with `Image.Resampling.LANCZOS`. This produces crisp, razor-sharp edges without jagged pixel artifacts.
3. **Alpha Channel Injection:** Converted to `RGBA` mode with an 8-bit alpha mask (`L` channel).
