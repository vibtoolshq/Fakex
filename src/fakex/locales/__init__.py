"""Localization module for Fakex."""

from fakex.locales.base import BaseLocaleProvider
from fakex.locales.bd import BangladeshLocaleProvider
from fakex.locales.gb import UKLocaleProvider
from fakex.locales.in_locale import IndiaLocaleProvider
from fakex.locales.registry import LocaleRegistry, GenericFakerLocaleProvider

__all__ = [
    "BaseLocaleProvider",
    "BangladeshLocaleProvider",
    "IndiaLocaleProvider",
    "UKLocaleProvider",
    "GenericFakerLocaleProvider",
    "LocaleRegistry",
]

