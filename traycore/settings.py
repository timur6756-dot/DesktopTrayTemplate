from __future__ import annotations

import json
import os

from pathlib import Path
from typing import Any


class SettingsStore:
    """
    Универсальное хранение настроек приложения.

    Настройки сохраняются в:

    %APPDATA%\\<app_name>\\settings.json
    """

    def __init__(
        self,
        app_name: str,
        defaults: dict[str, Any] | None = None,
    ) -> None:

        if not app_name.strip():
            raise ValueError("app_name must not be empty.")

        self.app_name = app_name.strip()

        self.defaults = defaults.copy() if defaults is not None else {}

        self.directory = self._get_settings_directory()

        self.path = self.directory / "settings.json"

    def _get_settings_directory(
        self,
    ) -> Path:
        """
        Возвращает каталог настроек приложения.

        Основной вариант:
        %APPDATA%\\<app_name>

        Резервный вариант:
        ~/.<app_name>
        """

        appdata = os.environ.get("APPDATA")

        if appdata:

            directory = Path(appdata) / self.app_name

        else:

            directory = Path.home() / f".{self.app_name}"

        directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        return directory

    def load(
        self,
    ) -> dict[str, Any]:
        """
        Загружает настройки.

        При отсутствии файла возвращает
        копию настроек по умолчанию.
        """

        result = self.defaults.copy()

        if not self.path.exists():
            return result

        try:

            with self.path.open(
                "r",
                encoding="utf-8",
            ) as file:

                loaded = json.load(file)

        except (
            OSError,
            json.JSONDecodeError,
        ):

            return result

        if not isinstance(
            loaded,
            dict,
        ):

            return result

        result.update(loaded)

        return result

    def save(
        self,
        settings: dict[str, Any],
    ) -> bool:
        """
        Сохраняет настройки.

        Возвращает True при успехе
        и False при ошибке записи.
        """

        if not isinstance(
            settings,
            dict,
        ):

            raise TypeError("settings must be a dictionary.")

        try:

            with self.path.open(
                "w",
                encoding="utf-8",
            ) as file:

                json.dump(
                    settings,
                    file,
                    ensure_ascii=False,
                    indent=2,
                    sort_keys=True,
                )

        except OSError:

            return False

        return True

    def get(
        self,
        key: str,
        default: Any = None,
    ) -> Any:
        """
        Возвращает отдельное значение.
        """

        settings = self.load()

        return settings.get(
            key,
            default,
        )

    def set(
        self,
        key: str,
        value: Any,
    ) -> bool:
        """
        Сохраняет одно значение,
        сохраняя остальные настройки.
        """

        settings = self.load()

        settings[key] = value

        return self.save(settings)

    def reset(
        self,
    ) -> bool:
        """
        Возвращает настройки
        к значениям по умолчанию.
        """

        return self.save(self.defaults.copy())
