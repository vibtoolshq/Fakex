"""SQLite database exporter for persona records."""

import hashlib
import sqlite3
from collections.abc import Sequence
from pathlib import Path

from fakex.models import Persona


def export_sqlite(
    personas: Persona | Sequence[Persona],
    file_path: str | Path,
    table_name: str = "personas",
    if_exists: str = "replace",
) -> Path:
    """Export sequence or single persona directly into a SQLite database file.

    Args:
        personas: Sequence or single Persona model object to seed.
        file_path: Destination path for the .db / .sqlite database file.
        table_name: Target SQLite table name (defaults to 'personas').
        if_exists: Action if table exists ('replace' or 'append').

    Returns:
        Path: Absolute resolved path to the seeded SQLite database.
    """
    if not table_name or "\x00" in table_name:
        raise ValueError("SQLite table name must be nonempty and contain no NUL")
    if if_exists not in ("replace", "append"):
        raise ValueError("if_exists must be 'replace' or 'append'")
    quoted_table = '"' + table_name.replace('"', '""') + '"'

    path = Path(file_path).resolve()
    path.parent.mkdir(parents=True, exist_ok=True)

    if isinstance(personas, Persona):
        personas = [personas]

    conn = sqlite3.connect(path)
    try:
        cursor = conn.cursor()
        cursor.execute("BEGIN IMMEDIATE")

        if if_exists == "replace":
            cursor.execute(f'DROP TABLE IF EXISTS {quoted_table}')

        create_table_sql = f"""
        CREATE TABLE IF NOT EXISTS {quoted_table} (
            id TEXT PRIMARY KEY,
            full_name TEXT NOT NULL,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            gender TEXT NOT NULL,
            birthdate TEXT NOT NULL,
            age INTEGER NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            username TEXT NOT NULL,
            street TEXT NOT NULL,
            city TEXT NOT NULL,
            state_or_division TEXT NOT NULL,
            postal_code TEXT NOT NULL,
            country TEXT NOT NULL,
            full_address TEXT NOT NULL,
            job_title TEXT NOT NULL,
            company TEXT NOT NULL,
            industry TEXT NOT NULL,
            skills TEXT NOT NULL,
            summary TEXT NOT NULL,
            photo_provider TEXT,
            photo_url TEXT,
            photo_local_path TEXT
        )
        """
        cursor.execute(create_table_sql)
        clean_idx = "".join(c if c.isalnum() else "_" for c in table_name)
        if clean_idx != table_name:
            clean_idx += "_" + hashlib.sha256(table_name.encode("utf-8")).hexdigest()[:16]
        cursor.execute(f'CREATE INDEX IF NOT EXISTS "idx_{clean_idx}_email" ON {quoted_table}(email)')
        cursor.execute(f'CREATE INDEX IF NOT EXISTS "idx_{clean_idx}_country" ON {quoted_table}(country)')

        insert_sql = f"""
        INSERT OR REPLACE INTO {quoted_table} (
            id, full_name, first_name, last_name, gender,
            birthdate, age, email, phone, username,
            street, city, state_or_division, postal_code, country,
            full_address, job_title, company, industry, skills, summary,
            photo_provider, photo_url, photo_local_path
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        records = [
            (
                p.id,
                p.full_name,
                p.first_name,
                p.last_name,
                p.gender,
                str(p.birthdate),
                p.age,
                p.contact.email,
                p.contact.phone,
                p.contact.username,
                p.address.street,
                p.address.city,
                p.address.state_or_division,
                p.address.postal_code,
                p.address.country,
                p.address.full_address,
                p.bio.job_title,
                p.bio.company,
                p.bio.industry,
                ", ".join(p.bio.skills),
                p.bio.summary,
                p.photo.provider if p.photo else "",
                p.photo.url if p.photo else "",
                str(p.photo.local_path) if p.photo and p.photo.local_path else "",
            )
            for p in personas
        ]

        cursor.executemany(insert_sql, records)
        conn.commit()
    except BaseException:
        conn.rollback()
        raise
    finally:
        conn.close()

    return path
