# DesktopTrayTemplate Public API

## Purpose

This document defines the public API of DesktopTrayTemplate.

Only the classes and methods described here are intended for use by applications.

Everything else is considered an internal implementation detail.

---

# Public classes

## Application

Coordinates the lifecycle of the tray application.

Responsibilities:

- starts the application;
- requests data from the provider;
- updates the tray;
- opens and updates the panel;
- handles background refresh;
- handles recovery after Windows sleep;
- shuts down the application.

---

## DataProvider

Supplies application-specific data.

The provider:

- contains business logic;
- performs synchronous data retrieval;
- does not create threads;
- does not access GUI objects;
- returns a complete `ProviderSnapshot`.

---

## ProviderSnapshot

Contains one complete immutable state of the application.

The snapshot is passed from `DataProvider` to `Application`, `TrayView` and `PanelView`.

---

## TrayView

Displays:

- tray icon;
- icon text;
- tooltip;
- context menu.

---

## PanelView

Displays the detailed application window.

The panel receives a `ProviderSnapshot` and renders it.

---

# Lifecycle

```text
Application starts
        ↓
Single-instance lock acquired
        ↓
Provider.fetch()
        ↓
ProviderSnapshot created
        ↓
TrayView updated
        ↓
Background refresh loop starts
        ↓
User opens PanelView
        ↓
PanelView receives latest snapshot
        ↓
Application shuts down
```

---

# Dependency direction

```text
Application code
        ↓
traycore public API
        ↓
traycore internal implementation
```

`traycore` must never import application-specific modules.

---

# Threading rules

- `DataProvider` is synchronous.
- `DataProvider` does not create threads.
- Background scheduling belongs to `Application`.
- GUI updates must run in the appropriate GUI thread.
- Exceptions from `DataProvider` must not terminate background loops.

---

# Stability

Public API changes require a version change of DesktopTrayTemplate.

Internal implementation may change without affecting applications.