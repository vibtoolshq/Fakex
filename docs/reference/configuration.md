# Configuration & CLI Reference

This document provides an exhaustive reference of all configuration options, CLI flags, arguments, defaults, and boundary constraints in Fakex.

---

## 💻 CLI Command: `fakex generate`

The `generate` command is the primary CLI interface for batch data generation.

```bash
fakex generate [OPTIONS]
```

### Options & Flags Matrix

| Flag / Option | Short | Type | Default | Accepted Values / Range | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `--count` | `-c` | `int` | `1` | `>= 1` | Total number of personas to generate. Must be positive. |
| `--locale` | `-l` | `str` | `"en_US"` | `"bn_BD"`, `"hi_IN"`, `"en_GB"`, or any valid Faker locale | Cultural and geographical locale code. |
| `--gender` | `-g` | `str` | `"random"` | `"male"`, `"female"`, `"random"` | Gender filter for persona generation. |
| `--min-age` | | `int` | `18` | `0` to `120` | Lower bound for persona age calculation. |
| `--max-age` | | `int` | `65` | `0` to `120` | Upper bound for persona age calculation. |
| `--photo` | `-p` | `str` | `"none"` | `"none"`, `"real"`, `"ai"`, `"dice"`, `"pravatar"` | Profile photo provider source. |
| `--photo-dir` | | `Path` | `./downloads/photos` | Any valid path | Local directory where photos will be saved. |
| `--output` | `-o` | `Path` | `None` | File path ending in `.json`, `.csv`, `.db`, or `.sqlite` | Destination file path for generated dataset. |
| `--preview / --no-preview` | | `bool` | `True` | Flag | Whether to display the interactive Rich preview table. |
| `--crop-circle` | | `bool` | `False` | Flag | Automatically crop downloaded photos into circular transparent PNGs. |
| `--seed` | `-s` | `int` | `None` | Any valid integer | Random seed for deterministic reproducibility. |

---

## 🛠️ CLI Management Commands

### `fakex version`
Prints the engine version, build status, and release info:
```bash
fakex version
# Output: Fakex version 0.2.1 🎭⚡
```

### `fakex locales`
Lists all dedicated regional providers and usage recommendations:
```bash
fakex locales
```

### `fakex gui`
Launches the interactive desktop GUI application (Fakex Studio):
```bash
fakex gui
```

---

## 🐍 Python Engine Configuration Matrix

### `Fakex` Constructor

| Parameter | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `locale` | `str` | `"en_US"` | Locale identifier. Falls back to `"en_US"` if unrecognized. |
| `seed` | `Optional[int]` | `None` | Deterministic random seed for Python and Faker instances. |

### `AsyncFakex` Constructor

| Parameter | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `locale` | `str` | `"en_US"` | Locale identifier. |
| `seed` | `Optional[int]` | `None` | Deterministic random seed. |
| `max_connections` | `int` | `20` | Max concurrent HTTP sockets in the connection pool. |
| `timeout` | `float` | `10.0` | HTTP request timeout in seconds. |
