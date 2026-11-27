# Public API Reference Index

This section constitutes the authoritative, technical API reference manual for the `fakex` library (`v0.2.1`). All types, classes, functions, and exceptions documented here correspond to verified, executable code in the package.

---

## 🏛️ Public Package Exports (`__all__`)

When importing from the root package namespace (`from fakex import ...`), the following public interfaces are exposed:

```python
__all__ = [
    # Core Engines
    "Fakex",
    "AsyncFakex",

    # Pydantic v2 Models & Schemas
    "Persona",
    "Address",
    "Contact",
    "ProfessionalBio",
    "PhotoDetails",

    # Enumerations
    "GenderEnum",
    "PhotoProviderEnum",

    # Exporters
    "export_csv",
    "export_json",
    "export_sqlite",

    # Package Metadata
    "__version__",
]
```

---

## 🧭 API Reference Structure

| Reference Document | Contents & Scope |
| :--- | :--- |
| **[Modules Reference](modules.md)** | Package structure, submodules, internal vs public boundaries. |
| **[Classes Reference](classes.md)** | Class signatures, constructor parameters, methods, and lifecycle for `Fakex`, `AsyncFakex`, `PhotoFetcher`, `PhotoProvider`, `LocaleRegistry`, and locale providers. |
| **[Functions Reference](functions.md)** | Full documentation for standalone utilities: `export_json`, `export_csv`, `export_sqlite`, `crop_to_circle`, `is_valid_image`, and `detect_image_extension`. |
| **[Types & Models Reference](types.md)** | Comprehensive attribute tables, data types, validators, and enums for `Persona`, `Address`, `Contact`, `ProfessionalBio`, `PhotoDetails`, `GenderEnum`, and `PhotoProviderEnum`. |
| **[Exceptions & Errors Reference](exceptions.md)** | Documented exception hierarchy, failure modes, validation errors, and network recovery behaviors. |

---

## 📐 Type Hints & Standards

* **PEP 484 & PEP 585:** Strict type annotations across all signatures.
* **PEP 604:** Union syntax (`Path | str`) supported across Python 3.10+.
* **Pydantic v2:** Fast Rust-backed validation and serialization via `pydantic.BaseModel`.
