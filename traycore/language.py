from __future__ import annotations

from collections.abc import Mapping
from typing import Any


class Translator:
    """
    Универсальный менеджер переводов.

    Хранит словари переводов и возвращает строки
    для текущего языка.
    """

    def __init__(
        self,
        translations: Mapping[str, Mapping[str, str]],
        default_language: str = "en",
    ) -> None:

        if not translations:
            raise ValueError("translations must not be empty.")

        self.translations = {
            language: dict(values) for language, values in translations.items()
        }

        if default_language not in self.translations:
            raise ValueError("default_language must exist in translations.")

        self.default_language = default_language
        self.language = default_language

    @property
    def available_languages(
        self,
    ) -> tuple[str, ...]:
        """
        Возвращает список поддерживаемых языков.
        """

        return tuple(self.translations.keys())

    def normalize_language(
        self,
        language: str | None,
    ) -> str:
        """
        Возвращает поддерживаемый код языка.

        Если код неизвестен, используется язык по умолчанию.
        """

        if language is not None and language in self.translations:
            return language

        return self.default_language

    def set_language(
        self,
        language: str,
    ) -> str:
        """
        Устанавливает язык и возвращает
        фактически выбранный код.
        """

        normalized = self.normalize_language(language)

        self.language = normalized

        return normalized

    def translate(
        self,
        key: str,
        language: str | None = None,
        **values: Any,
    ) -> str:
        """
        Возвращает перевод строки.

        Если ключ отсутствует в выбранном языке,
        выполняется поиск в языке по умолчанию.

        Если ключ отсутствует полностью,
        возвращается сам ключ.
        """

        selected_language = (
            self.normalize_language(language) if language is not None else self.language
        )

        text = self.translations.get(selected_language, {}).get(key)

        if text is None:

            text = self.translations.get(self.default_language, {}).get(key)

        if text is None:
            return key

        if not values:
            return text

        try:

            return text.format(**values)

        except (
            KeyError,
            ValueError,
            IndexError,
        ):

            return text

    def __call__(
        self,
        key: str,
        language: str | None = None,
        **values: Any,
    ) -> str:
        """
        Позволяет вызывать объект как функцию:

        translator("exit")
        """

        return self.translate(
            key,
            language,
            **values,
        )
