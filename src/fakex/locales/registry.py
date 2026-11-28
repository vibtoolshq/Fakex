"""Generic provider backed by standard Faker and locale registry."""

import random
import re
from typing import ClassVar

from faker import Faker

from fakex.locales.base import BaseLocaleProvider
from fakex.locales.bd import BangladeshLocaleProvider
from fakex.locales.gb import UKLocaleProvider
from fakex.locales.in_locale import IndiaLocaleProvider
from fakex.models import Address, Contact


class GenericFakerLocaleProvider(BaseLocaleProvider):
    """Fallback provider using standard Faker datasets."""

    LOCALE_COUNTRY_MAP: ClassVar[dict[str, str]] = {
        "en_US": "United States",
        "en_GB": "United Kingdom",
        "bn_BD": "Bangladesh",
        "hi_IN": "India",
        "de_DE": "Germany",
        "ja_JP": "Japan",
        "en_CA": "Canada",
        "fr_FR": "France",
        "es_ES": "Spain",
        "it_IT": "Italy",
        "pt_BR": "Brazil",
        "ru_RU": "Russia",
        "zh_CN": "China",
        "ko_KR": "South Korea",
        "nl_NL": "Netherlands",
        "sv_SE": "Sweden",
        "pl_PL": "Poland",
        "tr_TR": "Turkey",
        "ar_SA": "Saudi Arabia",
        "en_AU": "Australia",
    }

    REGION_COUNTRY_MAP: ClassVar[dict[str, str]] = {
        "AE": "United Arab Emirates", "AR": "Argentina", "AT": "Austria",
        "AU": "Australia", "AZ": "Azerbaijan", "BD": "Bangladesh",
        "BE": "Belgium", "BG": "Bulgaria", "BR": "Brazil", "CA": "Canada",
        "CH": "Switzerland", "CL": "Chile", "CN": "China", "CO": "Colombia",
        "CZ": "Czechia", "DE": "Germany", "DK": "Denmark", "DO": "Dominican Republic",
        "EC": "Ecuador", "EE": "Estonia", "EG": "Egypt", "ES": "Spain",
        "FI": "Finland", "FR": "France", "GB": "United Kingdom", "GE": "Georgia",
        "GR": "Greece", "HK": "Hong Kong", "HR": "Croatia", "HU": "Hungary",
        "ID": "Indonesia", "IE": "Ireland", "IL": "Israel", "IN": "India",
        "IR": "Iran", "IS": "Iceland", "IT": "Italy", "JP": "Japan",
        "KE": "Kenya", "KR": "South Korea", "KZ": "Kazakhstan",
        "LT": "Lithuania", "LV": "Latvia", "MA": "Morocco", "MX": "Mexico",
        "MY": "Malaysia", "NG": "Nigeria", "NL": "Netherlands", "NO": "Norway",
        "NP": "Nepal", "NZ": "New Zealand", "PE": "Peru", "PH": "Philippines",
        "PK": "Pakistan", "PL": "Poland", "PT": "Portugal", "RO": "Romania",
        "RS": "Serbia", "RU": "Russia", "SA": "Saudi Arabia", "SE": "Sweden",
        "SG": "Singapore", "SI": "Slovenia", "SK": "Slovakia", "TH": "Thailand",
        "TR": "Turkey", "TW": "Taiwan", "UA": "Ukraine", "US": "United States",
        "UY": "Uruguay", "VE": "Venezuela", "VN": "Vietnam", "ZA": "South Africa",
    }

    def generate_name(self, gender: str) -> tuple[str, str, str]:
        if gender.lower() == "female":
            first = self.faker.first_name_female()
            last = self.faker.last_name_female()
        elif gender.lower() == "male":
            first = self.faker.first_name_male()
            last = self.faker.last_name_male()
        else:
            first = self.faker.first_name()
            last = self.faker.last_name()

        full = f"{first} {last}"
        return first, last, full

    def generate_address(self) -> Address:
        street = self.faker.street_address()
        city = self.faker.city()
        state = self.faker.state() if hasattr(self.faker, "state") else city
        postcode = self.faker.postcode()
        # DEF-04: Map authentic country name based on target locale rather than random world country
        region = self.locale.replace("-", "_").rsplit("_", 1)[-1].upper()
        country = self.LOCALE_COUNTRY_MAP.get(self.locale) or self.REGION_COUNTRY_MAP.get(region, "Unknown")
        full_address = f"{street}, {city}, {state} {postcode}, {country}"

        return Address(
            street=street,
            city=city,
            state_or_division=state,
            postal_code=str(postcode),
            country=country,
            full_address=full_address
        )

    def generate_contact(self, first_name: str, last_name: str) -> Contact:
        phone = self.faker.phone_number()
        clean_first = re.sub(r"[^a-zA-Z0-9]", "", first_name.lower()) or "user"
        clean_last = re.sub(r"[^a-zA-Z0-9]", "", last_name.lower()) or "test"
        num = self.rng.randint(10, 99)
        username = f"{clean_first}.{clean_last}{num}"
        email = f"{clean_first}.{clean_last}{num}@{self.faker.free_email_domain()}"

        return Contact(
            email=email,
            phone=phone,
            username=username
        )


class LocaleRegistry:
    """Registry mapping locale codes to provider classes."""

    _CUSTOM_PROVIDERS: ClassVar[dict[str, type[BaseLocaleProvider]]] = {
        "bn_BD": BangladeshLocaleProvider,
        "hi_IN": IndiaLocaleProvider,
        "en_GB": UKLocaleProvider,
    }

    @classmethod
    def list_supported(cls) -> list[str]:
        """Return list of officially registered custom locale codes."""
        return list(cls._CUSTOM_PROVIDERS.keys())

    @classmethod
    def register_provider(cls, locale: str, provider_cls: type[BaseLocaleProvider]) -> None:
        """Register or override a locale provider class for a specific locale code."""
        cls._CUSTOM_PROVIDERS[locale] = provider_cls

    @classmethod
    def unregister_provider(cls, locale: str) -> None:
        """Unregister or remove a custom provider class for a specific locale code (DEF-11)."""
        cls._CUSTOM_PROVIDERS.pop(locale, None)

    @classmethod
    def get_provider(
        cls,
        locale: str,
        faker_instance: Faker,
        rng: random.Random | None = None
    ) -> BaseLocaleProvider:
        """Resolve locale provider for the given locale code, propagating isolated RNG."""
        if locale in cls._CUSTOM_PROVIDERS:
            provider_cls = cls._CUSTOM_PROVIDERS[locale]
            return provider_cls(locale=locale, faker_instance=faker_instance, rng=rng)

        return GenericFakerLocaleProvider(locale=locale, faker_instance=faker_instance, rng=rng)


