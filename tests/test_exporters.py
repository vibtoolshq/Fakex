"""Tests for file exporters (JSON, CSV, and SQLite)."""

import sqlite3
from pathlib import Path

from typer.testing import CliRunner

from fakex.cli.app import app
from fakex.engine import Fakex
from fakex.exporters import export_csv, export_json, export_sqlite


def test_sqlite_export_basic(tmp_path: Path):
    """Verify export_sqlite creates a valid SQLite database with indexed tables."""
    fx = Fakex(locale="en_US", seed=42)
    personas = fx.generate_batch(count=5)

    db_path = tmp_path / "test_personas.db"
    result_path = export_sqlite(personas, db_path)

    assert result_path.exists()
    assert result_path == db_path.resolve()

    # Query and assert table contents
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()

        # Check count
        cursor.execute("SELECT COUNT(*) FROM personas")
        count = cursor.fetchone()[0]
        assert count == 5

        # Check column integrity on first record
        cursor.execute("SELECT id, full_name, email, country, job_title FROM personas LIMIT 1")
        row = cursor.fetchone()
        assert row is not None
        assert len(row[0]) > 0  # id (uuid)
        assert "@" in row[2]  # email
        assert len(row[3]) > 0  # country

        # Check indexes
        cursor.execute("SELECT name FROM sqlite_master WHERE type='index'")
        indices = [r[0] for r in cursor.fetchall()]
        assert "idx_personas_email" in indices
        assert "idx_personas_country" in indices


def test_sqlite_export_append_mode(tmp_path: Path):
    """Verify if_exists='append' adds records to an existing SQLite table."""
    fx = Fakex(locale="en_US", seed=10)
    batch1 = fx.generate_batch(count=3)
    batch2 = fx.generate_batch(count=2)

    db_path = tmp_path / "append_test.sqlite"
    export_sqlite(batch1, db_path, if_exists="replace")
    export_sqlite(batch2, db_path, if_exists="append")

    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM personas")
        total = cursor.fetchone()[0]
        assert total == 5


def test_cli_sqlite_export(tmp_path: Path):
    """Verify CLI detects .db and .sqlite extensions and seeds the database directly."""
    runner = CliRunner()
    db_file = tmp_path / "cli_output.sqlite"

    res = runner.invoke(app, ["generate", "-c", "3", "-o", str(db_file), "--no-preview"])
    assert res.exit_code == 0
    assert "SQLite Database Seeded" in res.output
    assert db_file.exists()

    with sqlite3.connect(db_file) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM personas")
        assert cursor.fetchone()[0] == 3


def test_json_and_csv_exporters(tmp_path: Path):
    """Verify JSON and CSV exporters function cleanly alongside SQLite."""
    fx = Fakex(locale="en_US", seed=99)
    personas = fx.generate_batch(count=2)

    json_path = export_json(personas, tmp_path / "out.json")
    assert json_path.exists()
    assert json_path.stat().st_size > 0

    csv_path = export_csv(personas, tmp_path / "out.csv")
    assert csv_path.exists()
    assert csv_path.stat().st_size > 0


def test_sqlite_hyphenated_table_and_summary(tmp_path: Path):
    """Verify BUG-01 (hyphenated table name) and BUG-02 (summary field persistence in SQLite)."""
    fx = Fakex(locale="en_US", seed=123)
    personas = fx.generate_batch(count=3)

    db_path = tmp_path / "hyphen_table.db"
    export_sqlite(personas, db_path, table_name="user-accounts")
    assert db_path.exists()

    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*), summary FROM "user-accounts"')
        count, summary = cursor.fetchone()
        assert count == 3
        assert len(summary) > 0
        assert summary == personas[0].bio.summary


def test_csv_summary_field_persisted(tmp_path: Path):
    """Verify BUG-02 (summary field persistence in CSV exports)."""
    import csv

    fx = Fakex(locale="en_US", seed=456)
    personas = fx.generate_batch(count=2)

    csv_path = tmp_path / "summary_test.csv"
    export_csv(personas, csv_path)

    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        assert "summary" in reader.fieldnames
        first_row = next(reader)
        assert first_row["summary"] == personas[0].bio.summary


def test_single_persona_export(tmp_path: Path):
    """Verify DEF-02: Exporters accept single Persona instances without tuple iteration crashes."""
    fx = Fakex(locale="en_US", seed=888)
    persona = fx.generate_persona()

    # JSON single export
    json_path = tmp_path / "single.json"
    res_json = export_json(persona, json_path)
    assert res_json.exists()
    import json

    with open(res_json, "r", encoding="utf-8") as f:
        data = json.load(f)
        assert isinstance(data, list)
        assert len(data) == 1
        assert data[0]["id"] == persona.id

    # CSV single export
    csv_path = tmp_path / "single.csv"
    res_csv = export_csv(persona, csv_path)
    assert res_csv.exists()
    import csv

    with open(res_csv, "r", encoding="utf-8") as f:
        reader = list(csv.DictReader(f))
        assert len(reader) == 1
        assert reader[0]["id"] == persona.id

    # SQLite single export
    db_path = tmp_path / "single.db"
    res_db = export_sqlite(persona, db_path)
    assert res_db.exists()

    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*), id, full_name FROM personas")
        count, pid, full_name = cursor.fetchone()
        assert count == 1
        assert pid == persona.id
        assert full_name == persona.full_name
