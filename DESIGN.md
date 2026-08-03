# DesktopTrayTemplate Design Guidelines

## Purpose

This document defines coding conventions and design rules for DesktopTrayTemplate.

These rules are intended to keep the framework consistent, maintainable and easy to extend.

---

# General principles

- Prefer readability over cleverness.
- Keep modules small.
- One responsibility per class.
- One responsibility per function.
- Avoid hidden side effects.
- Avoid global state.

---

# Naming

Classes

- PascalCase

Example

```python
Application
TrayView
SettingsStore
SleepDetector
```

Functions

- snake_case

Example

```python
load_settings()
update_snapshot()
refresh_data()
```

Variables

- snake_case

Constants

- UPPER_CASE

---

# Imports

Standard library

↓

Third-party libraries

↓

traycore modules

↓

Application modules

Never use wildcard imports.

---

# Type hints

All public methods must include type annotations.

Example

```python
def fetch() -> ProviderSnapshot:
```

---

# Exceptions

Raise exceptions only for exceptional situations.

Recoverable errors should return safe values whenever possible.

---

# Threading

Background threads belong only to the framework.

Business logic must remain synchronous.

---

# GUI

Business logic must never manipulate GUI objects directly.

GUI receives immutable snapshots.

---

# Configuration

Configuration should be stored outside source code whenever practical.

User settings belong in the application data directory.

---

# Testing

Every infrastructure module should be testable without a GUI.

---

# Logging

Framework components should use structured logging.

Applications decide where logs are written.

---

# Versioning

Public API follows Semantic Versioning.

Internal implementation may evolve without breaking compatible applications.