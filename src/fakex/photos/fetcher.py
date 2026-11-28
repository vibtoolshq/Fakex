"""Asynchronous and synchronous high-definition photo downloaders."""

from pathlib import Path

import httpx

from fakex.models import PhotoDetails
from fakex.photos.providers import PhotoProvider

DEFAULT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Accept": "image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8",
}


def is_valid_image(content: bytes) -> bool:
    """Validate image magic bytes to reject HTML error pages and corrupted buffers."""
    if len(content) < 200:
        return False
    return (
        content.startswith((b"\xff\xd8\xff", b"\x89PNG\r\n\x1a\n", b"GIF8"))  # JPEG, PNG, GIF
        or (content.startswith(b"RIFF") and b"WEBP" in content[:12])  # WebP
        or (len(content) >= 12 and content[4:8] == b"ftyp" and b"avif" in content[8:24])  # AVIF
    )


def detect_image_extension(content: bytes) -> str:
    """Infer true file extension from image magic bytes (MED-02)."""
    if content.startswith(b"\xff\xd8\xff"):
        return "jpg"
    if content.startswith(b"\x89PNG\r\n\x1a\n"):
        return "png"
    if content.startswith(b"RIFF") and b"WEBP" in content[:12]:
        return "webp"
    if content.startswith(b"GIF8"):
        return "gif"
    if len(content) >= 12 and content[4:8] == b"ftyp" and b"avif" in content[8:24]:
        return "avif"
    return "jpg"


class PhotoFetcher:
    """Handles downloading crystal-clear HD profile photos (800x800 to 1024x1024) to local absolute paths."""

    def __init__(
        self,
        download_dir: Path | str = "./downloads/photos",
        timeout: float = 12.0,
        max_connections: int = 20,
    ):
        # MED-04: Expand tilde (~) for user home directory resolution
        self.download_dir = Path(download_dir).expanduser().resolve()
        self.download_dir.mkdir(parents=True, exist_ok=True)
        self.timeout = timeout
        self.max_connections = max_connections

    async def fetch_photo_async(
        self,
        client: httpx.AsyncClient,
        provider: str,
        gender: str,
        persona_id: str,
    ) -> PhotoDetails:
        """Fetch HD photo using candidate URLs with automatic graceful fallback."""
        candidates = PhotoProvider.get_candidate_urls(provider, gender=gender, seed=persona_id)

        for candidate_url in candidates:
            try:
                response = await client.get(
                    candidate_url,
                    timeout=self.timeout,
                    headers=DEFAULT_HEADERS,
                    follow_redirects=True,
                )
                if response.status_code == 200 and is_valid_image(response.content):
                    # MED-02: Infer true file extension from magic bytes
                    ext = detect_image_extension(response.content)
                    file_name = f"{persona_id}_{gender.lower()}.{ext}"
                    file_path = self.download_dir / file_name
                    file_path.write_bytes(response.content)
                    return PhotoDetails(
                        provider=provider,
                        url=candidate_url,
                        local_path=file_path.resolve(),
                    )
            # Preserve provider fallback on any candidate download or write failure.
            except Exception:  # noqa: BLE001, S112
                continue

        return PhotoDetails(provider=provider, url=candidates[0], local_path=None)

    def fetch_photo_sync(
        self,
        provider: str,
        gender: str,
        persona_id: str,
    ) -> PhotoDetails:
        """Fetch HD photo synchronously with automatic fallback."""
        candidates = PhotoProvider.get_candidate_urls(provider, gender=gender, seed=persona_id)

        try:
            with httpx.Client(timeout=self.timeout, headers=DEFAULT_HEADERS, follow_redirects=True) as client:
                for candidate_url in candidates:
                    try:
                        resp = client.get(candidate_url)
                        if resp.status_code == 200 and is_valid_image(resp.content):
                            # MED-02: Infer true file extension from magic bytes
                            ext = detect_image_extension(resp.content)
                            file_name = f"{persona_id}_{gender.lower()}.{ext}"
                            file_path = self.download_dir / file_name
                            file_path.write_bytes(resp.content)
                            return PhotoDetails(
                                provider=provider,
                                url=candidate_url,
                                local_path=file_path.resolve(),
                            )
                    # Preserve provider fallback on any candidate download or write failure.
                    except Exception:  # noqa: BLE001, S112
                        continue
        # A client-level failure still returns the existing unavailable-photo result.
        except Exception:  # noqa: BLE001, S110
            pass

        return PhotoDetails(provider=provider, url=candidates[0], local_path=None)
