"""Tests for Fakex synchronous and asynchronous generation engines."""

import pytest

from fakex.async_engine import AsyncFakex
from fakex.engine import Fakex


def test_fakex_synchronous_generation():
    fx = Fakex(locale="bn_BD", seed=123)
    persona = fx.generate_persona(gender="female", age_range=(20, 30))

    assert persona.gender == "female"
    assert 20 <= persona.age <= 30
    assert "@" in persona.contact.email
    assert persona.address.country == "Bangladesh"
    assert persona.contact.phone.startswith(("017", "013", "018", "019", "014", "015"))


def test_fakex_batch_generation():
    fx = Fakex(locale="en_US", seed=456)
    personas = fx.generate_batch(count=5)

    assert len(personas) == 5
    for p in personas:
        assert p.full_name is not None
        assert p.contact.email is not None


@pytest.mark.asyncio
async def test_async_fakex_batch_without_photos():
    afx = AsyncFakex(locale="en_US", seed=789)
    personas = await afx.generate_batch(count=10, photo_source="none")

    assert len(personas) == 10
    assert all(p.photo is None for p in personas)


def test_photo_provider_candidate_urls():
    from fakex.photos.fetcher import is_valid_image
    from fakex.photos.providers import PhotoProvider

    # Verify real portraits candidates
    male_urls = PhotoProvider.get_candidate_urls("real", gender="male", seed="123")
    assert len(male_urls) >= 2
    assert "unsplash.com" in male_urls[0] or "pravatar.cc" in male_urls[0]
    assert "800" in male_urls[0]  # Ensures 800x800 resolution

    # Verify AI candidate
    ai_urls = PhotoProvider.get_candidate_urls("ai", gender="female", seed="456")
    assert "random-person.jpeg" in ai_urls[0]

    # Verify image validation rejects HTML or short buffers
    assert not is_valid_image(b"<!DOCTYPE html><html>error</html>")
    assert not is_valid_image(b"short")
    # JPEG magic bytes
    assert is_valid_image(b"\xff\xd8\xff" + b"0" * 300)
    # PNG magic bytes
    assert is_valid_image(b"\x89PNG\r\n\x1a\n" + b"0" * 300)


def test_engine_seed_isolation():
    """Verify BUG-03: Fakex(seed=...) does not contaminate global Python random.seed state."""
    import random

    # Capture global state
    before_state = random.getstate()
    # Initialize engine with custom seed
    _ = Fakex(seed=99999)
    after_state = random.getstate()

    assert before_state == after_state, "Global random state was polluted by Fakex(seed=...)"


def test_engine_crop_circle_arg():
    """Verify BUG-11: Fakex and AsyncFakex accept crop_circle argument."""
    import inspect

    fx = Fakex()
    sig_gen = inspect.signature(fx.generate_persona)
    assert "crop_circle" in sig_gen.parameters
    assert sig_gen.parameters["crop_circle"].default is False

    sig_batch = inspect.signature(fx.generate_batch)
    assert "crop_circle" in sig_batch.parameters

    sig_async = inspect.signature(AsyncFakex.generate_batch)
    assert "crop_circle" in sig_async.parameters


def test_custom_locale_seed_determinism_and_isolation():
    """Verify DEF-03: Custom locale providers are deterministic with seed and do not mutate global random."""
    import random

    for loc in ["bn_BD", "hi_IN", "en_GB"]:
        # Isolation test
        state_before = random.getstate()
        fx1 = Fakex(locale=loc, seed=42)
        p1 = fx1.generate_persona()
        state_after = random.getstate()
        assert state_before == state_after, f"Global random state mutated during {loc} generation!"

        # Determinism test
        fx2 = Fakex(locale=loc, seed=42)
        p2 = fx2.generate_persona()
        assert p1.full_name == p2.full_name
        assert p1.address.full_address == p2.address.full_address
        assert p1.contact.phone == p2.contact.phone
        assert p1.contact.email == p2.contact.email
        assert p1.bio.summary == p2.bio.summary


@pytest.mark.asyncio
async def test_async_fakex_single_persona_generation():
    """Verify DEF-05: AsyncFakex.generate_persona asynchronously generates a single persona."""
    afx = AsyncFakex(locale="en_US", seed=321)
    persona = await afx.generate_persona(gender="female", age_range=(25, 40))

    assert persona.id is not None
    assert persona.gender == "female"
    assert 25 <= persona.age <= 40
    assert persona.photo is None

    # Test with photo_source="none"
    p_none = await afx.generate_persona(photo_source="none")
    assert p_none.photo is None

