from __future__ import annotations

from abc import ABC, abstractmethod


class TrayBackend(ABC):
    """
    Toolkit-independent tray backend interface.

    Concrete backends are responsible for connecting
    TrayView state to a platform-specific tray implementation.
    """

    @abstractmethod
    def synchronize(self) -> None:
        """
        Synchronize the current TrayView state with the backend.
        """
        raise NotImplementedError

    @abstractmethod
    def run(self) -> None:
        """
        Start the backend event loop.
        """
        raise NotImplementedError

    @abstractmethod
    def stop(self) -> None:
        """
        Stop the backend.
        """
        raise NotImplementedError
