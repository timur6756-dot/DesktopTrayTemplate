from __future__ import annotations

import logging

from template.controller import (
    DemoApplicationController,
)


def main() -> None:
    """
    Bootstrap (начальная инициализация)
    Demo Application (демонстрационного приложения).
    """

    logging.basicConfig(
        level=logging.INFO,
        format=("%(asctime)s " "%(levelname)s " "%(name)s: " "%(message)s"),
    )

    controller = DemoApplicationController()
    controller.run()


if __name__ == "__main__":
    main()
