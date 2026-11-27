# Internal Systems & Algorithms

This document details the internal algorithms, binary inspection mechanisms, and mathematical techniques implemented in Fakex.

---

## 🔬 1. Binary Magic-Byte Image Validation (`MED-02`)

Relying exclusively on HTTP status codes or Content-Type headers is dangerous in automation testing. CDNs, firewalls, and proxy gateways frequently return 200 OK responses with HTML challenge pages, 404 error layouts, or JSON payloads when rate limits are reached.

Fakex solves this at the byte level by reading the file header signature:

```python
def is_valid_image(content: bytes) -> bool:
    if len(content) < 200:
        return False
    return (
        content.startswith(b"\xff\xd8\xff")                  # JPEG standard magic bytes
        or content.startswith(b"\x89PNG\r\n\x1a\n")           # PNG standard 8-byte header
        or (content.startswith(b"RIFF") and b"WEBP" in content[:12]) # WebP container
        or content.startswith(b"GIF8")                        # GIF87a / GIF89a header
    )
```

### True Extension Sniffing
Downloader utilities often assume the extension from the requested URL (e.g. `avatar.jpg`). If the server returns a WebP image, saving it with `.jpg` breaks file upload filters in browser testing.

`detect_image_extension()` sniffs the binary payload and returns the authentic extension (`"jpg"`, `"png"`, `"webp"`, `"gif"`).

---

## 🎲 2. Deterministic Seed Hashing via CRC32 (`MED-01`)

To guarantee identical photo selection across different machines, platforms, and Python interpreter runs, Fakex uses `zlib.crc32`:

* **The Problem:** Python's standard `hash()` incorporates `PYTHONHASHSEED`, which randomizes string hashes across separate Python process invocations.
* **The Solution:** Computing the 32-bit Cyclic Redundancy Checksum (`zlib.crc32`) produces an identical integer for any given string on Windows, Linux, and macOS:

```python
idx = zlib.crc32(seed_val.encode("utf-8")) % len(catalog)
```

---

## ✂️ 3. Supersampled Circular Cropping Algorithm

Circular avatar masking often suffers from ugly jagged pixelation (aliasing) around the curve. Fakex eliminates this via 2x supersampling and Lanczos downsampling:

```mermaid
graph LR
    Input[Rectangular Portrait] --> Square[Centered Square Crop]
    Square --> HighResMask[Generate 2x Scaled Oval Mask 2048x2048]
    HighResMask --> Lanczos[Lanczos Antialiased Resize to 1024x1024]
    Square --> Alpha[Apply Alpha Mask Channel]
    Lanczos --> Alpha
    Alpha --> Output[Smooth Transparent PNG Avatar]
```

1. **Aspect Normalization:** Calculates `min_dim = min(width, height)` and extracts `(left, top, left + min_dim, top + min_dim)`.
2. **Supersampled Mask:** Generates a grayscale (`L`) mask at double resolution (`min_dim * 2, min_dim * 2`) and draws a white ellipse (`fill=255`).
3. **Lanczos Downscaling:** Scales mask down to `(min_dim, min_dim)` using `Image.Resampling.LANCZOS`, transforming jagged 1-bit edges into a smooth 8-bit antialiased alpha gradient.
4. **Alpha Injection:** Injects mask into the image's alpha channel via `img.putalpha(mask)`.

---

## 🖥️ 4. Non-Blocking Desktop GUI Architecture

The interactive Fakex Studio application (`src/fakex/gui.py`) implements a non-blocking architecture:

1. **Instant Boot (0.002s):** On initial launch, the GUI renders the UI immediately using an offline synthetic record (`initial_fast=True`) without making any HTTP network calls.
2. **Background Thread Worker:** All subsequent photo downloads and network requests run in a separate daemon thread (`threading.Thread(target=worker, daemon=True)`).
3. **Thread-Safe UI Updates:** Image thumbnail resizing (`Image.resize(..., LANCZOS)`) is performed inside the background worker before scheduling UI label updates on the main Tkinter event loop via `root.after()`. This ensures the desktop UI never freezes or stutters.
