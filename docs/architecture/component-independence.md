# Component Independence

## Objective

A component should be understandable, testable, and replaceable without requiring the entire ecosystem to be operational.

## Requirements

1. Declare purpose and scope.
2. Document public interfaces and data contracts.
3. Declare required and optional dependencies.
4. Avoid undocumented access to another component's internal state.
5. Support export of owned data in documented formats.
6. Define failure behavior when optional dependencies are unavailable.
7. Define version compatibility and migration behavior.
8. Include independent tests where practical.

## Dependency direction

Prefer dependencies on stable contracts rather than implementation details. Avoid circular dependencies. Shared contracts should be small and governed.

## Independence test

Ask: can a user still inspect, export, validate, and preserve the component's essential data if its UI, network service, or AI integration is unavailable?

If not, document the limitation and a mitigation plan.
