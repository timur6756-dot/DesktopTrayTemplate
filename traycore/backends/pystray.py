from __future__ import annotations

import logging
from collections.abc import Callable

import pystray
from PIL import Image

from traycore.menu import MenuBuilder, MenuItem
from traycore.notifications import (
    Notification,
    NotificationService,
)
from traycore.tray import TrayView

from traycore.backend import TrayBackend

MenuErrorHandler = Callable[[Exception], None]


class PystrayNotificationService(
    NotificationService,
):
    """
    NotificationService implementation backed by pystray.
    """

    def __init__(
        self,
        icon_getter: Callable[
            [],
            pystray.Icon | None,
        ],
        logger: logging.Logger | None = None,
    ) -> None:
        self._icon_getter = icon_getter
        self._logger = logger or logging.getLogger(__name__)

    def send(
        self,
        notification: Notification,
    ) -> None:
        icon = self._icon_getter()

        if icon is None:
            return

        if not icon.HAS_NOTIFICATION:
            return

        try:
            icon.notify(
                notification.message,
                notification.title,
            )

        except Exception:
            self._logger.exception("Failed to display tray notification.")


class PystrayBackend(TrayBackend):
    """
    Adapter connecting the toolkit-independent TrayView
    to the pystray system-tray implementation.
    """

    def __init__(
        self,
        *,
        name: str,
        tray_view: TrayView,
        fallback_icon: Image.Image,
        fallback_title: str = "",
        on_menu_error: MenuErrorHandler | None = None,
        logger: logging.Logger | None = None,
    ) -> None:
        normalized_name = name.strip()

        if not normalized_name:
            raise ValueError("name must not be empty.")

        if not isinstance(
            fallback_icon,
            Image.Image,
        ):
            raise TypeError("fallback_icon must be PIL.Image.Image.")

        self.name = normalized_name
        self.tray_view = tray_view
        self.on_menu_error = on_menu_error

        self.logger = logger or logging.getLogger(f"{__name__}.{self.name}")

        self._icon: pystray.Icon | None = None
        self._fallback_icon = fallback_icon.copy()
        self._fallback_title = fallback_title

        self.notification_service = PystrayNotificationService(
            icon_getter=lambda: self._icon,
            logger=self.logger,
        )

        self.tray_view.notification_service = self.notification_service

    @property
    def icon(
        self,
    ) -> pystray.Icon | None:
        return self._icon

    def _report_menu_error(
        self,
        error: Exception,
    ) -> None:
        self.logger.exception(
            "Tray menu callback failed.",
            exc_info=error,
        )

        if self.on_menu_error is None:
            return

        try:
            self.on_menu_error(error)

        except Exception:
            self.logger.exception("Menu error handler failed.")

    def _wrap_callback(
        self,
        menu_item: MenuItem,
    ) -> Callable[
        [pystray.Icon, pystray.MenuItem],
        None,
    ]:
        def callback(
            icon: pystray.Icon,
            item: pystray.MenuItem,
        ) -> None:
            del icon
            del item

            try:
                menu_item.callback()

            except Exception as error:
                self._report_menu_error(error)

        return callback

    def _build_menu(
        self,
        menu: MenuBuilder,
    ) -> pystray.Menu:
        pystray_items = [
            pystray.MenuItem(
                item.text,
                self._wrap_callback(item),
                enabled=item.enabled,
                default=item.default,
            )
            for item in menu.items
        ]

        return pystray.Menu(*pystray_items)

    def _current_icon(
        self,
    ) -> Image.Image:
        if self.tray_view.icon is not None:
            return self.tray_view.icon.copy()

        return self._fallback_icon.copy()

    def _current_title(
        self,
    ) -> str:
        if self.tray_view.tooltip:
            return self.tray_view.tooltip

        return self._fallback_title

    def create_icon(
        self,
    ) -> pystray.Icon:
        """
        Creates the pystray icon once.

        Repeated calls return the existing instance.
        """

        if self._icon is not None:
            return self._icon

        self._icon = pystray.Icon(
            self.name,
            icon=self._current_icon(),
            title=self._current_title(),
            menu=self._build_menu(self.tray_view.menu),
        )

        return self._icon

    def synchronize(
        self,
    ) -> None:
        """
        Pushes the current TrayView state
        into the pystray icon.
        """

        icon = self._icon

        if icon is None:
            return

        icon.icon = self._current_icon()
        icon.title = self._current_title()
        icon.menu = self._build_menu(self.tray_view.menu)

        try:
            icon.update_menu()

        except Exception:
            self.logger.exception("Failed to update tray menu.")

    def run(
        self,
    ) -> None:
        """
        Starts the pystray Event Loop.
        """

        icon = self.create_icon()
        icon.run()

    def stop(
        self,
    ) -> None:
        """
        Stops the backend and releases the icon reference.
        """

        icon = self._icon

        if icon is None:
            return

        try:
            icon.stop()

        finally:
            self._icon = None
