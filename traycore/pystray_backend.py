"""
Backward compatibility layer.

This module is deprecated.
Use traycore.backends.pystray instead.
"""

from .backends.pystray import (
    PystrayBackend,
    PystrayNotificationService,
)

__all__ = [
    "PystrayBackend",
    "PystrayNotificationService",
]
