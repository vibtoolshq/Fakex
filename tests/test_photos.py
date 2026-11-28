"""Tests for photo fetcher, providers, and circular avatar cropper."""

from pathlib import Path

import pytest
from PIL import Image

from fakex.photos.cropper import crop_to_circle


def test_crop_to_circle_basic(tmp_path: Path):
    """Verify crop_to_circle generates a valid RGBA circular PNG with transparent corners."""
    # 1. Create a dummy test image (300x200 rectangle)
    src_img_path = tmp_path / "test_avatar.jpg"
    img = Image.new("RGB", (300, 200), color=(100, 150, 200))
    img.save(src_img_path, format="JPEG")

    # 2. Crop to circle
    dest_path = crop_to_circle(src_img_path)
    assert dest_path.exists()
    assert dest_path.suffix.lower() == ".png"

    # 3. Verify image properties
    with Image.open(dest_path) as circle_img:
        assert circle_img.mode == "RGBA"
        # Must be cropped to square based on min dimension (200x200)
        assert circle_img.size == (200, 200)

        # Corner (0, 0) must be transparent (alpha = 0)
        corner_pixel = circle_img.getpixel((0, 0))
        assert corner_pixel[3] == 0, f"Expected transparent corner, got: {corner_pixel}"

        # Center (100, 100) must be fully opaque (alpha = 255)
        center_pixel = circle_img.getpixel((100, 100))
        assert center_pixel[3] == 255, f"Expected opaque center, got: {center_pixel}"


def test_crop_to_circle_custom_destination(tmp_path: Path):
    """Verify crop_to_circle honors explicit output_path destination."""
    src_img_path = tmp_path / "original.png"
    img = Image.new("RGB", (100, 100), color=(255, 0, 0))
    img.save(src_img_path, format="PNG")

    custom_dest = tmp_path / "custom_circle" / "avatar_out.png"
    result = crop_to_circle(src_img_path, output_path=custom_dest)

    assert result == custom_dest.resolve()
    assert custom_dest.exists()


def test_crop_to_circle_nonexistent_file():
    """Verify crop_to_circle raises FileNotFoundError when source is missing."""
    with pytest.raises(FileNotFoundError):
        crop_to_circle(Path("non_existent_image_12345.jpg"))


def test_avif_magic_bytes_detection():
    """Verify BUG-05: AVIF image magic byte validation and extension inference."""
    from fakex.photos.fetcher import detect_image_extension, is_valid_image

    avif_bytes = b"\x00\x00\x00\x20ftypavif" + b"\x00" * 200
    assert is_valid_image(avif_bytes) is True
    assert detect_image_extension(avif_bytes) == "avif"


def test_crop_to_circle_root_export():
    """Verify BUG-12: crop_to_circle is re-exported at package root level."""
    import fakex

    assert hasattr(fakex, "crop_to_circle")
    assert "crop_to_circle" in fakex.__all__
    assert callable(fakex.crop_to_circle)
