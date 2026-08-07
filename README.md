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

---

# Developer Environment

DesktopTrayTemplate includes a Windows developer launcher that prepares
the local development environment automatically.

To start the development environment simply run:

```text
Start-Dev.bat
```

The launcher automatically:

- opens Windows PowerShell;
- activates the Python virtual environment;
- switches to the project root;
- verifies that Python and Git are available;
- displays Python, Git and current branch information;
- shows the current Git working tree status;
- performs a safe `git fetch`;
- opens (or reuses) the project in Visual Studio Code;
- provides helper commands for everyday development.

## Common Commands

### Git

```text
gs          git status
gss         git status --short
ga          git add
gaa         git add --all
gc          git commit
gcm         git commit -m
gp          git push
gpl         git pull
gf          git fetch
gb          git branch
gco         git checkout
gsw         git switch
gl          git log --oneline --graph --decorate -20
gla         git log --oneline --graph --decorate --all -30
gd          git diff
gds         git diff --staged
```

### Python

```text
py          python
pipi        python -m pip install
pipu        python -m pip install --upgrade
piplist     python -m pip list
pipout      python -m pip list --outdated
```

### Testing

```text
test        python -m pytest
testv       python -m pytest -v
testq       python -m pytest -q
testfail    python -m pytest -x -v
```

### Project

```text
root        return to the project root
venv        display the active virtual environment
treep       show the project directory tree
ll          list directory contents
clsdev      clear the screen and return to the project root
codehere    open the project in Visual Studio Code
codereload  reuse the current Visual Studio Code window
devhelp     display all available helper commands
```

The developer launcher is intended for contributors working on
DesktopTrayTemplate itself. Applications that use DesktopTrayTemplate as
an SDK do not require these scripts.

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
16 tests passed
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