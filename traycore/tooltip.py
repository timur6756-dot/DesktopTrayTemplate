from __future__ import annotations

DEFAULT_MAX_TOOLTIP_LENGTH = 127


def sanitize_tooltip(
    text: str,
    max_length: int = DEFAULT_MAX_TOOLTIP_LENGTH,
) -> str:
    """
    Приводит tooltip к безопасному виду для Windows tray.

    - заменяет переводы строк пробелами;
    - удаляет лишние пробелы;
    - ограничивает длину строки;
    - не выбрасывает исключение для обычных значений.
    """

    if max_length <= 0:
        raise ValueError("max_length must be greater than zero.")

    normalized = " ".join(str(text).replace("\r", " ").replace("\n", " ").split())

    return normalized[:max_length]
