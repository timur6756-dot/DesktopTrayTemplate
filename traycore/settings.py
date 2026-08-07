from __future__ import annotations

import json
import os

from pathlib import Path
from typing import Any


class SettingsStore:
    """
    Universal application settings storage.

    By default settings are stored in:

    %APPDATA%\\<app_name>\\settings.json

    A custom directory may be supplied explicitly.
    """

    def __init__(
        self,
        app_name: str,
        defaults: dict[str, Any] | None = None,
        *,
        directory: str | Path | None = None,
    ) -> None:
        if not app_name.strip():
            raise ValueError("app_name must not be empty.")

        self.app_name = app_name.strip()
        self.defaults = defaults.copy() if defaults is not None else {}

        if directory is None:
            self.directory = self._get_default_settings_directory()
        else:
            self.directory = Path(directory)

        self.directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.path = self.directory / "settings.json"

    def _get_default_settings_directory(
        self,
    ) -> Path:
        """
        Returns the default application settings directory.

        Primary:
        %APPDATA%\\<app_name>

        Fallback:
        ~/.<app_name>
        """

        appdata = os.environ.get("APPDATA")

        if appdata:
            return Path(appdata) / self.app_name

        return Path.home() / f".{self.app_name}"

    def load(
        self,
    ) -> dict[str, Any]:
        """
        Loads settings.

        If the settings file does not exist or cannot be read,
        returns a copy of the default settings.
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

        if not isinstance(loaded, dict):
            return result

        result.update(loaded)

        return result

    def save(
        self,
        settings: dict[str, Any],
    ) -> bool:
        """
        Saves settings.

        Returns True on success and False on write failure.
        """

        if not isinstance(settings, dict):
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
        Returns a single setting value.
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
        Saves one setting while preserving the others.
        """

        settings = self.load()
        settings[key] = value

        return self.save(settings)

    def reset(
        self,
    ) -> bool:
        """
        Restores default settings.
        """

        return self.save(self.defaults.copy())
