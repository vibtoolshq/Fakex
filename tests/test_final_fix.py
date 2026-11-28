"""Consolidated FINAL-FIX-01 boundary regressions."""

import asyncio
import random
import sqlite3
from io import BytesIO

import httpx
import pytest
from PIL import Image

from fakex.async_engine import AsyncFakex
from fakex.engine import Fakex
from fakex.exporters.sqlite_exporter import export_sqlite
from fakex.photos import fetcher as photo_fetcher
from fakex.photos.fetcher import PhotoFetcher
from fakex.photos.providers import PhotoProvider


@pytest.mark.parametrize(("bounds", "expected"), [((-10, -2), 0), ((130, 150), 120), ((150, 130), 120), ((-1, -120), 0)])
@pytest.mark.asyncio
async def test_saturated_age_bounds(bounds, expected):
    assert Fakex(seed=1).generate_persona(age_range=bounds).age == expected
    assert (await AsyncFakex(seed=1).generate_persona(age_range=bounds)).age == expected


def test_sqlite_quoted_name_and_rollback(tmp_path):
    db = tmp_path / "safe.db"
    old = Fakex(seed=1).generate_persona()
    name = 'quoted"table'
    export_sqlite(old, db, table_name=name)
    bad = Fakex(seed=2).generate_persona().model_copy(update={"full_name": None})
    with pytest.raises(sqlite3.IntegrityError):
        export_sqlite(bad, db, table_name=name)
    conn = sqlite3.connect(db)
    try:
        assert conn.execute('SELECT id FROM "quoted""table"').fetchall() == [(old.id,)]
    finally:
        conn.close()
    with pytest.raises(ValueError):
        export_sqlite(old, db, if_exists="invalid")


def test_sqlite_colliding_index_names(tmp_path):
    db = tmp_path / "indices.db"
    person = Fakex(seed=1).generate_persona()
    for name in ("a-b", "a_b"):
        export_sqlite(person, db, table_name=name)
    conn = sqlite3.connect(db)
    try:
        for name in ("a-b", "a_b"):
            assert len(conn.execute("SELECT name FROM sqlite_master WHERE type='index' AND tbl_name=? AND sql IS NOT NULL", (name,)).fetchall()) == 2
    finally:
        conn.close()


def test_seed_scope_and_locale_region():
    before = random.getstate()
    first = Fakex(locale="en_NZ", seed=7).generate_persona()
    second = Fakex(locale="en_NZ", seed=7).generate_persona()
    assert first.address.country == "New Zealand"
    assert first.model_dump(exclude={"id"}) == second.model_dump(exclude={"id"})
    assert first.id != second.id
    assert random.getstate() == before


def _image_bytes():
    buffer = BytesIO()
    Image.new("RGB", (100, 100), "blue").save(buffer, "JPEG")
    return buffer.getvalue()


@pytest.mark.asyncio
async def test_photo_stream_limit_and_fallback(tmp_path, monkeypatch):
    image = _image_bytes()
    monkeypatch.setattr(photo_fetcher, "MAX_PHOTO_BYTES", 4096)
    urls = ["https://example.test/oversize", "https://example.test/corrupt", "https://example.test/good"]
    monkeypatch.setattr(PhotoProvider, "get_candidate_urls", lambda *a, **k: urls)
    seen = []

    def handle(request):
        seen.append(request.url.path)
        if request.url.path == "/oversize":
            return httpx.Response(200, content=b"x" * 5000)
        if request.url.path == "/corrupt":
            return httpx.Response(200, content=b"\xff\xd8\xff" + b"x" * 300)
        return httpx.Response(200, content=image)

    async with httpx.AsyncClient(transport=httpx.MockTransport(handle)) as client:
        result = await PhotoFetcher(tmp_path).fetch_photo_async(client, "real", "male", "sample")
    assert seen == ["/oversize", "/corrupt", "/good"]
    assert result.local_path.read_bytes() == image
    assert list(tmp_path.iterdir()) == [result.local_path]


def test_photo_decode_pixel_limit(monkeypatch):
    monkeypatch.setattr(photo_fetcher, "MAX_PHOTO_PIXELS", 99)
    assert not photo_fetcher._validate_download(_image_bytes())


def test_gui_close_cancels_owner_callbacks():
    from fakex.gui import FakexStudioApp

    root = FakexStudioApp()
    root.withdraw()
    try:
        assert root._initial_after is not None
        assert root._queue_after is not None
    finally:
        root.destroy()
    assert root._closing.is_set()
    assert root._initial_after is None
    assert root._queue_after is None
    root.destroy()


@pytest.mark.asyncio
async def test_async_seed_contract():
    a, b = await asyncio.gather(AsyncFakex(seed=9).generate_persona(), AsyncFakex(seed=9).generate_persona())
    assert a.model_dump(exclude={"id"}) == b.model_dump(exclude={"id"})
    assert a.id != b.id
