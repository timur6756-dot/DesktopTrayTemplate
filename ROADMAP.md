# ADR-0001 — Provider Pattern

## Status

Accepted

## Date

2026-08-04

## Context

DesktopTrayTemplate is a reusable framework for Windows tray applications.

Different applications require different business logic, for example:

- electricity prices;
- currency exchange rates;
- weather;
- system monitoring.

The framework itself must remain completely independent from application-specific logic.

## Decision

DesktopTrayTemplate uses the Provider pattern.

Each application implements its own `DataProvider`.

The framework communicates only through the public `ProviderSnapshot` interface.

## Alternatives

### MVC

Rejected.

MVC introduces tighter coupling between business logic and presentation than required for this framework.

### MVVM

Rejected.

MVVM adds complexity that is unnecessary for small tray applications.

## Consequences

### Positive

- Clear separation of responsibilities.
- Business logic is isolated from infrastructure.
- Providers are easy to test.
- New applications require minimal framework changes.

### Negative

- Every application must implement its own provider.

## Related documents

- API.md
- ARCHITECTURE.md
- DESIGN.md