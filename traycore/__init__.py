"""
DesktopTrayTemplate public API.
"""

from .app import Application
from .icons import load_icon
from .language import Translator
from .menu import MenuBuilder, MenuItem
from .notifications import Notification, NotificationService
from .provider import DataProvider, ProviderSnapshot
from .pystray_backend import (
    PystrayBackend,
    PystrayNotificationService,
)
from .settings import SettingsStore
from .single_instance import SingleInstanceLock
from .sleep import SleepCheckResult, SleepDetector
from .tooltip import sanitize_tooltip
from .tray import TrayView
from .controller import BaseApplicationController
from ._version import __version__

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
    "load_icon",
    "MenuItem",
    "MenuBuilder",
    "Notification",
    "NotificationService",
    "TrayView",
    "PystrayBackend",
    "PystrayNotificationService",
    "BaseApplicationController",
    "__version__",
]
