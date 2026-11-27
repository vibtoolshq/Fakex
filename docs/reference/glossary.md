# Technical Glossary

This glossary defines technical terms, concepts, and domain vocabulary used throughout the Fakex documentation.

---

### Bounded Semaphore
A concurrency control primitive (`asyncio.Semaphore`) that limits the maximum number of simultaneous asynchronous tasks. In `AsyncFakex`, it prevents network socket exhaustion by capping concurrent HTTP requests at `max_connections` (default: 20).

### Connection Pooling
A software technique where active HTTP sockets are kept alive and reused across multiple requests rather than opening and closing a new TCP handshake for every file download. Implemented in Fakex via `httpx.Limits(max_connections=..., max_keepalive_connections=...)`.

### Database Seeding
The automated process of populating a relational database or document store with an initial set of structured test records for local development, integration testing, or load testing.

### Deterministic Seeding
The ability to reproduce identical random sequences by initializing pseudo-random number generators with a fixed integer seed. Guarantees that automated CI test runs are 100% reproducible and immune to flaky data.

### Magic Bytes (File Signatures)
The leading binary byte sequence in a file header that uniquely identifies its true file format (e.g. `\xff\xd8\xff` for JPEG, `\x89PNG\r\n\x1a\n` for PNG). Fakex uses magic bytes to verify that downloaded portraits are genuine images and not HTML error pages.

### Mock Bio-Data
Realistic personal, employment, and demographic attributes generated specifically for software testing and prototyping, containing zero real-world personally identifiable information (PII).

### Supersampling (2x Lanczos)
An image processing antialiasing technique where graphics or masks are rendered at double resolution (`2x`) and then downsampled to the target size using a high-order filter (e.g. Lanczos). Fakex uses this in `crop_to_circle` to produce crisp circular avatar borders with zero pixelated jaggedness.

### Synthetic Persona
A strictly-typed, complete digital representation of an artificial human user, comprising full names, age, birthdate, geographical address, email, phone number, career details, skills, and optional profile portrait.

### Tilde Expansion
The resolution of the Unix and Windows tilde character (`~`) into the absolute path of the current user's home directory (e.g. `~/photos` -> `C:\Users\Username\photos`). Handled in Fakex via `pathlib.Path.expanduser()`.
