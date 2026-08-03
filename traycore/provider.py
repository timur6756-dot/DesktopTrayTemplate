from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass(slots=True)
class ProviderSnapshot:
    """
    Универсальный снимок данных для tray-приложения.

    Конкретный проект может использовать поле data
    для собственных дополнительных значений.
    """

    primary_text: str
    secondary_text: str = ""
    tooltip_lines: list[str] = field(default_factory=list)
    updated_at: datetime = field(default_factory=datetime.now)
    data: dict[str, Any] = field(default_factory=dict)


class DataProvider(ABC):
    """
    Базовый интерфейс источника данных.

    Конкретное приложение реализует этот класс
    и передаёт его в инфраструктуру traycore.
    """

    @property
    @abstractmethod
    def provider_name(self) -> str:
        """
        Короткое техническое имя провайдера.

        Примеры:
        ElectricityProvider
        LuminorRateProvider
        WeatherProvider
        """
        raise NotImplementedError

    @property
    @abstractmethod
    def refresh_interval_seconds(self) -> int:
        """
        Обычный интервал обновления данных.
        """
        raise NotImplementedError

    @abstractmethod
    def fetch(self) -> ProviderSnapshot:
        """
        Получает свежие данные.

        Метод не должен изменять GUI напрямую.
        Он только возвращает новый снимок данных.
        """
        raise NotImplementedError

    def on_error(
        self,
        error: Exception,
    ) -> ProviderSnapshot | None:
        """
        Необязательная обработка ошибки.

        По умолчанию возвращает None,
        чтобы traycore сохранил предыдущий снимок.
        """

        return None
