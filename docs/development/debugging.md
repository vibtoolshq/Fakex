# Debugging & Diagnostics Guide

This guide provides troubleshooting strategies and diagnostic commands for developers building or debugging Fakex applications.

---

## 🔍 Inspecting Persona Data

### 1. Pretty-Printing Serialized Models
Because `Persona` is a Pydantic v2 model, you can instantly inspect its full JSON representation:

```python
from fakex import Fakex

persona = Fakex().generate_persona()
print(persona.model_dump_json(indent=2))
```

### 2. Validating Sub-Models
To inspect nested attributes directly:
```python
print("Address Dict:", persona.address.model_dump())
print("Contact Dict:", persona.contact.model_dump())
print("Bio Dict:    ", persona.bio.model_dump())
```

---

## 🌐 Diagnosing Photo Pipeline Issues

If profile photos fail to download or hang:

1. **Verify Offline Isolation First:**
   Set `photo_source="none"`. If persona generation is instantaneous (< 5ms), the issue is external network latency or CDN blocking, not the Fakex engine.

2. **Inspect Downloaded Magic Bytes Manually:**
   ```python
   from pathlib import Path
   from fakex.photos.fetcher import is_valid_image, detect_image_extension

   raw_bytes = Path("downloads/photos/test_avatar.jpg").read_bytes()
   print("Valid Image:", is_valid_image(raw_bytes))
   print("True Ext:   ", detect_image_extension(raw_bytes))
   ```

3. **Check HTTP Timeouts:**
   When working over high-latency networks, increase the timeout parameter on `AsyncFakex`:
   ```python
   engine = AsyncFakex(timeout=20.0, max_connections=10)
   ```

---

## 💻 CLI Diagnostics

### 1. Disable Rich Table Preview
In automated CI runners or non-interactive terminals, disable terminal formatting using `--no-preview`:
```bash
fakex generate -c 10 --no-preview -o output.json
```

### 2. Inspecting CLI Exit Codes
In shell scripts, verify the exit code:
```bash
fakex generate -c 0
echo $?  # Outputs 1 (Boundary validation error)
```
