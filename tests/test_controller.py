from PIL import Image

from template.controller import (
    DemoApplicationController,
)
from traycore import ProviderSnapshot


def test_controller_initialization():
    controller = DemoApplicationController()

    controller.initialize()

    assert controller.provider is not None
    assert controller.tray_view is not None
    assert controller.backend is not None
    assert controller.application is not None


def test_controller_initialization_is_idempotent():
    controller = DemoApplicationController()

    controller.initialize()

    first_application = controller.application
    first_backend = controller.backend

    controller.initialize()

    assert controller.application is first_application
    assert controller.backend is first_backend


def test_controller_updates_tray_snapshot():
    controller = DemoApplicationController()

    controller.initialize()

    snapshot = ProviderSnapshot(
        primary_text="12:34:56",
        tooltip_lines=[
            "Demo",
            "Updated",
        ],
    )

    controller._handle_snapshot(snapshot)

    assert controller.tray_view is not None
    assert controller.tray_view.snapshot is snapshot
    assert controller.tray_view.icon is not None
    assert isinstance(
        controller.tray_view.icon,
        Image.Image,
    )
