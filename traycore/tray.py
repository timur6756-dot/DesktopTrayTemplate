from __future__ import annotations

from collections.abc import Callable

from PIL import Image

from traycore.menu import MenuBuilder
from traycore.notifications import (
    Notification,
    NotificationService,
)
from traycore.provider import ProviderSnapshot
from traycore.tooltip import sanitize_tooltip

SnapshotIconFactory = Callable[
    [ProviderSnapshot],
    Image.Image,
]


class TrayView:
    """
    Toolkit-independent tray view state.

    A concrete backend will later connect this state
    to pystray or another system tray implementation.
    """

    def __init__(
        self,
        *,
        icon_factory: SnapshotIconFactory,
        menu: MenuBuilder | None = None,
        notification_service: NotificationService | None = None,
    ) -> None:
        self.icon_factory = icon_factory
        self.menu = menu or MenuBuilder()
        self.notification_service = notification_service

        self.snapshot: ProviderSnapshot | None = None
        self.icon: Image.Image | None = None
        self.tooltip = ""

    def update(
        self,
        snapshot: ProviderSnapshot,
    ) -> None:
        if not isinstance(snapshot, ProviderSnapshot):
            raise TypeError("snapshot must be ProviderSnapshot.")

        icon = self.icon_factory(snapshot)

        if not isinstance(icon, Image.Image):
            raise TypeError("icon_factory must return PIL.Image.Image.")

        self.snapshot = snapshot
        self.icon = icon.copy()

        tooltip_text = "\n".join(snapshot.tooltip_lines)

        self.tooltip = sanitize_tooltip(tooltip_text)

    def notify(
        self,
        title: str,
        message: str,
    ) -> None:
        if self.notification_service is None:
            return

        self.notification_service.send(
            Notification(
                title=title,
                message=message,
            )
        )
