from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

MenuCallback = Callable[[], None]


@dataclass(slots=True, frozen=True)
class MenuItem:
    """
    Universal tray menu item.
    """

    text: str
    callback: MenuCallback
    enabled: bool = True
    default: bool = False


class MenuBuilder:
    """
    Collects menu items independently of the GUI toolkit.
    """

    def __init__(self) -> None:
        self._items: list[MenuItem] = []

    def add(
        self,
        text: str,
        callback: MenuCallback,
        *,
        enabled: bool = True,
        default: bool = False,
    ) -> "MenuBuilder":

        self._items.append(
            MenuItem(
                text=text,
                callback=callback,
                enabled=enabled,
                default=default,
            )
        )

        return self

    @property
    def items(self) -> tuple[MenuItem, ...]:
        return tuple(self._items)
