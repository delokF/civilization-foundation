# Architecture

**Status:** Conceptual architecture and constraints. Implementation interfaces and technology choices are not all finalized.  
**Authoritative broader specification:** `CIVILIZATION_OS_MASTER_SPECIFICATION.md`.

## 1. Architectural goals

Civilization OS must be modular, portable, inspectable, resilient, usable offline, and maintainable across generations. Software is a means of accessing and maintaining knowledge, not the only container in which knowledge can exist.

## 2. Eight system domains

1. **Civilization Core** — boot process, operating-system base, kernel integration, drivers, filesystems, device support, system services, and recovery environment.
2. **Civilization Platform** — catalog, search, resource manager, storage, package management, installation, updates, import/export, synchronization, and user interfaces.
3. **Civilization Knowledge** — structured encyclopedia, scientific and technical knowledge, practical guides, references, and knowledge graph.
4. **Civilization History** — human history, prehistory, cultures, chronology, discoveries, primary sources, and historical uncertainty.
5. **Civilization AI** — AI fundamentals, algorithms, datasets, model formats, training, evaluation, and optional AI assistants.
6. **Civilization Recovery** — resilience and restoration of essential community services, infrastructure, production, repair, and technical capability.
7. **Civilization Network** — global archives, mirrors, replication, integrity checking, distribution, and removable-media exchange.
8. **Civilization Education** — curricula, prerequisite graphs, lessons, exercises, assessments, and localization.

These are responsibility boundaries, not a requirement to create separate services, processes, or repositories immediately.

## 3. Conceptual layers

- Content and knowledge: documents, references, metadata, taxonomies, learning paths, provenance.
- Storage and packaging: files, catalog database, indexes, archives, integrity manifests.
- Core tools: validation, catalog operations, import/export, search contracts, version handling, integrity verification.
- Distribution and preservation: offline packages, removable media, mirrors, synchronization, restoration.
- Applications: terminal, lightweight desktop, web, and mobile clients.
- Operating-system distribution: bootable environment and hardware integration, developed after the portable knowledge foundation.
- Optional AI: replaceable integrations for discovery, explanation, translation, and tutoring.

## 4. Dependency direction

Prefer dependencies flowing from user interfaces toward stable domain contracts and data formats. Knowledge files must not depend on the UI, a database, a cloud API, or an AI provider.

A failure in AI, network synchronization, or a graphical client must not make local knowledge unreadable. The catalog must support export to documented files. Avoid turning a small local prototype into unnecessary distributed services.

## 5. Portability and OS strategy

The long-term goal is a bootable Civilization OS on multiple hardware families where feasible. Do not interpret “any hardware” as a guarantee. Define support through documented hardware profiles and actual tests.

Do not begin by writing a custom kernel. Evaluate mature OS foundations and boot technologies when the knowledge platform is mature enough to justify OS integration. Preserve the ability to use the knowledge corpus on existing operating systems and ordinary tools.

Candidate targets include x86_64, ARM64, and RISC-V; each requires independent feasibility and hardware validation.

## 6. Knowledge architecture

Knowledge is a versioned corpus, not a folder of unstructured files. It needs stable resource identifiers, typed metadata, extensible categories and cross-links, learning prerequisites, source and license records, evidence and review status, version and compatibility information, integrity manifests, and portable export/import.

Keep source text human-readable and schemas machine-readable.

## 7. Storage and preservation

Use local-first storage for the initial catalog. SQLite is the proposed first prototype, not the permanent archive format. Export must remain possible without the original database.

Use cryptographic digests for integrity checks. Use signatures when publisher authenticity is needed. Design independent replication and conflict resolution before enabling automatic synchronization. Preserve migration and restoration procedures.

## 8. Interfaces and contracts

Each component must document purpose, scope, public inputs and outputs, data formats and schema versions, dependencies, error behavior, offline behavior, security assumptions, compatibility policy, tests, and conformance fixtures.

Do not publish an interface as stable until it has examples and compatibility tests.

## 9. Safety, security, and editorial trust

Separate software security from knowledge correctness. A valid signature does not prove a claim is true; a passing schema does not prove an instruction is safe.

High-consequence content requires domain-appropriate review. AI is an assistant, not an authority. Use least privilege, secure update practices, dependency review, and explicit trust boundaries.

## 10. Decisions still required

See `DECISIONS.md`. No agent may silently finalize licensing, database evolution, package format, synchronization protocol, identity, release policy, or OS base choice.
