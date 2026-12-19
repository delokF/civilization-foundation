# Architecture

**Status:** Initial architectural direction. Detailed interfaces remain subject to review.

## 1. Architectural goals

The system should be modular, portable, inspectable, resilient, and usable offline. Components should communicate through documented interfaces and exchange data in documented formats.

## 2. Conceptual layers

1. **Knowledge layer:** content, references, metadata, taxonomies, and educational structures.
2. **Storage layer:** local files, databases, indexes, archives, and integrity manifests.
3. **Core services:** validation, identity where needed, search interfaces, import/export, and version management.
4. **Distribution layer:** packages, mirrors, synchronization, and removable-media workflows.
5. **Application layer:** desktop, web, mobile, and command-line interfaces.
6. **Optional intelligence layer:** AI-assisted search, summarization, translation, and tutoring.

These are conceptual boundaries, not a mandate to create separate network services.

## 3. Components

- `core`: shared contracts, metadata rules, validation, and common utilities.
- `platform`: user-facing applications and offline experience.
- `knowledge`: structured encyclopedic content and subject collections.
- `history`: historical records and source collections.
- `ai`: optional adapters and AI-assisted workflows.
- `education`: curricula, lessons, exercises, and assessment.
- `recovery`: reviewed material concerning resilient infrastructure and community recovery.
- `network`: replication, synchronization, and distribution.

## 4. Independence requirements

- Knowledge files must remain readable with ordinary tools.
- Core content must not require a proprietary application or online API.
- AI integrations must be replaceable and optional.
- Components must document their inputs, outputs, dependencies, and failure behavior.
- Export must not require the original database or service to remain operational.

## 5. Data and interface principles

Prefer stable, documented formats such as UTF-8 text, Markdown, JSON, CSV, and other established formats where appropriate. Select formats based on the content and preservation requirements; do not force every data type into one format.

Every machine-readable schema must define its versioning and validation approach. Interfaces must document compatibility expectations and error behavior.

## 6. Security and resilience

Use least privilege, explicit trust boundaries, dependency review, integrity checks, and safe defaults. Do not store secrets in source control. Replication must not silently overwrite newer or verified data.

## 7. Decisions still required

Detailed technology choices, database strategy, package format, synchronization protocol, identity model, and release process remain open until evaluated and recorded in `DECISIONS.md`.
