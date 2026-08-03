from PIL import Image

from traycore.menu import MenuBuilder
from traycore.notifications import (
    Notification,
    NotificationService,
)
from traycore.provider import ProviderSnapshot
from traycore.tray import TrayView


class FakeNotificationService(
    NotificationService,
):
    def __init__(self) -> None:
        self.notifications: list[Notification] = []

    def send(
        self,
        notification: Notification,
    ) -> None:
        self.notifications.append(notification)


def make_icon(
    snapshot: ProviderSnapshot,
) -> Image.Image:
    return Image.new(
        "RGBA",
        (64, 64),
        "white",
    )


def test_tray_update():
    tray = TrayView(
        icon_factory=make_icon,
    )

    snapshot = ProviderSnapshot(
        primary_text="12.34",
        tooltip_lines=[
            "Demo",
            "Value: 12.34",
        ],
    )

    tray.update(snapshot)

    assert tray.snapshot is snapshot
    assert tray.icon is not None
    assert tray.icon.size == (64, 64)
    assert tray.tooltip == "Demo Value: 12.34"


def test_tray_menu():
    menu = MenuBuilder().add(
        "Exit",
        lambda: None,
    )

    tray = TrayView(
        icon_factory=make_icon,
        menu=menu,
    )

    assert len(tray.menu.items) == 1
    assert tray.menu.items[0].text == "Exit"


def test_tray_notification():
    service = FakeNotificationService()

    tray = TrayView(
        icon_factory=make_icon,
        notification_service=service,
    )

    tray.notify(
        "Title",
        "Message",
    )

    assert service.notifications == [
        Notification(
            title="Title",
            message="Message",
        )
    ]
