"""Profile photo providers and high-definition URL generators."""

import random
import zlib
from typing import ClassVar


class PhotoProvider:
    """Generates direct high-resolution profile image URLs (800x800 to 1024x1024)."""

    # Curated studio-quality, high-resolution portrait catalog from Unsplash CDN
    MALE_PORTRAITS: ClassVar[list[str]] = [
        "photo-1507003211169-0a1dd7228f2d",
        "photo-1500648767791-00dcc994a43e",
        "photo-1492562080023-ab3db95bfbce",
        "photo-1519085360753-af0119f7cbe7",
        "photo-1472099645785-5658abf4ff4e",
        "photo-1506794778202-cad84cf45f1d",
        "photo-1522075469751-3a6694fb2f61",
        "photo-1539571696357-5a69c17a67c6",
        "photo-1560250097-0b93528c311a",
        "photo-1566492031773-4f4e44671857",
        "photo-1535713875002-d1d0cf377fde",
        "photo-1570295999919-56ceb5ecca61",
    ]

    FEMALE_PORTRAITS: ClassVar[list[str]] = [
        "photo-1494790108377-be9c29b29330",
        "photo-1438761681033-6461ffad8d80",
        "photo-1544005313-94ddf0286df2",
        "photo-1524504388940-b1c1722653e1",
        "photo-1488426862026-3ee34a7d66df",
        "photo-1508214751196-bcfd4ca60f91",
        "photo-1509967419530-da38b4704bc6",
        "photo-1529626455594-4ff0802cfb7e",
        "photo-1573496359142-b8d87734a5a2",
        "photo-1548142813-c348350df52b",
        "photo-1567532939604-b6b5b0db2604",
        "photo-1554151228-14d9def656e4",
    ]

    @classmethod
    def get_candidate_urls(cls, provider: str, gender: str, seed: str | None = None) -> list[str]:
        """Return prioritized list of high-resolution candidate URLs for download."""
        seed_val = seed or str(random.randint(100000, 999999))
        is_female = gender.lower() == "female"
        catalog = cls.FEMALE_PORTRAITS if is_female else cls.MALE_PORTRAITS

        try:
            idx = int(seed_val) % len(catalog)
        except (ValueError, TypeError):
            # MED-01: Deterministic cross-runtime seed hashing using zlib.crc32
            idx = zlib.crc32(seed_val.encode("utf-8")) % len(catalog)

        unsplash_id = catalog[idx]
        unsplash_hd = f"https://images.unsplash.com/{unsplash_id}?w=800&h=800&fit=crop&crop=faces&q=85"
        pravatar_hd = f"https://i.pravatar.cc/800?u={seed_val}"
        ai_hd = "https://thispersondoesnotexist.com/random-person.jpeg"
        dice_hd = f"https://api.dicebear.com/9.x/avataaars/png?seed={seed_val}&size=512"

        prov = provider.lower()
        if prov in ("real", "randomuser", "hd", "studio"):
            return [unsplash_hd, pravatar_hd]

        if prov in ("pravatar",):
            return [pravatar_hd, unsplash_hd]

        if prov in ("ai", "thispersondoesnotexist"):
            return [ai_hd, unsplash_hd, pravatar_hd]

        if prov in ("dice", "dicebear", "avatar"):
            return [dice_hd, pravatar_hd]

        return [unsplash_hd, pravatar_hd]

    @classmethod
    def get_url(cls, provider: str, gender: str, seed: str | None = None) -> str:
        """Return primary high-resolution download URL."""
        return cls.get_candidate_urls(provider, gender, seed)[0]
