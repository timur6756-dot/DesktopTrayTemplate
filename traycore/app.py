from __future__ import annotations

import logging
import threading
from collections.abc import Callable

from traycore.provider import DataProvider, ProviderSnapshot
from traycore.single_instance import SingleInstanceLock
from traycore.sleep import SleepDetector

SnapshotHandler = Callable[[ProviderSnapshot], None]
ErrorHandler = Callable[[Exception], None]


class Application:
    """
    Центральный координатор tray-приложения.

    Application:
    - получает данные от DataProvider;
    - хранит последний успешный снимок;
    - запускает фоновое обновление;
    - восстанавливает обновление после сна Windows;
    - передаёт снимок представлениям через callbacks;
    - корректно завершает фоновые потоки.

    Application не зависит от конкретной бизнес-логики
    и не обращается к GUI напрямую.
    """

    def __init__(
        self,
        app_name: str,
        provider: DataProvider,
        *,
        mutex_name: str | None = None,
        check_interval_seconds: float = 30.0,
        sleep_threshold_seconds: float = 90.0,
        on_snapshot: SnapshotHandler | None = None,
        on_error: ErrorHandler | None = None,
        logger: logging.Logger | None = None,
    ) -> None:

        if not app_name.strip():
            raise ValueError("app_name must not be empty.")

        if check_interval_seconds <= 0:
            raise ValueError("check_interval_seconds must be greater than zero.")

        self.app_name = app_name.strip()
        self.provider = provider

        self.check_interval_seconds = float(check_interval_seconds)

        self.on_snapshot = on_snapshot
        self.on_error = on_error

        self.logger = logger or logging.getLogger(self.app_name)

        resolved_mutex_name = mutex_name or f"{self.app_name}_SingleInstance"

        self.instance_lock = SingleInstanceLock(resolved_mutex_name)

        self.sleep_detector = SleepDetector(threshold_seconds=sleep_threshold_seconds)

        self.stop_event = threading.Event()
        self.refresh_event = threading.Event()

        self._thread: threading.Thread | None = None
        self._state_lock = threading.Lock()

        self._latest_snapshot: ProviderSnapshot | None = None
        self._running = False
        self._instance_acquired = False

    @property
    def is_running(self) -> bool:
        """
        Возвращает True, если приложение запущено.
        """

        return self._running

    @property
    def latest_snapshot(
        self,
    ) -> ProviderSnapshot | None:
        """
        Возвращает последний успешный снимок.

        Ссылка читается под блокировкой, чтобы
        основной и фоновый потоки не конфликтовали.
        """

        with self._state_lock:
            return self._latest_snapshot

    def acquire_single_instance(
        self,
    ) -> bool:
        """
        Пытается получить блокировку единственного экземпляра.

        Возвращает False, если приложение уже запущено.
        """

        if self._instance_acquired:
            return True

        acquired = self.instance_lock.acquire()

        self._instance_acquired = acquired

        return acquired

    def fetch_once(
        self,
    ) -> ProviderSnapshot | None:
        """
        Выполняет один синхронный запрос к DataProvider.

        При успехе:
        - сохраняет снимок;
        - вызывает on_snapshot;
        - возвращает снимок.

        При ошибке:
        - вызывает provider.on_error();
        - вызывает on_error;
        - не завершает приложение.
        """

        try:

            snapshot = self.provider.fetch()

            if not isinstance(
                snapshot,
                ProviderSnapshot,
            ):
                raise TypeError("DataProvider.fetch() must return ProviderSnapshot.")

        except Exception as error:

            self.logger.exception("Provider fetch failed.")

            fallback_snapshot: ProviderSnapshot | None = None

            try:
                fallback_snapshot = self.provider.on_error(error)

            except Exception:
                self.logger.exception("Provider on_error failed.")

            if fallback_snapshot is not None:

                if not isinstance(
                    fallback_snapshot,
                    ProviderSnapshot,
                ):
                    self.logger.error(
                        "DataProvider.on_error() returned " "an invalid value."
                    )

                else:
                    self._publish_snapshot(fallback_snapshot)

            if self.on_error is not None:

                try:
                    self.on_error(error)

                except Exception:
                    self.logger.exception("Application error callback failed.")

            return fallback_snapshot

        self._publish_snapshot(snapshot)

        return snapshot

    def _publish_snapshot(
        self,
        snapshot: ProviderSnapshot,
    ) -> None:
        """
        Сохраняет и публикует новый снимок.
        """

        with self._state_lock:
            self._latest_snapshot = snapshot

        if self.on_snapshot is None:
            return

        try:

            self.on_snapshot(snapshot)

        except Exception:

            self.logger.exception("Snapshot callback failed.")

    def request_refresh(
        self,
    ) -> None:
        """
        Запрашивает внеочередное обновление.

        Метод безопасно вызывается из другого потока,
        например из tray menu.
        """

        self.refresh_event.set()

    def start(
        self,
        *,
        fetch_immediately: bool = True,
    ) -> bool:
        """
        Запускает фоновый цикл обновления.

        Возвращает False, если уже работает
        другой экземпляр приложения.
        """

        if self._running:
            return True

        if not self.acquire_single_instance():
            return False

        self.stop_event.clear()
        self.refresh_event.clear()
        self.sleep_detector.reset()

        self._running = True

        if fetch_immediately:
            self.fetch_once()

        self._thread = threading.Thread(
            target=self._refresh_loop,
            daemon=True,
            name=f"{self.app_name}RefreshLoop",
        )

        self._thread.start()

        return True

    def _refresh_loop(
        self,
    ) -> None:
        """
        Универсальный фоновый цикл.

        Проверяет:
        - истечение интервала провайдера;
        - ручной запрос обновления;
        - пробуждение после сна Windows.
        """

        next_refresh_in = float(self.provider.refresh_interval_seconds)

        while not self.stop_event.is_set():

            sleep_result = self.sleep_detector.check()

            manual_refresh = self.refresh_event.is_set()

            if manual_refresh:
                self.refresh_event.clear()

            refresh_due = next_refresh_in <= 0

            if refresh_due or manual_refresh or sleep_result.resumed_from_sleep:

                snapshot = self.fetch_once()

                if snapshot is not None:
                    next_refresh_in = float(self.provider.refresh_interval_seconds)

                else:
                    # После ошибки пробуем снова
                    # через короткий контрольный интервал.
                    next_refresh_in = self.check_interval_seconds

            wait_seconds = min(
                self.check_interval_seconds,
                max(
                    next_refresh_in,
                    self.check_interval_seconds,
                ),
            )

            if self.stop_event.wait(wait_seconds):
                break

            if self.refresh_event.is_set():
                next_refresh_in = 0.0
                continue

            next_refresh_in -= wait_seconds

        self._running = False

    def stop(
        self,
        *,
        join_timeout_seconds: float = 2.0,
    ) -> None:
        """
        Останавливает приложение и освобождает mutex.
        """

        self.stop_event.set()
        self.refresh_event.set()

        thread = self._thread

        if (
            thread is not None
            and thread.is_alive()
            and thread is not threading.current_thread()
        ):
            thread.join(timeout=join_timeout_seconds)

        self._thread = None
        self._running = False

        if self._instance_acquired:

            self.instance_lock.release()
            self._instance_acquired = False

    def run_forever(
        self,
    ) -> bool:
        """
        Запускает приложение и блокирует текущий поток.

        Пока используется для консольных тестов.
        Позже GUI-слой будет управлять главным циклом.
        """

        if not self.start():
            return False

        try:

            while self.is_running:

                if self.stop_event.wait(0.5):
                    break

        except KeyboardInterrupt:

            self.logger.info("Application interrupted by user.")

        finally:

            self.stop()

        return True

    def __enter__(
        self,
    ) -> Application:

        if not self.start():
            raise RuntimeError("Another application instance is already running.")

        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ) -> None:

        self.stop()
