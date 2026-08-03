from __future__ import annotations

from pathlib import Path

from PIL import Image


def load_icon(
    path: str | Path,
) -> Image.Image:
    """
    Загружает изображение и возвращает независимую копию.

    Поддерживаемые форматы определяются Pillow,
    включая PNG и ICO.
    """

    icon_path = Path(path)

    if not icon_path.is_file():
        raise FileNotFoundError(f"Icon file not found: {icon_path}")

    with Image.open(icon_path) as image:
        return image.convert("RGBA").copy()
