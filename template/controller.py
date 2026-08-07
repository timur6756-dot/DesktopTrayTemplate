from __future__ import annotations

from PIL import Image, ImageDraw, ImageFont

from template.data_provider import DemoProvider
from traycore import (
    DataProvider,
    MenuBuilder,
    ProviderSnapshot,
)
from traycore.backend import TrayBackend
from traycore.backends import PystrayBackend
from traycore.controller import BaseApplicationController
from traycore.tray import TrayView


class DemoApplicationController(
    BaseApplicationController,
):
    """
    Controller for the reference Demo Application.
    """

    app_name = "DesktopTrayTemplateDemo"
    fallback_title = "DesktopTrayTemplate Demo"

    check_interval_seconds = 1.0
    sleep_threshold_seconds = 10.0

    def build_provider(
        self,
    ) -> DataProvider:
        return DemoProvider()

    def build_menu(
        self,
    ) -> MenuBuilder:
        return (
            MenuBuilder()
            .add(
                "Refresh",
                self.request_refresh,
                default=True,
            )
            .add(
                "Show Notification",
                self._show_demo_notification,
            )
            .add(
                "Exit",
                self.stop,
            )
        )

    def build_backend(
        self,
        tray_view: TrayView,
    ) -> TrayBackend:
        return PystrayBackend(
            name=self.app_name,
            tray_view=tray_view,
            fallback_icon=self.create_icon(None),
            fallback_title=self.fallback_title,
            logger=self.logger,
        )

    def _show_demo_notification(
        self,
    ) -> None:
        self.show_notification(
            "DesktopTrayTemplate",
            "Demo Application is running.",
        )

    def create_icon(
        self,
        snapshot: ProviderSnapshot | None,
    ) -> Image.Image:
        image = Image.new(
            "RGBA",
            (64, 64),
            "white",
        )

        draw = ImageDraw.Draw(image)

        try:
            font = ImageFont.truetype(
                "arialbd.ttf",
                18,
            )

        except OSError:
            font = ImageFont.load_default()

        if snapshot is None:
            text = "DT"
        else:
            text = snapshot.primary_text[-5:]

        bounding_box = draw.textbbox(
            (0, 0),
            text,
            font=font,
        )

        text_width = bounding_box[2] - bounding_box[0]
        text_height = bounding_box[3] - bounding_box[1]

        x = (64 - text_width) // 2
        y = (64 - text_height) // 2 - 2

        draw.rounded_rectangle(
            (2, 2, 61, 61),
            radius=10,
            outline="black",
            width=2,
        )

        draw.text(
            (x, y),
            text,
            font=font,
            fill="black",
        )

        return image
