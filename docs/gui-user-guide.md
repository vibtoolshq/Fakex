# Fakex Studio: Desktop GUI Manual

**Fakex Studio** is an open-source, desktop graphical application designed for QA testers, automation developers, and data engineers to visually inspect, generate, and export synthetic personas in real time.

---

## 🚀 1. How to Launch the Application

You can launch Fakex Studio using any of the following 3 methods:

### Method A: Terminal Command Line (Any OS)
```bash
fakex gui
```

### Method B: Python Module Launcher
```bash
python -m fakex.gui
```

### Method C: Dedicated QA Test App Launcher
```bash
python tests/gui_app.py
```

---

## 🖥️ 2. Main Interface Layout

```text
┌────────────────────────────────────────────────────────────────────────────────────────┐
│ 🎭 Fakex Studio — Persona & Bio-Data Lab (QA & Automation)      v0.2.1 • Pydantic v2   │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ [ 👤 Single Persona Studio ]   [ 🚀 Batch Seeding Studio ]   [ 📋 Raw JSON Inspector ] │
├──────────────────────────────┬─────────────────────────────────────────────────────────┤
│ ⚙️ Generation Parameters     │ 👤 Persona Profile Card                                 │
│ Country:    [ bn_BD        ▼]│ [Photo 104x104]  Israt Khanam                           │
│ Gender:     (•)Any ( )M ( )F │ [🔍 View HD]     QA Automation Lead @ CloudScale Labs   │
│ Age Range:  [22] to [38] yrs │                  [FEMALE • 34 YRS • DOB: 1992-02-07]    │
│ Photo Src:  [ Studio HD    ▼]│                  UUID: 2ca36bb6-af80-4f9e-b23d...       │
│ Download:   [ ./downloads/ 📁]├───────────────────────────┬────────────────────────────┤
│                              │ 📞 Contact & Identifiers   │ 📍 Location & Address      │
│ [ ⚡ Generate Persona (F5) ] │ • Phone: +880 14... [Copy] │ • Street: Sadar Road       │
│                              │ • Email: israt@...  [Copy] │ • City: Barisal, Bangladesh│
│ Quick Exports & Actions:     │ • User:  @israt_k   [Copy] │ [Copy Full Address]        │
│ [📋 Copy JSON] [💾 Save JSON]├───────────────────────────┴────────────────────────────┤
│ [📄 Export CSV][📂 Open Dir] │ 💼 Professional Biography & Skills                      │
│                              │ "QA Automation Lead with deep experience in AWS..."     │
│                              │ Skills: AWS, Playwright, Docker, Kubernetes             │
│                              ├─────────────────────────────────────────────────────────┤
│                              │ 🤖 Playwright / Selenium Path:                          │
│                              │ D:\...\photos\2ca36bb6_female.jpg           [Copy Path] │
├──────────────────────────────┴─────────────────────────────────────────────────────────┤
│ ● Engine Ready                                                     Generated in 0.005s │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 📑 3. Tab 1: Single Persona Studio

### ⚙️ Left Sidebar (Generation Parameters):
1. **Country / Locale (Dropdown):**
   - Instant selection: Bangladesh (`bn_BD`), USA (`en_US`), India (`hi_IN`), UK (`en_GB`), Germany (`de_DE`), Japan (`ja_JP`), Canada (`en_CA`), France (`fr_FR`).
2. **Gender Filter (Radio Buttons):**
   - `Any 🎲`: Randomly picks between male and female.
   - `Male 👨`: Generates masculine names and headshots.
   - `Female 👩`: Generates feminine names and headshots.
3. **Age Range (Dual Spinboxes):**
   - Sets minimum and maximum age bounds (e.g. `22` to `38`). Birthdate is computed automatically.
4. **Photo Source (Dropdown):**
   - Options: `Studio Portrait (HD 800x800)`, `AI Face (1024x1024)`, `Pravatar Portrait (800x800)`, `Vector Avatar (DiceBear)`, `None (Skip Photos - High Speed)`.
5. **Download Folder (Entry & 📁 Browse Button):**
   - Select the local folder where downloaded headshots are persisted.
6. **✂️ Circular Avatar (PNG) (Checkbutton):**
   - When checked, headshots are automatically cropped to a circular avatar with transparent alpha corners using 2x antialiasing.
7. **[ ⚡ Generate Persona (F5) ] (Primary Action Button):**
   - Triggers real-time generation. Keyboard shortcut: **`F5`** or **`Ctrl + G`**.
8. **Quick Exports Grid:**
   - `📋 Copy JSON`: Copies serialized Pydantic model to clipboard.
   - `💾 Save JSON`: Saves persona to a `.json` file on disk.
   - `📄 Export CSV`: Saves persona to a flat `.csv` spreadsheet file.
   - `🗄 Export SQLite`: Inserts or appends persona record directly to a `.sqlite` or `.db` database.
   - `📂 Open Dir`: Opens the local photo folder in your OS file explorer (cross-platform on Windows, macOS, and Linux).

### 👤 Right Persona Card:
1. **Fixed Photo Avatar Box (104x104):**
   - Shows a sharp 100x100 thumbnail. When offline or no photo is selected, displays a clean `👤 No Photo` avatar.
   - `[ 🔍 View HD ]`: Opens full-resolution image in default OS image viewer.
2. **Balanced 2-Column Grid (Contact vs. Address):**
   - Symmetrical cards with matching heights and 1-click `Copy` pill buttons.
3. **Professional Bio & Skills:**
   - Displays career background and skills pills.
4. **Playwright / Selenium Path Helper:**
   - Displays verified absolute path with a 1-click `Copy Path` button for file-upload automation.

---

## 🚀 4. Tab 2: Batch Seeding Studio

1. **Control Grid:**
   - Row 1: Batch count (`1` to `2000`), Target Locale, Gender filter (`Any`, `Male`, `Female`), and Age Range spinboxes (`Min Age` to `Max Age`, auto-swapped if inverted).
   - Row 2: Full 5-provider `Photo Source` dropdown, `✂️ Circular Avatar (PNG)` checkbutton, and action button.
2. **`[ 🚀 Run Batch Seeding ]` Button:**
   - Spawns a background thread; the animated progress bar updates live.
3. **Interactive Zebra-Striped Table:**
   - Columns: *Full Name, Gender, Age, Phone, Email, City, Country, Job Title, Photo Status*.
   - **Click-to-Sync:** Clicking any table row synchronizes that persona across Tab 1 (Single Studio) and Tab 3 (Raw JSON).
   - **Double-Click:** Double-clicking any row with an image opens the photo in the default OS viewer.
4. **Batch Export Actions:**
   - `📄 Export CSV`: Writes all rows to spreadsheet CSV.
   - `💾 Export JSON`: Exports all records to UTF-8 JSON.
   - `🗄 Export SQLite`: Exports entire batch to a SQLite database table with indexed email and country columns.

---

## 📋 5. Tab 3: Raw JSON Inspector

1. **Syntax Viewer:**
   - Dark modern IDE code viewer (`#0f172a`) showing formatted Pydantic v2 JSON.
2. **Actions:**
   - `📋 Copy Raw JSON` and `💾 Save JSON`.

---

## ⌨️ 6. Keyboard Shortcuts

| Shortcut | Action |
| :--- | :--- |
| **`F5`** | Regenerate Single Persona |
| **`Ctrl + G`** | Regenerate Single Persona |
