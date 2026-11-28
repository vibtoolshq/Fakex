"""Exhaustive edge-case and boundary verification suite for Fakex.

Tests all 11 forensic audit fixes and boundary conditions:
- CRIT-01: Non-ASCII Bengali script name fallback
- CRIT-02: GUI thread exception recovery & button restoration
- CRIT-03: Inverted and out-of-bound age ranges
- HIGH-01 / HIGH-02: Async concurrency chunking and batch generation
- HIGH-03: Invalid locale graceful fallback
- MED-01: Deterministic cross-process crc32 seed hashing
- MED-02: True magic-byte image extension detection
- MED-03: Safe gender=None and case normalization
- MED-04: User home tilde (~) path expansion
- CLI Boundary Guards: count <= 0, directory output path
"""

import os
import subprocess
import sys
import zlib
from pathlib import Path

import pytest
from faker import Faker
from typer.testing import CliRunner

from fakex.async_engine import AsyncFakex
from fakex.cli.app import app
from fakex.engine import Fakex
from fakex.locales.bd import BangladeshLocaleProvider
from fakex.photos.fetcher import PhotoFetcher, detect_image_extension
from fakex.photos.providers import PhotoProvider


def test_crit_01_bengali_script_email_fallback():
    """Verify that pure Bengali script names produce valid, RFC-compliant emails."""
    faker = Faker("bn_BD")
    provider = BangladeshLocaleProvider("bn_BD", faker)

    # Pure Bengali characters
    contact = provider.generate_contact("তানভীর", "আহমেদ")
    assert not contact.email.startswith("."), f"Email cannot start with a dot: {contact.email}"
    assert "@" in contact.email
    assert "user.person" in contact.email or "user_" in contact.username

    # Symbols only
    contact_symbols = provider.generate_contact("---", "@@@")
    assert not contact_symbols.email.startswith(".")
    assert "@" in contact_symbols.email


def test_crit_03_inverted_and_boundary_age_ranges():
    """Verify inverted and out-of-band age ranges are normalized and clamped to [0, 120]."""
    fx = Fakex(seed=42)

    # Inverted range (80, 20)
    p1 = fx.generate_persona(age_range=(80, 20))
    assert 20 <= p1.age <= 80

    # Negative lower bound (-15, 50) -> clamped to 0
    p2 = fx.generate_persona(age_range=(-15, 50))
    assert 0 <= p2.age <= 50

    # Upper bound over 120 (40, 200) -> clamped to 120
    p3 = fx.generate_persona(age_range=(40, 200))
    assert 40 <= p3.age <= 120


def test_high_03_invalid_locale_fallback():
    """Verify that nonexistent locale strings gracefully fall back to en_US."""
    # Synchronous engine
    fx = Fakex(locale="invalid_locale_xyz_12345")
    assert fx.locale == "en_US"
    p = fx.generate_persona()
    assert p.full_name is not None
    assert "@" in p.contact.email

    # Asynchronous engine
    afx = AsyncFakex(locale="non_existent_code_999")
    assert afx.locale == "en_US"


def test_med_01_deterministic_photo_seed_crc32():
    """Verify photo candidate URL uses process-independent zlib.crc32 indexing."""
    seed_str = "fakex_deterministic_seed_xyz"
    expected_idx = zlib.crc32(seed_str.encode("utf-8")) % len(PhotoProvider.MALE_PORTRAITS)
    expected_portrait_id = PhotoProvider.MALE_PORTRAITS[expected_idx]

    urls = PhotoProvider.get_candidate_urls("real", gender="male", seed=seed_str)
    assert expected_portrait_id in urls[0], f"Expected portrait {expected_portrait_id} in {urls[0]}"


def test_med_02_magic_byte_extension_detection():
    """Verify detect_image_extension returns accurate extensions from raw payload bytes."""
    # JPEG
    assert detect_image_extension(b"\xff\xd8\xff\xe0" + b"\x00" * 200) == "jpg"
    # PNG
    assert detect_image_extension(b"\x89PNG\r\n\x1a\n" + b"\x00" * 200) == "png"
    # WebP
    assert detect_image_extension(b"RIFF\x00\x00\x00\x00WEBP" + b"\x00" * 200) == "webp"
    # GIF
    assert detect_image_extension(b"GIF89a" + b"\x00" * 200) == "gif"
    # Fallback
    assert detect_image_extension(b"\x00" * 250) == "jpg"


def test_med_03_gender_none_and_case_normalization():
    """Verify gender=None and mixed case strings are accepted safely."""
    fx = Fakex(seed=101)

    # gender=None
    p_none = fx.generate_persona(gender=None)
    assert p_none.gender in ("male", "female")

    # gender="FEMALE"
    p_upper = fx.generate_persona(gender="FEMALE")
    assert p_upper.gender == "female"

    # gender with whitespace "  male  "
    p_space = fx.generate_persona(gender="  MALE  ")
    assert p_space.gender == "male"


def test_med_04_tilde_expansion_in_photo_fetcher():
    """Verify tilde (~) expands to the user's home directory."""
    fetcher = PhotoFetcher(download_dir="~/fakex_unit_test_dir_phase5")
    expected_home = str(Path.home())
    assert str(fetcher.download_dir).startswith(expected_home)

    # Clean up created directory
    try:
        fetcher.download_dir.rmdir()
    # Best-effort cleanup only; the original assertion already ran.
    except Exception:  # noqa: BLE001, S110
        pass


@pytest.mark.asyncio
async def test_high_02_async_chunked_batch_generation():
    """Verify AsyncFakex handles high-volume generation exceeding standard chunk sizes."""
    afx = AsyncFakex(locale="en_US", seed=202)
    # 105 personas exceeds the chunk_size of 50
    personas = await afx.generate_batch(count=105, photo_source="none")
    assert len(personas) == 105
    assert all(p.id is not None for p in personas)


def test_phase_04_cli_boundary_checks():
    """Verify CLI input sanitization rejects non-positive counts and directory outputs."""
    runner = CliRunner()

    # Negative count
    res_neg = runner.invoke(app, ["generate", "-c", "-5"])
    assert res_neg.exit_code == 1
    assert "Error: --count must be at least 1" in res_neg.output

    # Zero count
    res_zero = runner.invoke(app, ["generate", "-c", "0"])
    assert res_zero.exit_code == 1
    assert "Error: --count must be at least 1" in res_zero.output

    # Directory as output path
    res_dir = runner.invoke(app, ["generate", "-c", "1", "-o", "."])
    assert res_dir.exit_code == 1
    assert "is an existing directory" in res_dir.output


def test_crit_02_gui_error_recovery_helper(monkeypatch):
    """Verify FakexStudioApp._handle_gui_error re-enables buttons and reports error."""
    import tkinter.messagebox as mb

    from fakex.gui import FakexStudioApp

    app_instance = FakexStudioApp()
    app_instance.withdraw()

    try:
        # Simulate disabled state during worker operation
        app_instance.btn_generate.config(state="disabled")
        app_instance.btn_run_batch.config(state="disabled")
        assert str(app_instance.btn_generate["state"]) == "disabled"
        assert str(app_instance.btn_run_batch["state"]) == "disabled"

        # Mock showerror to prevent modal dialog popup in test
        called_errors = []
        monkeypatch.setattr(mb, "showerror", lambda title, msg: called_errors.append((title, msg)))

        # Invoke error handler
        app_instance._handle_gui_error("Simulated worker exception", "Unit Test Error")

        # Assert recovery
        assert str(app_instance.btn_generate["state"]) == "normal"
        assert str(app_instance.btn_run_batch["state"]) == "normal"
        assert len(called_errors) == 1
        assert "Simulated worker exception" in called_errors[0][1]

    finally:
        app_instance.destroy()


def test_cli_version_and_help_flags():
    """Verify BUG-15 & BUG-16: CLI top-level --version, -v, -h aliases and SQLite help text."""
    from fakex import __version__

    runner = CliRunner()

    # Test top-level --version
    res_ver = runner.invoke(app, ["--version"])
    assert res_ver.exit_code == 0
    assert __version__ in res_ver.output

    # Test top-level -v
    res_v = runner.invoke(app, ["-v"])
    assert res_v.exit_code == 0
    assert __version__ in res_v.output

    # Test top-level -h
    res_h = runner.invoke(app, ["-h"])
    assert res_h.exit_code == 0
    assert "The Ultimate Mock Persona" in res_h.output

    # Test generate -h includes .sqlite/.db documentation
    res_gen_h = runner.invoke(app, ["generate", "-h"])
    assert res_gen_h.exit_code == 0
    assert ".sqlite/.db" in res_gen_h.output


def test_gui_cross_platform_opener(tmp_path: Path):
    """Verify BUG-17: _open_file executes cleanly without throwing uncaught exceptions."""
    from fakex.gui import FakexStudioApp

    app_instance = FakexStudioApp()
    app_instance.withdraw()

    test_file = tmp_path / "dummy.txt"
    test_file.write_text("test")

    # Call _open_file - should not crash regardless of OS platform
    try:
        app_instance._open_file(test_file)
    # Any exception from the opener must fail the regression test.
    except Exception as exc:  # noqa: BLE001
        pytest.fail(f"_open_file crashed unexpectedly on host platform: {exc}")
    finally:
        app_instance.destroy()


def test_gui_update_persona_ui_and_tree_sync():
    """Verify DEF-01: FakexStudioApp._update_persona_ui synchronizes card and JSON inspector."""
    from fakex.gui import FakexStudioApp

    app_instance = FakexStudioApp()
    app_instance.withdraw()

    try:
        fx = Fakex(locale="en_US", seed=123)
        persona = fx.generate_persona()

        # Call _update_persona_ui
        app_instance._update_persona_ui(persona)

        assert app_instance.current_persona == persona
        assert app_instance.lbl_full_name["text"] == persona.full_name
        assert persona.bio.job_title in app_instance.lbl_job_headline["text"]
        assert persona.contact.email in app_instance.lbl_email["text"]
        assert persona.id in app_instance.text_json.get("1.0", "end")

        # Verify batch row click handling does not crash
        app_instance.batch_personas = [persona]
        item_id = app_instance.tree.insert("", "end", values=("1", persona.full_name, "M", "30", "US", "Eng"))
        app_instance.tree.selection_set(item_id)
        app_instance._on_tree_row_select()
        assert app_instance.current_persona == persona
    finally:
        app_instance.destroy()


def test_gui_crop_circle_controls_exist():
    """Verify DEF-06: Tab 1 and Tab 2 contain circular avatar crop checkbuttons."""
    from fakex.gui import FakexStudioApp

    app_instance = FakexStudioApp()
    app_instance.withdraw()

    try:
        assert hasattr(app_instance, "var_crop_circle_tab1")
        assert hasattr(app_instance, "chk_crop_circle_tab1")
        assert app_instance.var_crop_circle_tab1.get() is False

        assert hasattr(app_instance, "var_crop_circle_tab2")
        assert hasattr(app_instance, "chk_crop_circle_tab2")
        assert app_instance.var_crop_circle_tab2.get() is False
    finally:
        app_instance.destroy()


def test_gui_quick_export_warning_when_no_persona(monkeypatch):
    """Verify DEF-07: Warning dialog is surfaced when quick export is invoked with no persona."""
    import tkinter.messagebox as mb

    from fakex.gui import FakexStudioApp

    app_instance = FakexStudioApp()
    app_instance.withdraw()

    warnings = []
    monkeypatch.setattr(mb, "showwarning", lambda title, msg: warnings.append((title, msg)))

    try:
        app_instance.current_persona = None

        app_instance.on_copy_full_json()
        assert len(warnings) == 1
        assert warnings[-1][0] == "No Persona"

        app_instance.on_save_persona_json()
        assert len(warnings) == 2
        assert warnings[-1][0] == "No Persona"

        app_instance.on_save_persona_csv()
        assert len(warnings) == 3
        assert warnings[-1][0] == "No Persona"

        app_instance.on_save_persona_sqlite()
        assert len(warnings) == 4
        assert warnings[-1][0] == "No Persona"
    finally:
        app_instance.destroy()


def test_cli_crop_circle_flag_invocation():
    """Verify DEF-08: CLI executes --crop-circle passing directly to engine without redundant loops."""
    runner = CliRunner()
    res = runner.invoke(app, ["generate", "-c", "2", "--crop-circle", "--no-preview"])
    assert res.exit_code == 0
    assert "Successfully generated 2 persona(s)" in res.output


def test_pyproject_clean_packaging_dependencies():
    """Verify DEF-12: pyproject.toml does not declare unused mimesis dependency."""
    pyproject_file = Path("pyproject.toml")
    assert pyproject_file.exists()
    content = pyproject_file.read_text(encoding="utf-8")
    assert "mimesis" not in content


@pytest.mark.parametrize("encoding", ["cp1252", "utf-8"])
def test_real_cli_output_encoding(encoding: str, tmp_path: Path):
    """Exercise real CLI processes with strict legacy and Unicode output pipes."""
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = f"{encoding}:strict"
    env["PYTHONUTF8"] = "0"
    env["PYTHONLEGACYWINDOWSSTDIO"] = "1"

    version = subprocess.run(
        [sys.executable, "-m", "fakex", "version"],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        check=False,
        timeout=30,
    )
    assert version.returncode == 0, version.stderr
    version_output = version.stdout.decode(encoding)
    assert "Fakex" in version_output
    assert "0.2.1" in version_output

    generated = subprocess.run(
        [sys.executable, "-m", "fakex", "generate", "-c", "1", "--no-preview", "--seed", "42"],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        check=False,
        timeout=30,
    )
    assert generated.returncode == 0, generated.stderr
    generated_output = generated.stdout.decode(encoding)
    assert "Successfully generated 1 persona(s)." in generated_output
    assert b"UnicodeEncodeError" not in version.stderr + generated.stderr

    if encoding == "utf-8":
        assert "🎭⚡" in version_output
        assert "✔" in generated_output
    else:
        assert r"\U0001f3ad\u26a1" in version_output
        assert r"\u2714" in generated_output
