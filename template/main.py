from __future__ import annotations

import logging

from traycore.app import Application
from traycore.provider import ProviderSnapshot
from template.data_provider import DemoProvider


def handle_snapshot(
    snapshot: ProviderSnapshot,
) -> None:
    print(
        "Snapshot:",
        snapshot.primary_text,
        "|",
        snapshot.secondary_text,
    )


def handle_error(
    error: Exception,
) -> None:
    print(
        "Provider error:",
        error,
    )


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format=("%(asctime)s " "%(levelname)s " "%(name)s: " "%(message)s"),
    )

    provider = DemoProvider()

    application = Application(
        app_name="DesktopTrayTemplateDemo",
        provider=provider,
        check_interval_seconds=1,
        sleep_threshold_seconds=10,
        on_snapshot=handle_snapshot,
        on_error=handle_error,
    )

    started = application.run_forever()

    if not started:
        print("Another application instance " "is already running.")


if __name__ == "__main__":
    main()
