# DesktopTrayTemplate

![Python](https://img.shields.io/badge/python-3.14-blue)
![Tests](https://img.shields.io/badge/tests-16%20passed-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

A reusable SDK (Software Development Kit — комплект средств разработки)
for building professional Windows System Tray applications.

DesktopTrayTemplate provides a clean, reusable architecture that eliminates
most of the infrastructure required by tray applications, allowing developers
to focus on application logic instead of boilerplate code.

---

# Why DesktopTrayTemplate?

DesktopTrayTemplate removes the repetitive infrastructure required by
Windows tray applications.

Instead of repeatedly implementing:

- tray icon management;
- background refresh;
- notifications;
- menus;
- sleep detection;
- single-instance protection;

developers can focus entirely on their business logic.

---

# Features

DesktopTrayTemplate provides reusable components for:

- Application Controllers (координаторы приложений)
- Background Data Providers (источники фоновых данных)
- Dynamic Tray Icons (динамические значки системного трея)
- Tray Menus (контекстные меню)
- Notifications (системные уведомления)
- Localization (локализация)
- Settings Storage (хранение настроек)
- Sleep Detection (обнаружение выхода компьютера из сна)
- Single-Instance Applications (защита от запуска нескольких экземпляров)

---

# Design Goals

DesktopTrayTemplate is built around several engineering principles:

- Clean Architecture (чистая архитектура)
- Small Public API (небольшой публичный API)
- Testability (пригодность к тестированию)
- Reusability (повторное использование компонентов)
- Backend Isolation (изоляция платформозависимой реализации)
- Composition over Inheritance (предпочтение композиции перед наследованием)
- Architecture before Code (сначала архитектура, затем код)

---

# Project Status

Current version:

**v0.1.0-alpha**

Current status:

- ✅ Core Architecture completed
- ✅ Application Controller completed
- ✅ Tray Framework completed
- ✅ Demo Application completed
- ✅ Public API established
- ✅ Unit Tests implemented
- 🚧 Python packaging in progress
- 🚧 Documentation in progress
- 🚧 Continuous Integration planned

---

# Quick Start

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\activate
```

Install development dependencies:

```powershell
python -m pip install -e ".[dev]"
```

Run all tests:

```powershell
python -m pytest
```

Launch the demo application:

```powershell
python -m template.main
```

---

# Minimal Example

Applications should derive from `BaseApplicationController`.

```python
from traycore import BaseApplicationController


class MyApplicationController(BaseApplicationController):
    ...
    

controller = MyApplicationController()

controller.run()
```

---

# Public API

Applications should import SDK components directly from the package.

```python
from traycore import (
    Application,
    BaseApplicationController,
    DataProvider,
    ProviderSnapshot,
    TrayView,
    MenuBuilder,
)
```

The public API is intentionally kept compact and stable.

---

# Architecture

DesktopTrayTemplate separates application logic from platform-specific implementation.

```text
Application
        │
        ▼
BaseApplicationController
        │
        ├──────────────┐
        ▼              ▼
Application        TrayView
        │              │
        └──────┬───────┘
               ▼
       PystrayBackend
               │
               ▼
    Windows System Tray
```

Additional architecture documentation:

```text
docs/adr/
ARCHITECTURE.md
```

---

# Project Structure

```text
DesktopTrayTemplate
│
├── traycore/
│
├── template/
│
├── tests/
│
├── docs/
│
├── requirements.txt
├── requirements-dev.txt
│
└── README.md
```

---

# Requirements

## Runtime

- Python 3.14
- Pillow >= 12.3.0
- pystray >= 0.19.5

## Development

- pytest >= 9.1.1
- build >= 1.2.2

---

# Testing

Run the complete test suite:

```powershell
python -m pytest
```

Current status:

```
15 tests passed
```

---

# Roadmap

Planned development:

- Application Settings
- Logging Framework
- Python Package Support
- GitHub Actions
- Plugin Architecture
- Cross-platform support
- Version 1.0 release

---

# Documentation

Project documentation includes:

- README.md
- ROADMAP.md
- ARCHITECTURE.md
- API.md
- DESIGN.md
- Architecture Decision Records (ADR)

---

# Philosophy

DesktopTrayTemplate is more than a reusable SDK.

It is also intended to serve as a reference architecture for building
small and medium-sized Windows System Tray applications.

The project emphasizes:

- simplicity;
- maintainability;
- extensibility;
- long-term architectural stability.

---

# License

Released under the MIT License.