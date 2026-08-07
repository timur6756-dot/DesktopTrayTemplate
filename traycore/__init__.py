"""
DesktopTrayTemplate public API.
"""

from .app import Application
from .backend import TrayBackend
from .controller import BaseApplicationController
from .icons import load_icon
from .language import Translator
from .menu import MenuBuilder, MenuItem
from .notifications import Notification, NotificationService
from .provider import DataProvider, ProviderSnapshot
from .settings import SettingsStore
from .single_instance import SingleInstanceLock
from .sleep import SleepCheckResult, SleepDetector
from .tray import TrayView
from ._version import __version__

__all__ = [
    "Application",
    "BaseApplicationController",
    "DataProvider",
    "ProviderSnapshot",
    "TrayBackend",
    "TrayView",
    "MenuBuilder",
    "MenuItem",
    "Notification",
    "NotificationService",
    "SettingsStore",
    "SingleInstanceLock",
    "SleepDetector",
    "SleepCheckResult",
    "Translator",
    "load_icon",
    "__version__",
]
