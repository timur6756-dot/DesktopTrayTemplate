from __future__ import annotations

import logging
from abc import ABC, abstractmethod

from PIL import Image

from traycore.app import Application
from traycore.backend import TrayBackend
from traycore.menu import MenuBuilder
from traycore.provider import (
    DataProvider,
    ProviderSnapshot,
)
from traycore.tray import TrayView


class BaseApplicationController(ABC):
    """
    Base controller coordinating a tray application.

    Subclasses provide application-specific components:
    Provider, Menu, Icon Factory and Backend.
    """

    app_name = "DesktopTrayApplication"
    fallback_title = "Desktop Tray Application"

    check_interval_seconds = 30.0
    sleep_threshold_seconds = 90.0

    def __init__(
        self,
        logger: logging.Logger | None = None,
    ) -> None:
        self.logger = logger or logging.getLogger(self.app_name)

        self.provider: DataProvider | None = None
        self.tray_view: TrayView | None = None
        self.backend: TrayBackend | None = None
        self.application: Application | None = None

        self._initialized = False

    @abstractmethod
    def build_provider(
        self,
    ) -> DataProvider:
        """
        Creates the application-specific Provider.
        """
        raise NotImplementedError

    @abstractmethod
    def build_menu(
        self,
    ) -> MenuBuilder:
        """
        Creates the application-specific Menu.
        """
        raise NotImplementedError

    @abstractmethod
    def create_icon(
        self,
        snapshot: ProviderSnapshot | None,
    ) -> Image.Image:
        """
        Creates the tray icon for the current Snapshot.
        """
        raise NotImplementedError

    @abstractmethod
    def build_backend(
        self,
        tray_view: TrayView,
    ) -> TrayBackend:
        """
        Creates the platform-specific tray backend.

        The controller depends only on TrayBackend.
        Concrete subclasses decide which backend implementation
        should be used.
        """
        raise NotImplementedError

    def initialize(
        self,
    ) -> None:
        """
        Creates and connects all application components.

        Repeated calls do nothing.
        """

        if self._initialized:
            return

        self.provider = self.build_provider()

        self.tray_view = TrayView(
            icon_factory=self.create_icon,
            menu=self.build_menu(),
        )

        self.backend = self.build_backend(
            self.tray_view,
        )

        self.application = Application(
            app_name=self.app_name,
            provider=self.provider,
            check_interval_seconds=self.check_interval_seconds,
            sleep_threshold_seconds=self.sleep_threshold_seconds,
            on_snapshot=self._handle_snapshot,
            on_error=self._handle_error,
            logger=self.logger,
        )

        self._initialized = True

    def _handle_snapshot(
        self,
        snapshot: ProviderSnapshot,
    ) -> None:
        """
        Updates TrayView and synchronizes Backend.
        """

        if self.tray_view is None or self.backend is None:
            return

        self.tray_view.update(snapshot)
        self.backend.synchronize()

    def _handle_error(
        self,
        error: Exception,
    ) -> None:
        """
        Records Provider errors.
        """

        self.logger.error(
            "Provider error: %s",
            error,
        )

    def request_refresh(
        self,
    ) -> None:
        """
        Requests an immediate data refresh.
        """

        if self.application is not None:
            self.application.request_refresh()

    def show_notification(
        self,
        title: str,
        message: str,
    ) -> None:
        """
        Displays a system notification.
        """

        if self.tray_view is not None:
            self.tray_view.notify(
                title,
                message,
            )

    def run(
        self,
    ) -> bool:
        """
        Initializes and starts the application.

        Returns False if another instance is running.
        """

        self.initialize()

        if self.application is None or self.backend is None:
            raise RuntimeError("Controller initialization failed.")

        if not self.application.start():
            self.logger.warning("Another application instance is already running.")
            return False

        try:
            self.backend.run()

        finally:
            self.stop()

        return True

    def stop(
        self,
    ) -> None:
        """
        Stops Backend and Application.
        """

        if self.backend is not None:
            self.backend.stop()

        if self.application is not None:
            self.application.stop()
