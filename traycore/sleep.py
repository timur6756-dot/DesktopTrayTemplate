from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class SleepCheckResult:
    """
    Результат проверки временного разрыва.

    resumed_from_sleep:
        True, если между двумя проверками прошло
        заметно больше времени, чем ожидалось.

    elapsed_seconds:
        Фактический интервал между проверками.
    """

    resumed_from_sleep: bool
    elapsed_seconds: float


class SleepDetector:
    """
    Универсальный детектор сна или гибернации Windows.

    Он не использует Windows API напрямую.
    Вместо этого сравнивает фактический интервал
    между последовательными проверками времени.
    """

    def __init__(
        self,
        threshold_seconds: float = 90.0,
    ) -> None:
        if threshold_seconds <= 0:
            raise ValueError("threshold_seconds must be greater than zero.")

        self.threshold_seconds = threshold_seconds
        self._last_check = datetime.now()

    def reset(self) -> None:
        """
        Сбрасывает внутреннюю точку отсчёта.
        """

        self._last_check = datetime.now()

    def check(
        self,
        now: datetime | None = None,
    ) -> SleepCheckResult:
        """
        Проверяет, был ли длительный временной разрыв.

        Параметр now можно передать вручную,
        что удобно для автоматических тестов.
        """

        current_time = now or datetime.now()

        elapsed_seconds = (current_time - self._last_check).total_seconds()

        resumed_from_sleep = elapsed_seconds > self.threshold_seconds

        self._last_check = current_time

        return SleepCheckResult(
            resumed_from_sleep=resumed_from_sleep,
            elapsed_seconds=elapsed_seconds,
        )
