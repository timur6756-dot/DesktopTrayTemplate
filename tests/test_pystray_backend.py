from PIL import Image

from traycore.menu import MenuBuilder
from traycore.pystray_backend import (
    PystrayBackend,
)
from traycore.tray import TrayView


def make_icon():
    return Image.new(
        "RGBA",
        (64, 64),
        "white",
    )


def test_backend_creates_icon():
    tray = TrayView(
        icon_factory=lambda snapshot: make_icon(),
        menu=MenuBuilder(),
    )

    backend = PystrayBackend(
        name="TestTray",
        tray_view=tray,
        fallback_icon=make_icon(),
        fallback_title="Test",
    )

    icon = backend.create_icon()

    assert icon.name == "TestTray"
    assert icon.title == "Test"
    assert icon.icon.size == (64, 64)


def test_backend_builds_menu():
    called = False

    def callback():
        nonlocal called
        called = True

    menu = (
        MenuBuilder()
        .add(
            "Open",
            callback,
            default=True,
        )
        .add(
            "Exit",
            callback,
        )
    )

    tray = TrayView(
        icon_factory=lambda snapshot: make_icon(),
        menu=menu,
    )

    backend = PystrayBackend(
        name="TestTray",
        tray_view=tray,
        fallback_icon=make_icon(),
    )

    icon = backend.create_icon()

    assert len(icon.menu.items) == 2
    assert icon.menu.items[0].text == "Open"
    assert icon.menu.items[0].default is True


def test_backend_stop_without_run():
    tray = TrayView(
        icon_factory=lambda snapshot: make_icon(),
    )

    backend = PystrayBackend(
        name="TestTray",
        tray_view=tray,
        fallback_icon=make_icon(),
    )

    backend.stop()


def test_create_icon_is_idempotent():
    tray = TrayView(
        icon_factory=lambda snapshot: make_icon(),
    )

    backend = PystrayBackend(
        name="TestTray",
        tray_view=tray,
        fallback_icon=make_icon(),
    )

    first = backend.create_icon()
    second = backend.create_icon()

    assert first is second


def test_menu_callback_error_is_handled():
    errors: list[Exception] = []

    def failing_callback():
        raise RuntimeError("Menu failed")

    menu = MenuBuilder().add(
        "Fail",
        failing_callback,
    )

    tray = TrayView(
        icon_factory=lambda snapshot: make_icon(),
        menu=menu,
    )

    backend = PystrayBackend(
        name="TestTray",
        tray_view=tray,
        fallback_icon=make_icon(),
        on_menu_error=errors.append,
    )

    wrapped_callback = backend._wrap_callback(menu.items[0])

    wrapped_callback(
        backend.create_icon(),
        backend.create_icon().menu.items[0],
    )

    assert len(errors) == 1
    assert isinstance(
        errors[0],
        RuntimeError,
    )
