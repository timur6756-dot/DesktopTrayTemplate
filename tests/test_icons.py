from pathlib import Path

import pytest

from traycore.icons import load_icon


def test_missing_icon():
    with pytest.raises(FileNotFoundError):
        load_icon("missing_icon.png")
