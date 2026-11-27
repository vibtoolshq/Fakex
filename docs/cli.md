# CLI Reference Guide

Fakex includes an automated, feature-complete Command-Line Interface (CLI) built with **Typer** and enhanced with **Rich** terminal styling.

---

## 🚀 Basic Syntax

```bash
fakex [COMMAND] [OPTIONS]
# or via Python module:
python -m fakex [COMMAND] [OPTIONS]
```

### Available Commands:
- `generate`: Generate synthetic personas with optional headshot downloads and export to SQLite, JSON, or CSV.
- `gui`: Launch the interactive Fakex Studio Desktop GUI for visual inspection and live seeding.
- `locales`: Display all registered cultural localization providers.
- `version`: Print current Fakex version and engine architecture info.

---

## 🛠️ The `generate` Command

The primary command for generating synthetic personas from the terminal.

```bash
fakex generate [OPTIONS]
```

### Command Flags & Parameters:

| Option | Short | Type | Default | Description |
| :--- | :---: | :---: | :---: | :--- |
| `--count` | `-c` | Integer | `1` | Number of personas to generate (must be >= 1). |
| `--locale` | `-l` | String | `en_US` | Country/locale code (`bn_BD`, `hi_IN`, `en_GB`, `en_US`, etc.). |
| `--gender` | `-g` | Choice | `random` | Gender filter (`male`, `female`, `random`). |
| `--min-age` | | Integer | `18` | Minimum age threshold (auto-clamped between 0 and 120). |
| `--max-age` | | Integer | `65` | Maximum age threshold. |
| `--photo` | `-p` | Choice | `none` | Profile photo type (`none`, `real`, `ai`, `dice`). |
| `--photo-dir` | | Path | `./downloads/photos` | Local directory to save downloaded photos. |
| `--crop-circle` | | Boolean | `False` | Automatically crop headshots into transparent circular PNG avatars. |
| `--output` | `-o` | Path | `None` | Export destination (supports `.sqlite`, `.db`, `.json`, `.csv`). |
| `--preview / --no-preview` | | Boolean | `True` | Display a stylized Rich table preview in the terminal. |
| `--seed` | `-s` | Integer | `None` | Seed value for deterministic output. |

---

## 💡 Practical CLI Examples

### 1. Terminal Preview
Generate 3 Bangladesh personas and preview them in a colorful Rich table:
```bash
fakex generate -c 3 -l bn_BD
```

### 2. Direct SQLite Database Seeding
Seed an SQLite database with 1,000 synthetic records in < 1 second:
```bash
fakex generate -c 1000 -l en_US -o dev_users.sqlite --no-preview
```

### 3. Generate Test Accounts with Real Photos & Circular Avatars
Generate 10 female test profiles with real HD headshots and circular PNG avatars:
```bash
fakex generate -c 10 -l hi_IN -g female -p real --crop-circle -o users.csv
```

### 4. Bulk JSON Seeding
Generate 5,000 synthetic UK profiles to JSON without photos:
```bash
fakex generate -c 5000 -l en_GB -o uk_users.json --no-preview
```

### 5. Launch the Desktop GUI
```bash
fakex gui
```
