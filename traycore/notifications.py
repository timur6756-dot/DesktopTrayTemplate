from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class Notification:
    title: str
    message: str


class NotificationService:
    """
    Toolkit-independent notification interface.

    Concrete tray backends may override send().
    """

    def send(
        self,
        notification: Notification,
    ) -> None:
        raise NotImplementedError
