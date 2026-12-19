# Testing and Validation

## Principles

Tests should verify observable behavior and important data contracts. A passing test suite does not prove the absence of defects.

## Validation categories

- Unit tests for isolated logic.
- Integration tests for component boundaries.
- Schema validation for machine-readable documents.
- Compatibility tests for import/export and version transitions.
- Offline tests for workflows expected to work without network access.
- Security checks appropriate to the component.
- Documentation and link checks where practical.

## Test reporting

For each task, report:
- exact command;
- execution environment when relevant;
- passed and failed counts;
- skipped tests;
- warnings and known gaps.

If a test was not run, say so. Do not infer success from a previous run or another machine.

## Data validation

Reject malformed data with actionable errors. Preserve unknown fields only when the relevant format explicitly permits it. Avoid silently coercing values in ways that could corrupt preserved knowledge.
