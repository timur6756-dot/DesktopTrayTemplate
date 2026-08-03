# DesktopTrayTemplate Architecture

## Goal

DesktopTrayTemplate is a reusable framework for Windows tray applications.

The framework provides infrastructure only.

Business logic belongs to the application.

---

# Core Principles

## 1. Separation of concerns

traycore never contains application-specific logic.

Examples of application logic:

- electricity prices
- currency rates
- weather
- stocks
- crypto

Examples of infrastructure:

- tray icon
- panel
- settings
- localization
- sleep recovery
- single instance
- background scheduler

---

## 2. Provider model

Every application implements one DataProvider.

```
DataProvider
        │
        ▼
ProviderSnapshot
        │
        ▼
traycore
```

The provider supplies data.

traycore displays it.

---

## 3. Dependency inversion

Applications depend on traycore.

traycore never depends on applications.

---

## 4. No business imports

traycore never imports:

- electricity
- luminor
- weather

Applications import traycore.

Never the opposite.

---

## 5. Provider is synchronous

Provider does not create threads.

Provider only implements:

- fetch()

All scheduling belongs to traycore.

---

## 6. Snapshot is immutable

Provider returns a complete snapshot.

GUI never reads provider internals.

---

## 7. Dependency Injection

Objects are passed explicitly.

Avoid global state.

---

## 8. Localization

traycore is language-independent.

Applications provide translations.

---

## 9. Testability

Core modules must work without GUI.

Examples:

- SettingsStore
- SleepDetector
- Translator

---

## 10. Versioning

DesktopTrayTemplate has its own version.

Applications have independent versions.