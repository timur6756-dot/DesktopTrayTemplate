from __future__ import annotations

from datetime import datetime

from traycore.provider import (
    DataProvider,
    ProviderSnapshot,
)


class DemoProvider(DataProvider):

    @property
    def provider_name(self) -> str:
        return "DemoProvider"

    @property
    def refresh_interval_seconds(self) -> int:
        return 5

    def fetch(self) -> ProviderSnapshot:
        now = datetime.now()

        return ProviderSnapshot(
            primary_text=now.strftime("%H:%M:%S"),
            secondary_text="DesktopTrayTemplate",
            tooltip_lines=[
                "Demo provider",
                f"Updated: {now:%H:%M:%S}",
            ],
            data={
                "timestamp": now.isoformat(),
            },
        )
