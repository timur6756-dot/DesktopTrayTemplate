# ADR-0001 — Provider Pattern

## Status

Accepted

## Date

2026-08-04

## Context

DesktopTrayTemplate is intended to be a reusable framework for Windows tray
applications.

Different applications require different business logic:

- electricity prices;
- currency exchange rates;
- weather;
- system monitoring;
- other data sources.

The framework itself must remain independent from application-specific logic.

## Decision

The framework uses the Provider pattern.

Each application implements its own `DataProvider`.

The framework communicates only through the public `ProviderSnapshot` API.

## Alternatives considered

### MVC

Rejected.

MVC couples the model more tightly to the presentation layer than required for
this framework.

### MVVM

Rejected.

MVVM introduces additional complexity without providing significant benefits for
small desktop tray applications.

## Consequences

Positive:

- business logic is isolated;
- framework remains reusable;
- providers are easy to test;
- applications remain small.

Negative:

- applications must implement a provider class.

## Related documents

- API.md
- ARCHITECTURE.md