"""Fakex Studio - Production-Grade Compact GUI Persona & Bio-Data Generator.

A polished, compact, responsive desktop application with a clean modern grid layout,
refined color palette, and zero-freeze asynchronous background processing.
"""

import asyncio
import threading
import time
import tkinter as tk
from datetime import datetime
from pathlib import Path
from queue import Empty, SimpleQueue
from tkinter import filedialog, messagebox, ttk
from tkinter.scrolledtext import ScrolledText
from typing import ClassVar

try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

from fakex import AsyncFakex, Fakex, Persona, __version__
from fakex.exporters import export_csv, export_json, export_sqlite


def make_flat_btn(
    parent,
    text: str,
    command,
    bg: str = "#0284c7",
    fg: str = "#ffffff",
    hover_bg: str = "#0369a1",
    font=("Segoe UI", 9, "bold"),
    padx: int = 10,
    pady: int = 4,
    width: int | None = None,
) -> tk.Button:
    """Helper to create crisp, modern flat buttons with native hover feedback."""
    kwargs = {
        "text": text,
        "command": command,
        "bg": bg,
        "fg": fg,
        "activebackground": hover_bg,
        "activeforeground": fg,
        "relief": "flat",
        "bd": 0,
        "font": font,
        "padx": padx,
        "pady": pady,
        "cursor": "hand2",
    }
    if width:
        kwargs["width"] = width
    btn = tk.Button(parent, **kwargs)

    def on_enter(e):
        if str(btn["state"]) == "normal":
            btn.config(bg=hover_bg)

    def on_leave(e):
        if str(btn["state"]) == "normal":
            btn.config(bg=bg)

    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    return btn


class FakexStudioApp(tk.Tk):
    """Production-grade Compact GUI Application for Fakex."""

    LOCALES: ClassVar[list[tuple[str, str]]] = [
        ("bn_BD", "Bangladesh (bn_BD)"),
        ("en_US", "United States (en_US)"),
        ("hi_IN", "India (hi_IN)"),
        ("en_GB", "United Kingdom (en_GB)"),
        ("de_DE", "Germany (de_DE)"),
        ("ja_JP", "Japan (ja_JP)"),
        ("en_CA", "Canada (en_CA)"),
        ("fr_FR", "France (fr_FR)"),
    ]

    PHOTO_PROVIDERS: ClassVar[list[tuple[str, str]]] = [
        ("real", "Studio Portrait (HD 800x800)"),
        ("ai", "AI Face (1024x1024)"),
        ("pravatar", "Pravatar Portrait (800x800)"),
        ("dice", "Vector Avatar (DiceBear 512)"),
        ("none", "None (Skip Photos - High Speed)"),
    ]

    def __init__(self):
        super().__init__()

        # Compact, high-DPI friendly window sizing (fits 1366x768 effortlessly)
        self.title(f"Fakex Studio v{__version__} — Persona & Bio-Data Lab")
        self.geometry("920x640")
        self.minsize(860, 580)
        self.config(bg="#f8fafc")

        # State
        self.current_persona: Persona | None = None
        self.batch_personas: list[Persona] = []
        self.photo_image_tk = None
        self._ui_queue = SimpleQueue()
        self._closing = threading.Event()
        self._initial_after = None
        self._queue_after = None
        self.photo_dir = Path("./downloads/photos").resolve()
        self.photo_dir.mkdir(parents=True, exist_ok=True)

        self._setup_theme()
        self._build_header()
        self._build_tabs()
        self._build_statusbar()

        # Keyboard shortcuts
        self.bind("<F5>", lambda e: self.on_generate_single())
        self.bind("<Control-g>", lambda e: self.on_generate_single())

        # Instant initial load (Offline mode in 0.002s - ZERO UI freeze on launch)
        self._initial_after = self.after(50, self._initial_generate)
        self._queue_after = self.after(25, self._drain_ui_queue)

    def _initial_generate(self):
        self._initial_after = None
        if not self._closing.is_set():
            self.on_generate_single(initial_fast=True)

    def _drain_ui_queue(self):
        """Dispatch background results on the owner thread."""
        self._queue_after = None
        if self._closing.is_set():
            return
        try:
            for _ in range(100):
                try:
                    method, args = self._ui_queue.get_nowait()
                except Empty:
                    break
                getattr(self, method)(*args)
                if self._closing.is_set():
                    return
        finally:
            if not self._closing.is_set():
                self._queue_after = self.after(25, self._drain_ui_queue)

    def destroy(self):
        """Cancel scheduled callbacks before destroying native widgets."""
        if self._closing.is_set():
            return
        self._closing.set()
        for callback in (self._initial_after, self._queue_after):
            if callback is not None:
                self.after_cancel(callback)
        self._initial_after = self._queue_after = None
        super().destroy()

    def _setup_theme(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        # Theme selection is optional; retain Tk's native fallback.
        except Exception:  # noqa: BLE001, S110
            pass

        # Color Palette
        self.CLR_HEADER = "#0f172a"
        self.CLR_PRIMARY = "#0284c7"
        self.CLR_PRIMARY_HOVER = "#0369a1"
        self.CLR_BG = "#f8fafc"
        self.CLR_CARD = "#ffffff"
        self.CLR_BORDER = "#e2e8f0"
        self.CLR_TEXT_MAIN = "#0f172a"
        self.CLR_TEXT_MUTED = "#64748b"

        # Global TTK defaults
        style.configure(".", background=self.CLR_BG, foreground=self.CLR_TEXT_MAIN)
        style.configure("TFrame", background=self.CLR_BG)

        # Notebook & Tabs
        style.configure("TNotebook", background=self.CLR_BG, borderwidth=0)
        style.configure(
            "TNotebook.Tab",
            background="#e2e8f0",
            foreground="#475569",
            padding=[16, 6],
            font=("Segoe UI", 9, "bold"),
            borderwidth=0,
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", "#ffffff")],
            foreground=[("selected", self.CLR_PRIMARY)],
        )

        # Treeview styling (Clean modern headers and striped rows)
        style.configure(
            "Treeview.Heading",
            background="#0f172a",
            foreground="#ffffff",
            font=("Segoe UI", 8, "bold"),
            borderwidth=0,
            padding=[6, 4],
        )
        style.map("Treeview.Heading", background=[("active", "#1e293b")])
        style.configure(
            "Treeview",
            background="#ffffff",
            fieldbackground="#ffffff",
            foreground=self.CLR_TEXT_MAIN,
            rowheight=24,
            font=("Segoe UI", 8),
            borderwidth=1,
            relief="solid",
        )

    def _build_header(self):
        header = tk.Frame(self, bg=self.CLR_HEADER, height=40, padx=14, pady=6)
        header.pack(fill="x", side="top")

        title_lbl = tk.Label(
            header,
            text="🎭 Fakex Studio",
            font=("Segoe UI", 12, "bold"),
            bg=self.CLR_HEADER,
            fg="#38bdf8",
        )
        title_lbl.pack(side="left")

        sub_lbl = tk.Label(
            header,
            text="— Persona & Bio-Data Lab (QA & Automation)",
            font=("Segoe UI", 9),
            bg=self.CLR_HEADER,
            fg="#94a3b8",
        )
        sub_lbl.pack(side="left", padx=8)

        badge_lbl = tk.Label(
            header,
            text=f"v{__version__} • Pydantic v2 • Async HTTPX",
            font=("Segoe UI", 8, "bold"),
            bg="#1e293b",
            fg="#38bdf8",
            padx=8,
            pady=2,
        )
        badge_lbl.pack(side="right")

    def _build_tabs(self):
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=8, pady=(4, 0))

        # Tab 1: Single Persona Studio
        self.tab_single = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_single, text=" 👤 Single Persona Studio ")
        self._setup_single_persona_tab()

        # Tab 2: Batch Seeding Studio
        self.tab_batch = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_batch, text=" 🚀 Batch Seeding Studio ")
        self._setup_batch_tab()

        # Tab 3: Raw JSON & Schema Inspector
        self.tab_json = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_json, text=" 📋 Raw JSON Inspector ")
        self._setup_json_tab()

    # -------------------------------------------------------------
    # TAB 1: SINGLE PERSONA STUDIO (Polished 2-Column Grid)
    # -------------------------------------------------------------
    def _setup_single_persona_tab(self):
        container = tk.Frame(self.tab_single, bg=self.CLR_BG, padx=4, pady=4)
        container.pack(fill="both", expand=True)

        # 2-Column Grid: Left Sidebar (width 260) | Right Content Card
        container.columnconfigure(0, weight=0, minsize=265)
        container.columnconfigure(1, weight=1)
        container.rowconfigure(0, weight=1)

        # --- LEFT CONTROLS SIDEBAR ---
        ctrl_card = tk.Frame(
            container,
            bg=self.CLR_CARD,
            highlightbackground=self.CLR_BORDER,
            highlightthickness=1,
            padx=10,
            pady=10,
        )
        ctrl_card.grid(row=0, column=0, sticky="nsew", padx=(0, 6), pady=2)

        # Title
        tk.Label(
            ctrl_card,
            text="⚙️ Generation Parameters",
            font=("Segoe UI", 9, "bold"),
            bg=self.CLR_CARD,
            fg=self.CLR_TEXT_MAIN,
        ).pack(anchor="w", pady=(0, 8))

        # 1. Locale
        tk.Label(ctrl_card, text="Country / Locale:", font=("Segoe UI", 8, "bold"), bg=self.CLR_CARD, fg=self.CLR_TEXT_MUTED).pack(anchor="w")
        self.combo_locale = ttk.Combobox(
            ctrl_card,
            values=[loc[1] for loc in self.LOCALES],
            state="readonly",
            font=("Segoe UI", 8),
        )
        self.combo_locale.current(0)
        self.combo_locale.pack(fill="x", pady=(1, 6))

        # 2. Gender
        tk.Label(ctrl_card, text="Gender Filter:", font=("Segoe UI", 8, "bold"), bg=self.CLR_CARD, fg=self.CLR_TEXT_MUTED).pack(anchor="w")
        gender_box = tk.Frame(ctrl_card, bg=self.CLR_CARD)
        gender_box.pack(fill="x", pady=(1, 6))
        self.var_gender = tk.StringVar(value="random")
        ttk.Radiobutton(gender_box, text="Any 🎲", value="random", variable=self.var_gender).pack(side="left", padx=1)
        ttk.Radiobutton(gender_box, text="Male 👨", value="male", variable=self.var_gender).pack(side="left", padx=1)
        ttk.Radiobutton(gender_box, text="Female 👩", value="female", variable=self.var_gender).pack(side="left", padx=1)

        # 3. Age Range
        tk.Label(ctrl_card, text="Age Range (Min - Max):", font=("Segoe UI", 8, "bold"), bg=self.CLR_CARD, fg=self.CLR_TEXT_MUTED).pack(anchor="w")
        age_box = tk.Frame(ctrl_card, bg=self.CLR_CARD)
        age_box.pack(fill="x", pady=(1, 6))
        self.spin_min_age = ttk.Spinbox(age_box, from_=1, to=100, width=4, font=("Segoe UI", 8))
        self.spin_min_age.set(22)
        self.spin_min_age.pack(side="left")
        tk.Label(age_box, text=" to ", font=("Segoe UI", 8), bg=self.CLR_CARD, fg=self.CLR_TEXT_MUTED).pack(side="left")
        self.spin_max_age = ttk.Spinbox(age_box, from_=1, to=100, width=4, font=("Segoe UI", 8))
        self.spin_max_age.set(38)
        self.spin_max_age.pack(side="left")
        tk.Label(age_box, text=" yrs", font=("Segoe UI", 8), bg=self.CLR_CARD, fg=self.CLR_TEXT_MUTED).pack(side="left", padx=2)

        # 4. Photo Provider
        tk.Label(ctrl_card, text="Photo Source:", font=("Segoe UI", 8, "bold"), bg=self.CLR_CARD, fg=self.CLR_TEXT_MUTED).pack(anchor="w")
        self.combo_photo = ttk.Combobox(
            ctrl_card,
            values=[p[1] for p in self.PHOTO_PROVIDERS],
            state="readonly",
            font=("Segoe UI", 8),
        )
        self.combo_photo.current(4)
        self.combo_photo.pack(fill="x", pady=(1, 6))

        # 5. Photos Directory
        tk.Label(ctrl_card, text="Download Folder:", font=("Segoe UI", 8, "bold"), bg=self.CLR_CARD, fg=self.CLR_TEXT_MUTED).pack(anchor="w")
        dir_box = tk.Frame(ctrl_card, bg=self.CLR_CARD)
        dir_box.pack(fill="x", pady=(1, 6))
        self.entry_photo_dir = ttk.Entry(dir_box, font=("Segoe UI", 8))
        self.entry_photo_dir.insert(0, str(self.photo_dir))
        self.entry_photo_dir.pack(side="left", fill="x", expand=True)
        btn_browse = make_flat_btn(dir_box, "📁", self._browse_photo_dir, bg="#e2e8f0", fg="#334155", hover_bg="#cbd5e1", padx=6, pady=2)
        btn_browse.pack(side="left", padx=(3, 0))

        # Circular Avatar Option (DEF-06)
        self.var_crop_circle_tab1 = tk.BooleanVar(value=False)
        self.chk_crop_circle_tab1 = ttk.Checkbutton(
            ctrl_card,
            text="✂️ Circular Avatar (PNG)",
            variable=self.var_crop_circle_tab1,
        )
        self.chk_crop_circle_tab1.pack(anchor="w", pady=(0, 6))

        # 6. Generate Action Button
        self.btn_generate = make_flat_btn(
            ctrl_card,
            "⚡ Generate Persona (F5)",
            self.on_generate_single,
            bg=self.CLR_PRIMARY,
            fg="#ffffff",
            hover_bg=self.CLR_PRIMARY_HOVER,
            font=("Segoe UI", 9, "bold"),
            pady=6,
        )
        self.btn_generate.pack(fill="x", pady=(4, 10))

        # Divider
        tk.Frame(ctrl_card, bg=self.CLR_BORDER, height=1).pack(fill="x", pady=6)

        # 7. Quick Exports & Actions Grid
        tk.Label(
            ctrl_card,
            text="Quick Exports & Actions:",
            font=("Segoe UI", 8, "bold"),
            bg=self.CLR_CARD,
            fg=self.CLR_TEXT_MUTED,
        ).pack(anchor="w", pady=(0, 4))

        act_grid = tk.Frame(ctrl_card, bg=self.CLR_CARD)
        act_grid.pack(fill="x", pady=2)
        act_grid.columnconfigure(0, weight=1)
        act_grid.columnconfigure(1, weight=1)

        btn_copy_json = make_flat_btn(act_grid, "📋 Copy JSON", self.on_copy_full_json, bg="#f1f5f9", fg="#334155", hover_bg="#e2e8f0", font=("Segoe UI", 8), pady=3)
        btn_copy_json.grid(row=0, column=0, sticky="ew", padx=1, pady=2)

        btn_save_json = make_flat_btn(act_grid, "💾 Save JSON", self.on_save_persona_json, bg="#f1f5f9", fg="#334155", hover_bg="#e2e8f0", font=("Segoe UI", 8), pady=3)
        btn_save_json.grid(row=0, column=1, sticky="ew", padx=1, pady=2)

        btn_save_csv = make_flat_btn(act_grid, "📄 Export CSV", self.on_save_persona_csv, bg="#f1f5f9", fg="#334155", hover_bg="#e2e8f0", font=("Segoe UI", 8), pady=3)
        btn_save_csv.grid(row=1, column=0, sticky="ew", padx=1, pady=2)

        btn_save_sqlite = make_flat_btn(act_grid, "🗄 Export SQLite", self.on_save_persona_sqlite, bg="#f1f5f9", fg="#334155", hover_bg="#e2e8f0", font=("Segoe UI", 8), pady=3)
        btn_save_sqlite.grid(row=1, column=1, sticky="ew", padx=1, pady=2)

        btn_open_photos = make_flat_btn(act_grid, "📂 Open Photos Directory", self._open_photos_folder, bg="#f1f5f9", fg="#334155", hover_bg="#e2e8f0", font=("Segoe UI", 8), pady=3)
        btn_open_photos.grid(row=2, column=0, columnspan=2, sticky="ew", padx=1, pady=2)

        # --- RIGHT PERSONA CARD PANEL ---
        card_wrapper = tk.Frame(container, bg=self.CLR_BG)
        card_wrapper.grid(row=0, column=1, sticky="nsew", pady=2)
        self._build_persona_card(card_wrapper)

    def _build_persona_card(self, parent):
        card = tk.Frame(
            parent,
            bg=self.CLR_CARD,
            highlightbackground=self.CLR_BORDER,
            highlightthickness=1,
            padx=12,
            pady=10,
        )
        card.pack(fill="both", expand=True)

        # -------------------------------------------------------------
        # Section 0: Top Identity Banner (Fixed Photo Box on Left)
        # -------------------------------------------------------------
        top_banner = tk.Frame(card, bg=self.CLR_CARD)
        top_banner.pack(fill="x", pady=(0, 8))

        # Fixed Photo Container (104x104 frame with zero character stretching)
        photo_box = tk.Frame(
            top_banner,
            bg="#f1f5f9",
            highlightbackground=self.CLR_BORDER,
            highlightthickness=1,
            width=104,
            height=104,
        )
        photo_box.pack_propagate(False)
        photo_box.pack(side="left", padx=(0, 12))

        self.lbl_photo = tk.Label(
            photo_box,
            text="👤\nNo Photo",
            bg="#f1f5f9",
            fg=self.CLR_TEXT_MUTED,
            font=("Segoe UI", 8, "bold"),
        )
        self.lbl_photo.pack(fill="both", expand=True)

        # Meta & View HD underneath photo
        photo_ctrl = tk.Frame(top_banner, bg=self.CLR_CARD)
        photo_ctrl.pack(side="left", padx=(0, 10), fill="y")

        self.lbl_photo_meta = tk.Label(
            photo_ctrl,
            text="",
            font=("Segoe UI", 7, "bold"),
            bg=self.CLR_CARD,
            fg=self.CLR_PRIMARY,
        )
        self.lbl_photo_meta.pack(anchor="w", pady=(2, 2))

        self.btn_open_full_photo = make_flat_btn(
            photo_ctrl,
            "🔍 View HD",
            self._open_hd_photo,
            bg="#f1f5f9",
            fg=self.CLR_PRIMARY,
            hover_bg="#e2e8f0",
            font=("Segoe UI", 7, "bold"),
            padx=6,
            pady=2,
        )
        self.btn_open_full_photo.pack(anchor="w")

        # Identity Details (Right)
        info_frame = tk.Frame(top_banner, bg=self.CLR_CARD)
        info_frame.pack(side="left", fill="both", expand=True)

        self.lbl_full_name = tk.Label(
            info_frame,
            text="Generating...",
            font=("Segoe UI", 15, "bold"),
            bg=self.CLR_CARD,
            fg=self.CLR_TEXT_MAIN,
        )
        self.lbl_full_name.pack(anchor="w")

        self.lbl_job_headline = tk.Label(
            info_frame,
            text="",
            font=("Segoe UI", 9),
            bg=self.CLR_CARD,
            fg=self.CLR_PRIMARY,
        )
        self.lbl_job_headline.pack(anchor="w", pady=(1, 3))

        # Vitals Pill Tag (Clean, compact rounded look)
        self.lbl_vitals = tk.Label(
            info_frame,
            text="",
            font=("Segoe UI", 8, "bold"),
            bg="#f1f5f9",
            fg="#334155",
            padx=8,
            pady=2,
        )
        self.lbl_vitals.pack(anchor="w", pady=(1, 3))

        self.lbl_uuid = tk.Label(
            info_frame,
            text="",
            font=("Consolas", 7),
            bg=self.CLR_CARD,
            fg="#94a3b8",
        )
        self.lbl_uuid.pack(anchor="w")

        # -------------------------------------------------------------
        # Section 1: Balanced 2-Column Grid (Contact | Location)
        # -------------------------------------------------------------
        grid_row1 = tk.Frame(card, bg=self.CLR_CARD)
        grid_row1.pack(fill="x", pady=3)
        grid_row1.columnconfigure(0, weight=1)
        grid_row1.columnconfigure(1, weight=1)

        # Left Card: Contact & Identifiers
        sec_contact = tk.Frame(
            grid_row1,
            bg="#f8fafc",
            highlightbackground=self.CLR_BORDER,
            highlightthickness=1,
            padx=8,
            pady=6,
        )
        sec_contact.grid(row=0, column=0, sticky="nsew", padx=(0, 4))

        tk.Label(
            sec_contact,
            text="📞 Contact & Identifiers",
            font=("Segoe UI", 8, "bold"),
            bg="#f8fafc",
            fg=self.CLR_TEXT_MAIN,
        ).pack(anchor="w", pady=(0, 4))

        # Phone row
        r1 = tk.Frame(sec_contact, bg="#f8fafc")
        r1.pack(fill="x", pady=1)
        tk.Label(r1, text="Phone:", width=6, anchor="w", bg="#f8fafc", font=("Segoe UI", 8, "bold"), fg=self.CLR_TEXT_MUTED).pack(side="left")
        self.lbl_phone = tk.Label(r1, text="", bg="#f8fafc", fg="#16a34a", font=("Segoe UI", 8, "bold"))
        self.lbl_phone.pack(side="left", padx=2)
        make_flat_btn(r1, "Copy", lambda: self._copy_text(self.lbl_phone.cget("text")), bg="#e2e8f0", fg="#334155", hover_bg="#cbd5e1", font=("Segoe UI", 7), padx=6, pady=1).pack(side="right")

        # Email row
        r2 = tk.Frame(sec_contact, bg="#f8fafc")
        r2.pack(fill="x", pady=1)
        tk.Label(r2, text="Email:", width=6, anchor="w", bg="#f8fafc", font=("Segoe UI", 8, "bold"), fg=self.CLR_TEXT_MUTED).pack(side="left")
        self.lbl_email = tk.Label(r2, text="", bg="#f8fafc", fg="#2563eb", font=("Segoe UI", 8))
        self.lbl_email.pack(side="left", padx=2)
        make_flat_btn(r2, "Copy", lambda: self._copy_text(self.lbl_email.cget("text")), bg="#e2e8f0", fg="#334155", hover_bg="#cbd5e1", font=("Segoe UI", 7), padx=6, pady=1).pack(side="right")

        # Username row
        r3 = tk.Frame(sec_contact, bg="#f8fafc")
        r3.pack(fill="x", pady=1)
        tk.Label(r3, text="User:", width=6, anchor="w", bg="#f8fafc", font=("Segoe UI", 8, "bold"), fg=self.CLR_TEXT_MUTED).pack(side="left")
        self.lbl_username = tk.Label(r3, text="", bg="#f8fafc", font=("Consolas", 8), fg="#334155")
        self.lbl_username.pack(side="left", padx=2)
        make_flat_btn(r3, "Copy", lambda: self._copy_text(self.lbl_username.cget("text")), bg="#e2e8f0", fg="#334155", hover_bg="#cbd5e1", font=("Segoe UI", 7), padx=6, pady=1).pack(side="right")

        # Right Card: Location & Address
        sec_address = tk.Frame(
            grid_row1,
            bg="#f8fafc",
            highlightbackground=self.CLR_BORDER,
            highlightthickness=1,
            padx=8,
            pady=6,
        )
        sec_address.grid(row=0, column=1, sticky="nsew", padx=(4, 0))

        top_addr = tk.Frame(sec_address, bg="#f8fafc")
        top_addr.pack(fill="x")
        tk.Label(
            top_addr,
            text="📍 Location & Address",
            font=("Segoe UI", 8, "bold"),
            bg="#f8fafc",
            fg=self.CLR_TEXT_MAIN,
        ).pack(side="left")

        make_flat_btn(
            top_addr,
            "Copy Address",
            lambda: self._copy_text(self.lbl_address.cget("text")),
            bg="#e2e8f0",
            fg="#334155",
            hover_bg="#cbd5e1",
            font=("Segoe UI", 7),
            padx=6,
            pady=1,
        ).pack(side="right")

        self.lbl_address = tk.Label(
            sec_address,
            text="",
            bg="#f8fafc",
            justify="left",
            font=("Segoe UI", 8),
            fg="#334155",
            wraplength=240,
        )
        self.lbl_address.pack(anchor="w", pady=(4, 0), fill="both", expand=True)

        # -------------------------------------------------------------
        # Section 2: Professional Biography & Skills (Full Width)
        # -------------------------------------------------------------
        sec_bio = tk.Frame(
            card,
            bg="#f8fafc",
            highlightbackground=self.CLR_BORDER,
            highlightthickness=1,
            padx=8,
            pady=6,
        )
        sec_bio.pack(fill="x", pady=4)

        tk.Label(
            sec_bio,
            text="💼 Professional Biography & Skills",
            font=("Segoe UI", 8, "bold"),
            bg="#f8fafc",
            fg=self.CLR_TEXT_MAIN,
        ).pack(anchor="w", pady=(0, 2))

        self.lbl_bio_summary = tk.Label(
            sec_bio,
            text="",
            bg="#f8fafc",
            wraplength=560,
            justify="left",
            font=("Segoe UI", 8),
            fg="#334155",
        )
        self.lbl_bio_summary.pack(anchor="w", pady=(0, 2))

        self.lbl_skills = tk.Label(
            sec_bio,
            text="",
            bg="#f8fafc",
            fg=self.CLR_PRIMARY,
            font=("Segoe UI", 8, "bold"),
            wraplength=560,
            justify="left",
        )
        self.lbl_skills.pack(anchor="w")

        # -------------------------------------------------------------
        # Section 3: Automation File Path Helper (Selenium / Playwright)
        # -------------------------------------------------------------
        sec_auto = tk.Frame(
            card,
            bg="#f8fafc",
            highlightbackground=self.CLR_BORDER,
            highlightthickness=1,
            padx=8,
            pady=4,
        )
        sec_auto.pack(fill="x", pady=(2, 0))

        r_auto = tk.Frame(sec_auto, bg="#f8fafc")
        r_auto.pack(fill="x")

        tk.Label(
            r_auto,
            text="🤖 Playwright / Selenium Path:",
            bg="#f8fafc",
            font=("Segoe UI", 8, "bold"),
            fg=self.CLR_TEXT_MUTED,
        ).pack(side="left", padx=(0, 4))

        self.lbl_photo_path = tk.Label(
            r_auto,
            text="No local photo downloaded.",
            bg="#f8fafc",
            font=("Consolas", 7),
            fg="#475569",
            anchor="w",
        )
        self.lbl_photo_path.pack(side="left", fill="x", expand=True)

        make_flat_btn(
            r_auto,
            "Copy Path",
            self._copy_photo_path,
            bg="#e2e8f0",
            fg="#334155",
            hover_bg="#cbd5e1",
            font=("Segoe UI", 7),
            padx=6,
            pady=1,
        ).pack(side="right")

    # -------------------------------------------------------------
    # TAB 2: BATCH SEEDING STUDIO (Compact Control Bar & Styled Table)
    # -------------------------------------------------------------
    def _setup_batch_tab(self):
        container = tk.Frame(self.tab_batch, bg=self.CLR_BG, padx=4, pady=4)
        container.pack(fill="both", expand=True)

        # Top Control Bar (Clean 2-Row Card)
        top_ctrl = tk.Frame(
            container,
            bg=self.CLR_CARD,
            highlightbackground=self.CLR_BORDER,
            highlightthickness=1,
            padx=8,
            pady=6,
        )
        top_ctrl.pack(fill="x", pady=(0, 4))

        # Row 1: Generation Filters (Count, Locale, Gender, Age Range)
        ctrl_row1 = tk.Frame(top_ctrl, bg=self.CLR_CARD)
        ctrl_row1.pack(fill="x", pady=(0, 4))

        tk.Label(ctrl_row1, text="Count:", font=("Segoe UI", 8, "bold"), bg=self.CLR_CARD, fg=self.CLR_TEXT_MUTED).pack(side="left", padx=(0, 2))
        self.spin_batch_count = ttk.Spinbox(ctrl_row1, from_=1, to=5000, width=5, font=("Segoe UI", 8))
        self.spin_batch_count.set(25)
        self.spin_batch_count.pack(side="left", padx=(0, 8))

        tk.Label(ctrl_row1, text="Locale:", font=("Segoe UI", 8, "bold"), bg=self.CLR_CARD, fg=self.CLR_TEXT_MUTED).pack(side="left", padx=(0, 2))
        self.combo_batch_locale = ttk.Combobox(
            ctrl_row1,
            values=[loc[1] for loc in self.LOCALES],
            state="readonly",
            width=20,
            font=("Segoe UI", 8),
        )
        self.combo_batch_locale.current(0)
        self.combo_batch_locale.pack(side="left", padx=(0, 8))

        tk.Label(ctrl_row1, text="Gender:", font=("Segoe UI", 8, "bold"), bg=self.CLR_CARD, fg=self.CLR_TEXT_MUTED).pack(side="left", padx=(0, 2))
        self.combo_batch_gender = ttk.Combobox(
            ctrl_row1,
            values=["Any / Random", "Male", "Female"],
            state="readonly",
            width=12,
            font=("Segoe UI", 8),
        )
        self.combo_batch_gender.current(0)
        self.combo_batch_gender.pack(side="left", padx=(0, 8))

        tk.Label(ctrl_row1, text="Age:", font=("Segoe UI", 8, "bold"), bg=self.CLR_CARD, fg=self.CLR_TEXT_MUTED).pack(side="left", padx=(0, 2))
        self.spin_batch_min_age = ttk.Spinbox(ctrl_row1, from_=0, to=120, width=3, font=("Segoe UI", 8))
        self.spin_batch_min_age.set(18)
        self.spin_batch_min_age.pack(side="left", padx=(0, 2))
        tk.Label(ctrl_row1, text="to", font=("Segoe UI", 8), bg=self.CLR_CARD, fg=self.CLR_TEXT_MUTED).pack(side="left", padx=(0, 2))
        self.spin_batch_max_age = ttk.Spinbox(ctrl_row1, from_=0, to=120, width=3, font=("Segoe UI", 8))
        self.spin_batch_max_age.set(65)
        self.spin_batch_max_age.pack(side="left")

        # Row 2: Photo Source & Action Button
        ctrl_row2 = tk.Frame(top_ctrl, bg=self.CLR_CARD)
        ctrl_row2.pack(fill="x")

        tk.Label(ctrl_row2, text="Photo Source:", font=("Segoe UI", 8, "bold"), bg=self.CLR_CARD, fg=self.CLR_TEXT_MUTED).pack(side="left", padx=(0, 4))
        self.combo_batch_photo = ttk.Combobox(
            ctrl_row2,
            values=[p[1] for p in self.PHOTO_PROVIDERS],
            state="readonly",
            width=28,
            font=("Segoe UI", 8),
        )
        self.combo_batch_photo.current(4)  # Default: None (Skip Photos - High Speed)
        self.combo_batch_photo.pack(side="left", padx=(0, 8))

        # Circular Avatar Option (DEF-06)
        self.var_crop_circle_tab2 = tk.BooleanVar(value=False)
        self.chk_crop_circle_tab2 = ttk.Checkbutton(
            ctrl_row2,
            text="✂️ Circular Avatar (PNG)",
            variable=self.var_crop_circle_tab2,
        )
        self.chk_crop_circle_tab2.pack(side="left", padx=(0, 10))

        self.btn_run_batch = make_flat_btn(
            ctrl_row2,
            "🚀 Run Batch Seeding",
            self.on_run_batch,
            bg=self.CLR_PRIMARY,
            fg="#ffffff",
            hover_bg=self.CLR_PRIMARY_HOVER,
            font=("Segoe UI", 8, "bold"),
            padx=10,
            pady=3,
        )
        self.btn_run_batch.pack(side="left")

        # Progress bar
        self.progress_batch = ttk.Progressbar(container, orient="horizontal", mode="determinate")
        self.progress_batch.pack(fill="x", pady=(2, 4))

        # Batch Treeview Table
        table_frame = tk.Frame(container, bg=self.CLR_CARD, highlightbackground=self.CLR_BORDER, highlightthickness=1)
        table_frame.pack(fill="both", expand=True)

        columns = ("full_name", "gender", "age", "phone", "email", "city", "country", "job_title", "photo")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", selectmode="browse")

        self.tree.heading("full_name", text="Full Name")
        self.tree.heading("gender", text="Gender")
        self.tree.heading("age", text="Age")
        self.tree.heading("phone", text="Phone")
        self.tree.heading("email", text="Email")
        self.tree.heading("city", text="City")
        self.tree.heading("country", text="Country")
        self.tree.heading("job_title", text="Job Title")
        self.tree.heading("photo", text="Photo")

        self.tree.column("full_name", width=125)
        self.tree.column("gender", width=60)
        self.tree.column("age", width=40)
        self.tree.column("phone", width=110)
        self.tree.column("email", width=155)
        self.tree.column("city", width=90)
        self.tree.column("country", width=90)
        self.tree.column("job_title", width=130)
        self.tree.column("photo", width=60)

        # Alternating row tag colors
        self.tree.tag_configure("oddrow", background="#f8fafc")
        self.tree.tag_configure("evenrow", background="#ffffff")

        # Row click & double click bindings (BUG-08)
        self.tree.bind("<<TreeviewSelect>>", self._on_tree_row_select)
        self.tree.bind("<Double-1>", self._on_tree_row_double_click)

        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(table_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")

        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        # Bottom Batch Actions
        batch_actions = tk.Frame(container, bg=self.CLR_BG, pady=3)
        batch_actions.pack(fill="x")

        self.lbl_batch_summary = tk.Label(
            batch_actions,
            text="0 personas generated.",
            font=("Segoe UI", 8, "bold"),
            bg=self.CLR_BG,
            fg=self.CLR_TEXT_MUTED,
        )
        self.lbl_batch_summary.pack(side="left")

        make_flat_btn(batch_actions, "🗄 Export SQLite", self.on_export_batch_sqlite, bg="#f1f5f9", fg="#334155", hover_bg="#e2e8f0", font=("Segoe UI", 8), padx=8, pady=2).pack(side="right", padx=2)
        make_flat_btn(batch_actions, "📄 Export CSV", self.on_export_batch_csv, bg="#f1f5f9", fg="#334155", hover_bg="#e2e8f0", font=("Segoe UI", 8), padx=8, pady=2).pack(side="right", padx=2)
        make_flat_btn(batch_actions, "💾 Export JSON", self.on_export_batch_json, bg="#f1f5f9", fg="#334155", hover_bg="#e2e8f0", font=("Segoe UI", 8), padx=8, pady=2).pack(side="right", padx=2)

    # -------------------------------------------------------------
    # TAB 3: RAW JSON INSPECTOR
    # -------------------------------------------------------------
    def _setup_json_tab(self):
        container = tk.Frame(self.tab_json, bg=self.CLR_BG, padx=4, pady=4)
        container.pack(fill="both", expand=True)

        top_bar = tk.Frame(
            container,
            bg=self.CLR_CARD,
            highlightbackground=self.CLR_BORDER,
            highlightthickness=1,
            padx=8,
            pady=4,
        )
        top_bar.pack(fill="x", pady=(0, 4))

        tk.Label(
            top_bar,
            text="📋 Pydantic v2 Serialized Model (JSON Inspector)",
            font=("Segoe UI", 9, "bold"),
            bg=self.CLR_CARD,
            fg=self.CLR_TEXT_MAIN,
        ).pack(side="left")

        make_flat_btn(top_bar, "💾 Save JSON", self.on_save_persona_json, bg="#f1f5f9", fg="#334155", hover_bg="#e2e8f0", font=("Segoe UI", 8), padx=8, pady=2).pack(side="right", padx=2)
        make_flat_btn(top_bar, "📋 Copy Raw JSON", self.on_copy_full_json, bg="#f1f5f9", fg="#334155", hover_bg="#e2e8f0", font=("Segoe UI", 8), padx=8, pady=2).pack(side="right", padx=2)

        self.text_json = ScrolledText(
            container,
            wrap="none",
            font=("Consolas", 9),
            bg="#0f172a",
            fg="#f8fafc",
            insertbackground="#ffffff",
            padx=8,
            pady=8,
            bd=0,
            relief="flat",
        )
        self.text_json.pack(fill="both", expand=True)

    # -------------------------------------------------------------
    # STATUS BAR
    # -------------------------------------------------------------
    def _build_statusbar(self):
        self.statusbar = tk.Frame(self, bg="#0f172a", height=24, padx=10)
        self.statusbar.pack(fill="x", side="bottom")

        self.lbl_status = tk.Label(
            self.statusbar,
            text="● Engine Ready",
            bg="#0f172a",
            fg="#22c55e",
            font=("Segoe UI", 8, "bold"),
        )
        self.lbl_status.pack(side="left")

        self.lbl_timing = tk.Label(
            self.statusbar,
            text="Fakex Core Loaded",
            bg="#0f172a",
            fg="#94a3b8",
            font=("Segoe UI", 8),
        )
        self.lbl_timing.pack(side="right")

    # -------------------------------------------------------------
    # LOGIC & ZERO-FREEZE GENERATION HANDLERS
    # -------------------------------------------------------------
    def _get_selected_locale(self, combo: ttk.Combobox) -> str:
        idx = combo.current()
        if 0 <= idx < len(self.LOCALES):
            return self.LOCALES[idx][0]
        return "bn_BD"

    def _get_selected_photo_provider(self, combo: ttk.Combobox) -> str:
        idx = combo.current()
        if 0 <= idx < len(self.PHOTO_PROVIDERS):
            return self.PHOTO_PROVIDERS[idx][0]
        return "none"

    def on_generate_single(self, initial_fast: bool = False):
        """Threaded generation of single persona to prevent GUI freeze."""
        self.lbl_status.config(text="⏳ Generating persona...", fg="#f59e0b")
        self.btn_generate.config(state="disabled")

        locale_code = self._get_selected_locale(self.combo_locale)
        gender = self.var_gender.get()
        try:
            raw_min_age = int(self.spin_min_age.get())
            raw_max_age = int(self.spin_max_age.get())
        except ValueError:
            raw_min_age, raw_max_age = 18, 65

        # Normalization and clamping [0, 120]
        min_age = min(120, max(0, min(raw_min_age, raw_max_age)))
        max_age = min(120, max(0, max(raw_min_age, raw_max_age)))

        # Circular Avatar Setting (DEF-06)
        crop_circle = self.var_crop_circle_tab1.get() if hasattr(self, "var_crop_circle_tab1") else False

        # Instant startup: first load skips photo download for immediate 0.002s boot
        if initial_fast:
            photo_source = "none"
        else:
            photo_source = self._get_selected_photo_provider(self.combo_photo)

        target_dir = Path(self.entry_photo_dir.get()).resolve()
        ui_queue, closing = self._ui_queue, self._closing

        def post(method, *args):
            if not closing.is_set():
                ui_queue.put((method, args))

        def worker():
            try:
                start_time = time.perf_counter()
                engine = Fakex(locale=locale_code)
                persona = engine.generate_persona(
                    gender=gender,
                    age_range=(min_age, max_age),
                    photo_source=photo_source,
                    download_dir=target_dir,
                    crop_circle=crop_circle,
                )

                # Pre-process image thumbnail in WORKER THREAD to eliminate UI freeze
                pil_thumb = None
                meta_str = ""
                if persona.photo and persona.photo.local_path and persona.photo.local_path.exists() and PIL_AVAILABLE:
                    try:
                        pil_img = Image.open(persona.photo.local_path)
                        w, h = pil_img.size
                        sz_kb = persona.photo.local_path.stat().st_size / 1024.0
                        meta_str = f"HD {w}x{h} • {sz_kb:.0f} KB"
                        pil_thumb = pil_img.resize((104, 104), Image.Resampling.LANCZOS)
                    # A thumbnail decode failure must retain the existing corrupted-image placeholder.
                    except Exception:  # noqa: BLE001
                        meta_str = "Corrupted"
                        pil_thumb = None

                elapsed = time.perf_counter() - start_time
                post("_update_single_persona_ui", persona, elapsed, pil_thumb, meta_str)
            # The worker boundary routes every generation failure to GUI recovery.
            except Exception as exc:  # noqa: BLE001
                post("_handle_gui_error", str(exc), "Single Generation Failed")

        threading.Thread(target=worker, daemon=True).start()

    def _handle_gui_error(self, error_msg: str, title: str = "Operation Failed"):
        """CRIT-02: Gracefully recover GUI from worker thread exceptions."""
        self.btn_generate.config(state="normal")
        self.btn_run_batch.config(state="normal")
        self.lbl_status.config(text=f"✖ {title}: {error_msg[:45]}...", fg="#ef4444")
        self.lbl_timing.config(text="Error")
        messagebox.showerror(title, f"An error occurred during operation:\n\n{error_msg}")

    def _update_single_persona_ui(self, persona: Persona, elapsed: float, pil_thumb=None, meta_str: str = ""):
        self.current_persona = persona
        self.btn_generate.config(state="normal")
        self.lbl_status.config(text="✔ Persona generated successfully", fg="#22c55e")
        self.lbl_timing.config(text=f"Generated in {elapsed:.3f}s")

        # Identity
        self.lbl_full_name.config(text=persona.full_name)
        self.lbl_job_headline.config(text=f"{persona.bio.job_title} @ {persona.bio.company}")
        self.lbl_vitals.config(text=f"{persona.gender.upper()} • {persona.age} YRS • DOB: {persona.birthdate} • {persona.address.country}")
        self.lbl_uuid.config(text=f"UUID: {persona.id}")

        # Contact Details
        self.lbl_phone.config(text=persona.contact.phone)
        self.lbl_email.config(text=persona.contact.email)
        self.lbl_username.config(text=f"@{persona.contact.username}")

        # Address
        addr_text = f"{persona.address.street}, {persona.address.city}, {persona.address.state_or_division} {persona.address.postal_code}, {persona.address.country}"
        self.lbl_address.config(text=addr_text)

        # Bio & Skills
        self.lbl_bio_summary.config(text=persona.bio.summary)
        self.lbl_skills.config(text="Skills: " + ", ".join(persona.bio.skills))

        # Photo Box Rendering
        if pil_thumb and PIL_AVAILABLE:
            try:
                self.photo_image_tk = ImageTk.PhotoImage(pil_thumb)
                self.lbl_photo.config(image=self.photo_image_tk, text="")
                self.lbl_photo_meta.config(text=meta_str)
                self.btn_open_full_photo.config(state="normal")
            # Tk image rendering is optional; retain the text placeholder on failure.
            except Exception:  # noqa: BLE001
                self.lbl_photo.config(image="", text="👤\nLoaded")
                self.lbl_photo_meta.config(text=meta_str)
        else:
            self.lbl_photo.config(image="", text="👤\nNo Photo")
            self.lbl_photo_meta.config(text="")
            self.btn_open_full_photo.config(state="disabled")

        # Automation Path
        if persona.photo and persona.photo.local_path and persona.photo.local_path.exists():
            self.lbl_photo_path.config(text=str(persona.photo.local_path), fg="#0f172a")
        else:
            self.lbl_photo_path.config(text="No local photo downloaded.", fg="#64748b")

        # Update JSON tab
        json_str = persona.model_dump_json(indent=2)
        self.text_json.delete("1.0", tk.END)
        self.text_json.insert(tk.END, json_str)

    def _update_persona_ui(self, persona: Persona):
        """DEF-01: Update Single Persona card and JSON inspector from selected batch persona."""
        self.current_persona = persona
        pil_thumb = None
        meta_str = ""
        if persona.photo and persona.photo.local_path and persona.photo.local_path.exists() and PIL_AVAILABLE:
            try:
                pil_img = Image.open(persona.photo.local_path)
                w, h = pil_img.size
                sz_kb = persona.photo.local_path.stat().st_size / 1024.0
                meta_str = f"HD {w}x{h} • {sz_kb:.0f} KB"
                pil_thumb = pil_img.resize((104, 104), Image.Resampling.LANCZOS)
            # Selected-photo preview failures must retain the corrupted-image placeholder.
            except Exception:  # noqa: BLE001
                meta_str = "Corrupted"
                pil_thumb = None

        self._update_single_persona_ui(persona, elapsed=0.0, pil_thumb=pil_thumb, meta_str=meta_str)
        self.lbl_status.config(text="✔ Persona loaded from batch selection", fg="#22c55e")
        self.lbl_timing.config(text="Selected from Batch")

    def _open_file(self, target_path: Path | str):
        """BUG-17: Cross-platform file/directory opener supporting Windows, macOS, and Linux."""
        import os
        import platform
        import subprocess

        path_obj = Path(target_path).expanduser().resolve()
        if not path_obj.exists():
            return

        sys_name = platform.system()
        try:
            if sys_name == "Windows":
                os.startfile(str(path_obj))
            elif sys_name == "Darwin":
                subprocess.run(["open", str(path_obj)], check=False)
            else:
                subprocess.run(["xdg-open", str(path_obj)], check=False)
        # OS launch failures must still try the existing browser fallback.
        except Exception:  # noqa: BLE001
            try:
                import webbrowser
                webbrowser.open(path_obj.as_uri())
            # An unavailable fallback viewer must not crash the GUI.
            except Exception:  # noqa: BLE001, S110
                pass

    def _open_hd_photo(self):
        """Open downloaded HD image in default OS photo viewer."""
        if self.current_persona and self.current_persona.photo and self.current_persona.photo.local_path:
            self._open_file(self.current_persona.photo.local_path)

    def _open_photos_folder(self):
        """Open local downloads photo folder in file explorer."""
        self._open_file(self.photo_dir)

    def on_run_batch(self):
        """Run batch persona generation in background."""
        try:
            count = int(self.spin_batch_count.get())
        except ValueError:
            count = 10

        locale_code = self._get_selected_locale(self.combo_batch_locale)
        photo_source = self._get_selected_photo_provider(self.combo_batch_photo)

        # BUG-07: Extract gender filter and age range
        g_raw = self.combo_batch_gender.get().lower()
        if "female" in g_raw:
            gender = "female"
        elif "male" in g_raw:
            gender = "male"
        else:
            gender = "random"

        try:
            raw_min_age = int(self.spin_batch_min_age.get())
            raw_max_age = int(self.spin_batch_max_age.get())
        except ValueError:
            raw_min_age, raw_max_age = 18, 65

        # DEF-10: Auto-swap inverted age ranges and clamp to valid [0, 120] range
        min_age = min(120, max(0, min(raw_min_age, raw_max_age)))
        max_age = min(120, max(0, max(raw_min_age, raw_max_age)))

        # Circular Avatar Setting (DEF-06)
        crop_circle = self.var_crop_circle_tab2.get() if hasattr(self, "var_crop_circle_tab2") else False

        self.btn_run_batch.config(state="disabled")
        self.progress_batch.config(value=0, maximum=count)
        self.lbl_status.config(text=f"⏳ Seeding {count} personas...", fg="#f59e0b")
        photo_dir = self.photo_dir
        ui_queue, closing = self._ui_queue, self._closing

        def post(method, *args):
            if not closing.is_set():
                ui_queue.put((method, args))

        def worker():
            try:
                start_time = time.perf_counter()
                if photo_source != "none":
                    afx = AsyncFakex(locale=locale_code)
                    batch = []
                    # DEF-09: Process in sub-batches to provide live progress bar feedback
                    chunk_size = 10 if count >= 20 else max(1, count // 5)
                    for start_idx in range(0, count, chunk_size):
                        if closing.is_set():
                            return
                        sub_count = min(chunk_size, count - start_idx)
                        sub_batch = asyncio.run(
                            afx.generate_batch(
                                count=sub_count,
                                gender=gender,
                                age_range=(min_age, max_age),
                                photo_source=photo_source,
                                download_dir=photo_dir,
                                crop_circle=crop_circle,
                            )
                        )
                        batch.extend(sub_batch)
                        curr_progress = len(batch)
                        post("_update_batch_progress", curr_progress, count)
                else:
                    engine = Fakex(locale=locale_code)
                    batch = []
                    update_step = max(1, count // 50)
                    for i, p in enumerate(
                        engine.stream_personas(
                            count=count,
                            gender=gender,
                            age_range=(min_age, max_age),
                            photo_source="none",
                            download_dir=photo_dir,
                            crop_circle=crop_circle,
                        ),
                        1,
                    ):
                        if closing.is_set():
                            return
                        batch.append(p)
                        if i % update_step == 0 or i == count:
                            post("_update_batch_progress", i)

                elapsed = time.perf_counter() - start_time
                post("_update_batch_ui", batch, elapsed)
            # The batch worker boundary routes every failure to GUI recovery.
            except Exception as exc:  # noqa: BLE001
                post("_handle_gui_error", str(exc), "Batch Generation Failed")

        threading.Thread(target=worker, daemon=True).start()

    def _update_batch_progress(self, current: int, total: int | None = None):
        self.progress_batch.config(value=current)
        if total is not None:
            self.lbl_status.config(text=f"⏳ Seeded {current}/{total} personas & photos...", fg="#f59e0b")

    def _update_batch_ui(self, personas: list[Persona], elapsed: float):
        self.batch_personas = personas
        self.btn_run_batch.config(state="normal")
        self.lbl_status.config(text=f"✔ Batch of {len(personas)} personas completed", fg="#22c55e")
        self.lbl_timing.config(text=f"Batch generated in {elapsed:.3f}s")
        self.lbl_batch_summary.config(text=f"{len(personas)} personas ready for export.")

        # Clear existing rows
        for row in self.tree.get_children():
            self.tree.delete(row)

        # Insert new rows with alternating zebra striping
        for idx, p in enumerate(personas):
            tag = "evenrow" if idx % 2 == 0 else "oddrow"
            photo_status = "✔ Photo" if (p.photo and p.photo.local_path) else "—"
            self.tree.insert(
                "",
                "end",
                tags=(tag,),
                values=(
                    p.full_name,
                    p.gender,
                    p.age,
                    p.contact.phone,
                    p.contact.email,
                    p.address.city,
                    p.address.country,
                    p.bio.job_title,
                    photo_status,
                ),
            )

        # BUG-09: Live update Raw JSON Inspector with entire batch JSON
        if personas:
            try:
                import json
                batch_data = [p.model_dump(mode="json") for p in personas]
                batch_json_str = json.dumps(batch_data, indent=2, ensure_ascii=False)
                self.text_json.delete("1.0", tk.END)
                self.text_json.insert(tk.END, batch_json_str)
            # Optional batch JSON display must not invalidate the generated batch.
            except Exception:  # noqa: BLE001, S110
                pass

    def _on_tree_row_select(self, event=None):
        """BUG-08: Synchronize selected batch persona with single view and JSON inspector."""
        selection = self.tree.selection()
        if not selection or not self.batch_personas:
            return
        item_id = selection[0]
        try:
            idx = self.tree.index(item_id)
            if 0 <= idx < len(self.batch_personas):
                persona = self.batch_personas[idx]
                self.current_persona = persona
                self._update_persona_ui(persona)
                # Show individual JSON in Tab 3
                json_str = persona.model_dump_json(indent=2)
                self.text_json.delete("1.0", tk.END)
                self.text_json.insert(tk.END, json_str)
        # Stale or invalid tree selections must not crash the event callback.
        except Exception:  # noqa: BLE001, S110
            pass

    def _on_tree_row_double_click(self, event=None):
        """BUG-08: Double-click row opens photo or switches to Single Persona Studio tab."""
        selection = self.tree.selection()
        if not selection or not self.batch_personas:
            return
        item_id = selection[0]
        try:
            idx = self.tree.index(item_id)
            if 0 <= idx < len(self.batch_personas):
                persona = self.batch_personas[idx]
                self.current_persona = persona
                self._update_persona_ui(persona)
                if persona.photo and persona.photo.local_path and persona.photo.local_path.exists():
                    self._open_file(persona.photo.local_path)
                else:
                    self.notebook.select(0)
        # Optional double-click navigation must not crash the event callback.
        except Exception:  # noqa: BLE001, S110
            pass

    # -------------------------------------------------------------
    # HELPER ACTIONS & CLIPBOARD
    # -------------------------------------------------------------
    def _copy_text(self, text: str):
        self.clipboard_clear()
        self.clipboard_append(text)
        self.lbl_status.config(text=f"✔ Copied: {text[:35]}...", fg="#22c55e")

    def _copy_photo_path(self):
        if self.current_persona and self.current_persona.photo and self.current_persona.photo.local_path:
            path_str = str(self.current_persona.photo.local_path)
            self._copy_text(path_str)
        else:
            messagebox.showinfo("Photo Path", "No local photo has been downloaded for this persona.")

    def on_copy_full_json(self):
        if not self.current_persona:
            messagebox.showwarning("No Persona", "No persona generated yet. Please generate a persona first.")
            return
        self._copy_text(self.current_persona.model_dump_json(indent=2))

    def on_save_persona_json(self):
        if not self.current_persona:
            messagebox.showwarning("No Persona", "No persona generated yet. Please generate a persona first.")
            return
        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json")],
            initialfile=f"persona_{self.current_persona.id[:8]}.json",
        )
        if file_path:
            export_json([self.current_persona], file_path)
            messagebox.showinfo("Export Successful", f"Saved persona to:\n{file_path}")

    def on_save_persona_csv(self):
        if not self.current_persona:
            messagebox.showwarning("No Persona", "No persona generated yet. Please generate a persona first.")
            return
        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            initialfile=f"persona_{self.current_persona.id[:8]}.csv",
        )
        if file_path:
            export_csv([self.current_persona], file_path)
            messagebox.showinfo("Export Successful", f"Saved persona to:\n{file_path}")

    def on_save_persona_sqlite(self):
        """BUG-13: Export current single persona directly into SQLite database."""
        if not self.current_persona:
            messagebox.showwarning("No Persona", "No persona generated yet. Please generate a persona first.")
            return
        file_path = filedialog.asksaveasfilename(
            defaultextension=".sqlite",
            filetypes=[("SQLite Database", "*.sqlite;*.db"), ("All Files", "*.*")],
            initialfile=f"persona_{self.current_persona.id[:8]}.sqlite",
        )
        if file_path:
            export_sqlite([self.current_persona], file_path)
            messagebox.showinfo("Export Successful", f"Saved persona to SQLite:\n{file_path}")

    def on_export_batch_csv(self):
        if not self.batch_personas:
            messagebox.showwarning("Batch Export", "No batch data generated yet. Run batch seeding first.")
            return
        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            initialfile=f"fakex_batch_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        )
        if file_path:
            export_csv(self.batch_personas, file_path)
            messagebox.showinfo("Export Successful", f"Exported {len(self.batch_personas)} personas to:\n{file_path}")

    def on_export_batch_sqlite(self):
        """BUG-13: Export entire batch of generated personas into SQLite database."""
        if not self.batch_personas:
            messagebox.showwarning("Batch Export", "No batch data generated yet. Run batch seeding first.")
            return
        file_path = filedialog.asksaveasfilename(
            defaultextension=".sqlite",
            filetypes=[("SQLite Database", "*.sqlite;*.db"), ("All Files", "*.*")],
            initialfile=f"fakex_batch_{datetime.now().strftime('%Y%m%d_%H%M%S')}.sqlite",
        )
        if file_path:
            export_sqlite(self.batch_personas, file_path)
            messagebox.showinfo("Export Successful", f"Exported {len(self.batch_personas)} personas to SQLite:\n{file_path}")

    def on_export_batch_json(self):
        if not self.batch_personas:
            messagebox.showwarning("Batch Export", "No batch data generated yet. Run batch seeding first.")
            return
        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json")],
            initialfile=f"fakex_batch_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
        )
        if file_path:
            export_json(self.batch_personas, file_path)
            messagebox.showinfo("Export Successful", f"Exported {len(self.batch_personas)} personas to:\n{file_path}")

    def _browse_photo_dir(self):
        selected_dir = filedialog.askdirectory(initialdir=str(self.photo_dir))
        if selected_dir:
            self.photo_dir = Path(selected_dir)
            self.entry_photo_dir.delete(0, tk.END)
            self.entry_photo_dir.insert(0, str(self.photo_dir))


def main():
    """Application launcher."""
    app = FakexStudioApp()
    app.mainloop()


if __name__ == "__main__":
    main()
