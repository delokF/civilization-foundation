# Coding Standards

These standards establish defaults. A component may define stricter standards in its own documentation.

## General

- Prefer clarity and maintainability over cleverness.
- Use explicit names and small, cohesive modules.
- Avoid hidden global state and unnecessary abstraction.
- Handle errors explicitly; do not silently swallow failures.
- Validate untrusted input at system boundaries.
- Keep configuration separate from code.
- Avoid hard-coded credentials, machine-specific paths, and environment assumptions.

## Dependencies

- Add dependencies only when they provide clear value.
- Prefer maintained, well-documented projects with compatible licenses.
- Record why a significant dependency is needed.
- Pin or constrain versions using the ecosystem's standard mechanism.
- Review security advisories and transitive dependencies.

## Compatibility

- Document public interfaces.
- Treat data formats and schemas as versioned contracts.
- Avoid breaking changes without migration guidance.
- Keep import/export paths documented.

## Language-specific rules

Detailed language rules belong in the relevant component. Do not invent a repository-wide language or framework choice before it is approved.
