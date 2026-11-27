"""Pillow-based circular avatar auto-cropping utility for profile photos."""

from pathlib import Path
from typing import Optional

try:
    from PIL import Image, ImageDraw
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False


def crop_to_circle(
    image_path: Path | str,
    output_path: Optional[Path | str] = None,
) -> Path:
    """Crop an image into an alpha-masked circular PNG avatar.

    Args:
        image_path: Path to the source rectangular image file.
        output_path: Optional target destination path. If omitted,
            saves adjacent to source as '<stem>_circle.png'.

    Returns:
        Path: The absolute path to the generated circular PNG file.
    """
    if not PIL_AVAILABLE:
        raise RuntimeError("Pillow is required for circular avatar cropping. Run: pip install pillow")

    src = Path(image_path).expanduser().resolve()
    if not src.exists():
        raise FileNotFoundError(f"Source image not found: {src}")

    with Image.open(src) as img:
        # Convert to RGBA for transparent alpha channel
        rgba_img = img.convert("RGBA")
        width, height = rgba_img.size
        min_dim = min(width, height)

        # Centered square crop
        left = (width - min_dim) // 2
        top = (height - min_dim) // 2
        square_img = rgba_img.crop((left, top, left + min_dim, top + min_dim))

        # Create smooth antialiased circular mask via 2x supersampling
        scale = 2
        mask_size = (min_dim * scale, min_dim * scale)
        mask = Image.new("L", mask_size, 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, mask_size[0], mask_size[1]), fill=255)
        mask = mask.resize((min_dim, min_dim), Image.Resampling.LANCZOS)

        square_img.putalpha(mask)

        if output_path:
            dest = Path(output_path).expanduser().resolve()
        else:
            dest = src.with_name(f"{src.stem}_circle.png")

        dest.parent.mkdir(parents=True, exist_ok=True)
        square_img.save(dest, format="PNG")

        return dest
