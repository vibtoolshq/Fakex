"""Tests for localized providers (India, Bangladesh, etc.)."""

import pytest

from fakex.async_engine import AsyncFakex
from fakex.engine import Fakex
from fakex.locales.gb import UKLocaleProvider
from fakex.locales.in_locale import IndiaLocaleProvider


def test_india_locale_provider_generation():
    """Verify Fakex generates authentic Indian persona data for 'hi_IN'."""
    fx = Fakex(locale="hi_IN", seed=42)
    persona = fx.generate_persona(gender="male")

    assert persona.address.country == "India"
    assert persona.contact.phone.startswith("+91 ")
    # Verify 10 digits after +91
    raw_digits = persona.contact.phone.replace("+91 ", "").replace(" ", "")
    assert len(raw_digits) == 10
    assert "@" in persona.contact.email
    assert persona.first_name in IndiaLocaleProvider.MALE_FIRST_NAMES
    assert persona.last_name in IndiaLocaleProvider.SURNAMES
    assert persona.bio.company is not None


def test_india_locale_female_and_male_gender_filter():
    """Verify gender parameter filters Indian first names accurately."""
    fx = Fakex(locale="hi_IN", seed=100)

    p_female = fx.generate_persona(gender="female")
    assert p_female.first_name in IndiaLocaleProvider.FEMALE_FIRST_NAMES
    assert p_female.gender == "female"

    p_male = fx.generate_persona(gender="male")
    assert p_male.first_name in IndiaLocaleProvider.MALE_FIRST_NAMES
    assert p_male.gender == "male"


@pytest.mark.asyncio
async def test_async_fakex_india_batch():
    """Verify AsyncFakex generates batches of Indian personas."""
    afx = AsyncFakex(locale="hi_IN", seed=200)
    personas = await afx.generate_batch(count=5, photo_source="none")

    assert len(personas) == 5
    for p in personas:
        assert p.address.country == "India"
        assert p.contact.phone.startswith("+91 ")
        assert "@" in p.contact.email


def test_uk_locale_provider_generation():
    """Verify Fakex generates authentic UK persona data for 'en_GB'."""
    fx = Fakex(locale="en_GB", seed=50)
    persona = fx.generate_persona(gender="female")

    assert persona.address.country == "United Kingdom"
    assert persona.contact.phone.startswith("+44 7")
    assert "@" in persona.contact.email
    assert persona.first_name in UKLocaleProvider.FEMALE_FIRST_NAMES
    assert persona.last_name in UKLocaleProvider.SURNAMES
    assert persona.bio.company is not None


def test_uk_locale_male_and_female_gender_filter():
    """Verify gender parameter accurately filters UK names."""
    fx = Fakex(locale="en_GB", seed=150)

    p_female = fx.generate_persona(gender="female")
    assert p_female.first_name in UKLocaleProvider.FEMALE_FIRST_NAMES
    assert p_female.gender == "female"

    p_male = fx.generate_persona(gender="male")
    assert p_male.first_name in UKLocaleProvider.MALE_FIRST_NAMES
    assert p_male.gender == "male"


@pytest.mark.asyncio
async def test_async_fakex_uk_batch():
    """Verify AsyncFakex generates batches of UK personas."""
    afx = AsyncFakex(locale="en_GB", seed=250)
    personas = await afx.generate_batch(count=5, photo_source="none")

    assert len(personas) == 5
    for p in personas:
        assert p.address.country == "United Kingdom"
        assert p.contact.phone.startswith("+44 7")
        assert "@" in p.contact.email


def test_locale_registry_methods():
    """Verify BUG-14: LocaleRegistry.list_supported() and register_provider()."""
    from fakex.locales.base import BaseLocaleProvider
    from fakex.locales.registry import LocaleRegistry

    supported = LocaleRegistry.list_supported()
    assert "bn_BD" in supported
    assert "hi_IN" in supported
    assert "en_GB" in supported

    class CustomTestProvider(BaseLocaleProvider):
        pass

    LocaleRegistry.register_provider("test_LOC", CustomTestProvider)
    assert "test_LOC" in LocaleRegistry.list_supported()

    # DEF-11: Clean up registered test provider to prevent test contamination
    LocaleRegistry.unregister_provider("test_LOC")
    assert "test_LOC" not in LocaleRegistry.list_supported()


def test_generic_locale_authentic_country():
    """Verify DEF-04: GenericFakerLocaleProvider assigns authentic country names instead of random world countries."""
    fx_us = Fakex(locale="en_US", seed=10)
    for _ in range(5):
        assert fx_us.generate_persona().address.country == "United States"

    fx_de = Fakex(locale="de_DE", seed=20)
    for _ in range(5):
        assert fx_de.generate_persona().address.country == "Germany"

    fx_fr = Fakex(locale="fr_FR", seed=30)
    for _ in range(5):
        assert fx_fr.generate_persona().address.country == "France"

    fx_jp = Fakex(locale="ja_JP", seed=40)
    for _ in range(5):
        assert fx_jp.generate_persona().address.country == "Japan"


def test_bangladesh_locale_bio_companies():
    """Verify BUG-18: BangladeshLocaleProvider generates authentic local tech companies."""
    fx = Fakex(locale="bn_BD", seed=777)
    persona = fx.generate_persona()

    bd_companies = [
        "bKash", "Pathao", "Chaldal", "ShopUp", "Brain Station 23",
        "TigerIT", "Kona Software Lab", "BJIT", "Kaz Software",
        "Sheba.xyz", "Shurjopay", "Optimizely Bangladesh"
    ]
    assert persona.bio.company in bd_companies
    assert len(persona.bio.skills) > 0
    assert len(persona.bio.summary) > 0

