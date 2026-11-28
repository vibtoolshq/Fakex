"""Asynchronous and synchronous high-definition photo downloaders."""

from io import BytesIO
from pathlib import Path
from tempfile import NamedTemporaryFile
from time import monotonic

import httpx
from PIL import Image

from fakex.models import PhotoDetails
from fakex.photos.providers import PhotoProvider

MAX_PHOTO_BYTES = 10 * 1024 * 1024
MAX_PHOTO_PIXELS = 16_000_000

DEFAULT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Accept": "image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8",
    "Accept-Encoding": "identity",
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


def _validate_download(content: bytes) -> bool:
    if not is_valid_image(content):
        return False
    try:
        with Image.open(BytesIO(content)) as image:
            if image.width * image.height > MAX_PHOTO_PIXELS:
                return False
            image.verify()
        with Image.open(BytesIO(content)) as image:
            image.load()
    except (OSError, ValueError, Image.DecompressionBombError):
        return False
    return True


def _check_response(response: httpx.Response) -> None:
    response.raise_for_status()
    if response.status_code != 200:
        raise ValueError("Expected complete photo response")
    # Prevent HTTP decompression before the bounded image buffer receives bytes.
    if response.headers.get("content-encoding", "identity").strip().lower() not in ("", "identity"):
        raise ValueError("Unsupported photo content encoding")
    length = response.headers.get("content-length")
    if length is not None and int(length) > MAX_PHOTO_BYTES:
        raise ValueError("Photo response exceeds byte limit")


def _append_chunk(buffer: bytearray, chunk: bytes, deadline: float) -> None:
    if monotonic() > deadline or len(buffer) + len(chunk) > MAX_PHOTO_BYTES:
        raise ValueError("Photo download exceeded time or byte limit")
    buffer.extend(chunk)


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

    def _save(self, content: bytes, provider: str, url: str, gender: str, persona_id: str) -> PhotoDetails:
        if not _validate_download(content):
            raise ValueError("Invalid or oversized photo")
        ext = detect_image_extension(content)
        file_name = f"{persona_id}_{gender.lower()}.{ext}"
        if Path(file_name).name != file_name or "/" in file_name or "\\" in file_name:
            raise ValueError("Invalid photo filename")
        file_path = self.download_dir / file_name
        temp_path = None
        try:
            with NamedTemporaryFile(dir=self.download_dir, delete=False) as stream:
                temp_path = Path(stream.name)
                stream.write(content)
            temp_path.replace(file_path)
        finally:
            if temp_path is not None:
                temp_path.unlink(missing_ok=True)
        return PhotoDetails(provider=provider, url=url, local_path=file_path.resolve())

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
                deadline = monotonic() + self.timeout
                buffer = bytearray()
                async with client.stream(
                    "GET", candidate_url, timeout=self.timeout,
                    headers=DEFAULT_HEADERS, follow_redirects=True,
                ) as response:
                    _check_response(response)
                    async for chunk in response.aiter_bytes(chunk_size=65536):
                        _append_chunk(buffer, chunk, deadline)
                return self._save(bytes(buffer), provider, candidate_url, gender, persona_id)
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
                        deadline = monotonic() + self.timeout
                        buffer = bytearray()
                        with client.stream("GET", candidate_url) as response:
                            _check_response(response)
                            for chunk in response.iter_bytes(chunk_size=65536):
                                _append_chunk(buffer, chunk, deadline)
                        return self._save(bytes(buffer), provider, candidate_url, gender, persona_id)
                    # Preserve provider fallback on any candidate download or write failure.
                    except Exception:  # noqa: BLE001, S112
                        continue
        # A client-level failure still returns the existing unavailable-photo result.
        except Exception:  # noqa: BLE001, S110
            pass

        return PhotoDetails(provider=provider, url=candidates[0], local_path=None)
