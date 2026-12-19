# Architecture Overview

## Status

Initial conceptual overview. Detailed technology and interface decisions remain unresolved.

## System model

Civilization Foundation consists of independently maintainable software components and a structured knowledge collection. The knowledge collection must remain accessible independently of the software that manages it.

## Component map

See `AI_CONTEXT/ARCHITECTURE.md` for the current conceptual layers and component responsibilities.

## Architectural constraints

- Offline access is a first-class requirement.
- Data formats and interfaces must be documented.
- AI and cloud services are optional.
- Components should be replaceable.
- Integrity, provenance, and licensing metadata must travel with preserved resources.
- A failure in an optional component should not make the knowledge corpus unreadable.

## Implementation status

This document does not establish that any software component has been implemented.
