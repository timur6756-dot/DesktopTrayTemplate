from __future__ import annotations

import ctypes
from ctypes import wintypes

ERROR_ALREADY_EXISTS = 183


class SingleInstanceLock:
    """
    Windows named mutex.

    Не позволяет запустить второй экземпляр приложения.
    """

    def __init__(
        self,
        mutex_name: str,
    ) -> None:
        self.mutex_name = mutex_name
        self.handle: int | None = None

    def acquire(self) -> bool:
        """
        Возвращает True, если mutex успешно создан.

        Возвращает False, если приложение уже запущено.
        """

        kernel32 = ctypes.WinDLL(
            "kernel32",
            use_last_error=True,
        )

        create_mutex = kernel32.CreateMutexW
        create_mutex.argtypes = [
            wintypes.LPVOID,
            wintypes.BOOL,
            wintypes.LPCWSTR,
        ]
        create_mutex.restype = wintypes.HANDLE

        handle = create_mutex(
            None,
            False,
            self.mutex_name,
        )

        if not handle:
            raise ctypes.WinError(ctypes.get_last_error())

        if ctypes.get_last_error() == ERROR_ALREADY_EXISTS:
            kernel32.CloseHandle(handle)

            return False

        self.handle = handle

        return True

    def release(self) -> None:
        """Закрывает mutex."""

        if self.handle is None:
            return

        kernel32 = ctypes.WinDLL(
            "kernel32",
            use_last_error=True,
        )

        kernel32.CloseHandle(self.handle)

        self.handle = None

    def __enter__(
        self,
    ) -> SingleInstanceLock:
        if not self.acquire():
            raise RuntimeError("Another application instance is already running.")

        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ) -> None:
        self.release()
