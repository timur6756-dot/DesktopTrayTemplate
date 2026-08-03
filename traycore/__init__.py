"""
DesktopTrayTemplate public API.
"""

from .app import Application
from .language import Translator
from .provider import (
    DataProvider,
    ProviderSnapshot,
)
from .settings import SettingsStore
from .single_instance import SingleInstanceLock
from .sleep import (
    SleepCheckResult,
    SleepDetector,
)
from .tooltip import sanitize_tooltip

__all__ = [
    "Application",
    "DataProvider",
    "ProviderSnapshot",
    "SettingsStore",
    "SingleInstanceLock",
    "SleepDetector",
    "SleepCheckResult",
    "Translator",
    "sanitize_tooltip",
]
