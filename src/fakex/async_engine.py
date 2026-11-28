"""Asynchronous generation engine for high-speed concurrent batching."""

import asyncio
import random
import uuid
from datetime import date, timedelta
from pathlib import Path

import httpx
from faker import Faker

from fakex.locales.registry import LocaleRegistry
from fakex.models import Persona, PhotoDetails, PhotoProviderEnum
from fakex.photos.fetcher import PhotoFetcher


class AsyncFakex:
    """Asynchronous persona generator engineered for non-blocking I/O and batch downloads."""

    def __init__(
        self,
        locale: str = "en_US",
        seed: int | None = None,
        max_connections: int = 20,
        timeout: float = 10.0,
    ):
        self.locale = locale
        # HIGH-03: Guard against invalid Faker locale — fallback to en_US with a warning
        try:
            self.faker = Faker(locale=locale)
        except (AttributeError, ValueError) as exc:
            print(f"[AsyncFakex] Warning: Invalid locale '{locale}' ({exc}). Falling back to 'en_US'.")
            self.locale = "en_US"
            self.faker = Faker(locale="en_US")
        self.rng = random.Random(seed)
        if seed is not None:
            self.faker.seed_instance(seed)
        self.provider = LocaleRegistry.get_provider(self.locale, self.faker, rng=self.rng)
        self.max_connections = max_connections
        self.timeout = timeout

    def _calculate_birthdate(self, min_age: int, max_age: int) -> tuple[date, int]:
        # CRIT-03: Swap inverted range; clamp to [0, 120]
        lower = min(120, max(0, min(min_age, max_age)))
        upper = min(120, max(0, max(min_age, max_age)))
        age = self.rng.randint(lower, upper)
        days_in_year = 365
        offset_days = self.rng.randint(0, 364)
        birthdate = date.today() - timedelta(days=(age * days_in_year) + offset_days)
        return birthdate, age

    def _create_unhydrated_persona(self, gender: str, age_range: tuple[int, int]) -> Persona:
        # MED-03: Accept None/empty gender gracefully
        resolved_gender = (gender or "random").lower().strip()
        if resolved_gender not in ("male", "female"):
            resolved_gender = self.rng.choice(["male", "female"])

        first_name, last_name, full_name = self.provider.generate_name(resolved_gender)
        birthdate, age = self._calculate_birthdate(age_range[0], age_range[1])
        address = self.provider.generate_address()
        contact = self.provider.generate_contact(first_name, last_name)
        bio = self.provider.generate_bio()

        return Persona(
            id=str(uuid.uuid4()),
            first_name=first_name,
            last_name=last_name,
            full_name=full_name,
            gender=resolved_gender.lower(),
            birthdate=birthdate,
            age=age,
            address=address,
            contact=contact,
            bio=bio,
            photo=None
        )

    async def generate_persona(
        self,
        gender: str = "random",
        age_range: tuple[int, int] = (18, 65),
        photo_source: str = "none",
        download_dir: Path | str = "./downloads/photos",
        crop_circle: bool = False,
    ) -> Persona:
        """Asynchronously generate a single validated Persona instance (DEF-05)."""
        persona = self._create_unhydrated_persona(gender, age_range)

        if photo_source.lower() not in ("none", "", PhotoProviderEnum.NONE.value):
            fetcher = PhotoFetcher(
                download_dir=download_dir,
                timeout=self.timeout,
                max_connections=self.max_connections,
            )
            limits = httpx.Limits(max_connections=self.max_connections, max_keepalive_connections=self.max_connections)
            async with httpx.AsyncClient(limits=limits, timeout=self.timeout) as client:
                photo_res = await fetcher.fetch_photo_async(
                    client=client,
                    provider=photo_source,
                    gender=persona.gender,
                    persona_id=persona.id[:8],
                )
                if isinstance(photo_res, PhotoDetails):
                    if crop_circle and photo_res.local_path:
                        try:
                            from fakex.photos.cropper import crop_to_circle
                            photo_res.local_path = crop_to_circle(photo_res.local_path)
                        # Optional avatar conversion must retain the downloaded original on failure.
                        except Exception:  # noqa: BLE001, S110
                            pass
                    persona.photo = photo_res

        return persona

    async def generate_batch(
        self,
        count: int,
        gender: str = "random",
        age_range: tuple[int, int] = (18, 65),
        photo_source: str = "none",
        download_dir: Path | str = "./downloads/photos",
        crop_circle: bool = False,
    ) -> list[Persona]:
        """Concurrently generate personas and download profile photos."""
        personas = [self._create_unhydrated_persona(gender, age_range) for _ in range(count)]

        if photo_source.lower() in ("none", "", PhotoProviderEnum.NONE.value):
            return personas

        fetcher = PhotoFetcher(
            download_dir=download_dir,
            timeout=self.timeout,
            max_connections=self.max_connections
        )

        limits = httpx.Limits(max_connections=self.max_connections, max_keepalive_connections=self.max_connections)
        async with httpx.AsyncClient(limits=limits, timeout=self.timeout) as client:
            semaphore = asyncio.Semaphore(self.max_connections)

            async def download_worker(persona: Persona) -> PhotoDetails:
                async with semaphore:
                    return await fetcher.fetch_photo_async(
                        client=client,
                        provider=photo_source,
                        gender=persona.gender,
                        persona_id=persona.id[:8]
                    )

            # HIGH-02: Chunked batch execution (chunks of 50) prevents coroutine explosion on large batches
            chunk_size = 50
            for i in range(0, len(personas), chunk_size):
                chunk = personas[i : i + chunk_size]
                tasks = [download_worker(p) for p in chunk]
                photo_results = await asyncio.gather(*tasks, return_exceptions=True)

                for persona, photo_res in zip(chunk, photo_results):
                    if isinstance(photo_res, PhotoDetails):
                        if crop_circle and photo_res.local_path:
                            try:
                                from fakex.photos.cropper import crop_to_circle
                                photo_res.local_path = crop_to_circle(photo_res.local_path)
                            # Optional avatar conversion must retain the downloaded original on failure.
                            except Exception:  # noqa: BLE001, S110
                                pass
                        persona.photo = photo_res

        return personas

