# DesktopTrayTemplate

![Python](https://img.shields.io/badge/python-3.14-blue)
![Tests](https://img.shields.io/badge/tests-2%20passed-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

## Architecture Decisions

Architecture Decision Records (ADR) are stored in:

```text
docs/adr/
```

## Public API

Applications should import framework classes directly from the package:

```python
from traycore import (
    Application,
    DataProvider,
    ProviderSnapshot,
)
```

## Requirements

### Runtime

- Pillow >= 12.3.0

### Development

- pytest >= 9.1.1