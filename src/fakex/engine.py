"""Synchronous generation engine for Fakex."""

import random
import uuid
from collections.abc import Generator
from datetime import date, timedelta
from pathlib import Path

from faker import Faker

from fakex.locales.registry import LocaleRegistry
from fakex.models import Persona, PhotoProviderEnum
from fakex.photos.fetcher import PhotoFetcher


class Fakex:
    """Core synchronous persona and bio-data generator."""

    def __init__(self, locale: str = "en_US", seed: int | None = None):
        self.locale = locale
        # HIGH-03: Guard against invalid Faker locale — fallback to en_US with a warning
        try:
            self.faker = Faker(locale=locale)
        except (AttributeError, ValueError) as exc:
            print(f"[Fakex] Warning: Invalid locale '{locale}' ({exc}). Falling back to 'en_US'.")
            self.locale = "en_US"
            self.faker = Faker(locale="en_US")
        self.rng = random.Random(seed)
        if seed is not None:
            self.faker.seed_instance(seed)
        self.provider = LocaleRegistry.get_provider(self.locale, self.faker, rng=self.rng)

    def _calculate_birthdate(self, min_age: int, max_age: int) -> tuple[date, int]:
        """Compute realistic birthdate and current age.

        CRIT-03: Swaps inverted age_range so random.randint never receives (high, low),
        and clamps values to a sane [0, 120] band.
        """
        lower = min(120, max(0, min(min_age, max_age)))
        upper = min(120, max(0, max(min_age, max_age)))
        age = self.rng.randint(lower, upper)
        days_in_year = 365
        offset_days = self.rng.randint(0, 364)
        birthdate = date.today() - timedelta(days=(age * days_in_year) + offset_days)
        return birthdate, age

    def generate_persona(
        self,
        gender: str = "random",
        age_range: tuple[int, int] = (18, 65),
        photo_source: str = "none",
        download_dir: Path | str = "./downloads/photos",
        crop_circle: bool = False,
    ) -> Persona:
        """Generate a single validated Persona instance."""
        # MED-03: Accept None/empty gender gracefully — treat as "random"
        resolved_gender = (gender or "random").lower().strip()
        if resolved_gender not in ("male", "female"):
            resolved_gender = self.rng.choice(["male", "female"])

        first_name, last_name, full_name = self.provider.generate_name(resolved_gender)
        birthdate, age = self._calculate_birthdate(age_range[0], age_range[1])
        address = self.provider.generate_address()
        contact = self.provider.generate_contact(first_name, last_name)
        bio = self.provider.generate_bio()

        persona_id = str(uuid.uuid4())
        photo_details = None

        if photo_source.lower() not in ("none", "", PhotoProviderEnum.NONE.value):
            fetcher = PhotoFetcher(download_dir=download_dir)
            photo_details = fetcher.fetch_photo_sync(
                provider=photo_source,
                gender=resolved_gender,
                persona_id=persona_id[:8]
            )
            if crop_circle and photo_details and photo_details.local_path:
                try:
                    from fakex.photos.cropper import crop_to_circle
                    photo_details.local_path = crop_to_circle(photo_details.local_path)
                # Optional avatar conversion must not discard the downloaded original.
                except Exception:  # noqa: BLE001, S110
                    pass

        return Persona(
            id=persona_id,
            first_name=first_name,
            last_name=last_name,
            full_name=full_name,
            gender=resolved_gender.lower(),
            birthdate=birthdate,
            age=age,
            address=address,
            contact=contact,
            bio=bio,
            photo=photo_details
        )

    def stream_personas(
        self,
        count: int,
        gender: str = "random",
        age_range: tuple[int, int] = (18, 65),
        photo_source: str = "none",
        download_dir: Path | str = "./downloads/photos",
        crop_circle: bool = False,
    ) -> Generator[Persona, None, None]:
        """Memory-efficient generator yielding personas one by one."""
        for _ in range(count):
            yield self.generate_persona(
                gender=gender,
                age_range=age_range,
                photo_source=photo_source,
                download_dir=download_dir,
                crop_circle=crop_circle,
            )

    def generate_batch(
        self,
        count: int,
        gender: str = "random",
        age_range: tuple[int, int] = (18, 65),
        photo_source: str = "none",
        download_dir: Path | str = "./downloads/photos",
        crop_circle: bool = False,
    ) -> list[Persona]:
        """Generate a batch list of personas."""
        return list(self.stream_personas(
            count=count,
            gender=gender,
            age_range=age_range,
            photo_source=photo_source,
            download_dir=download_dir,
            crop_circle=crop_circle,
        ))

