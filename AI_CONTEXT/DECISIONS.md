# Architecture and Project Decisions

This register separates owner-approved decisions from proposals and unresolved questions. An AI agent may recommend but must not silently approve a major decision.

## Status definitions

- **Approved** — explicitly accepted by the project owner.
- **Proposed** — recommendation awaiting discussion.
- **Awaiting owner decision** — requires explicit owner approval.
- **Superseded** — replaced by a later decision; retain history.

## Approved project principles

### D-001 — Modular, independently usable components

- **Status:** Approved.
- **Decision:** Organize the ecosystem into documented, replaceable components.
- **Reason:** Reduce coupling and improve long-term maintainability.
- **Consequence:** Interfaces, dependencies, and failure behavior must be documented.

### D-002 — Knowledge must not depend on the main application

- **Status:** Approved.
- **Decision:** Core knowledge must be exportable and readable with ordinary tools.
- **Reason:** Access must survive application and platform changes.
- **Consequence:** Human-readable source formats and documented exports are required.

### D-003 — No required or built-in AI subsystem

- **Status:** Approved.
- **Date:** 2026-12-19.
- **Decision:** Civilization OS and Civilization Foundation do not require or include a built-in AI subsystem, assistant, model runtime, or provider integration. The knowledge corpus must document artificial intelligence thoroughly, including how to understand and build AI systems.
- **Reason:** The system must remain small, independent, maintainable, and fully usable without AI. AI is a subject of study, not a dependency of the platform.
- **Consequences:** Do not design core services, interfaces, or roadmap milestones around an internal AI assistant. Create comprehensive AI learning resources inside Civilization Knowledge. Users may independently install external tools, but they are outside the required project architecture.

### D-004 — Build the knowledge foundation before custom OS engineering

- **Status:** Approved direction.
- **Decision:** First deliver a working resource/catalog/knowledge foundation; defer custom kernel and bootloader work.
- **Reason:** The knowledge archive must outlive any particular OS implementation.
- **Consequence:** The first milestone focuses on schemas, catalog, categories, learning paths, provenance, integrity, and tests.

### D-005 — Beginner-to-advanced knowledge with alternatives

- **Status:** Approved project requirement.
- **Decision:** Knowledge must support readers with no assumed prior subject knowledge and include alternative approaches where conditions and resources differ.
- **Reason:** The system must remain useful to people with limited education, tools, materials, and infrastructure.
- **Consequence:** Prerequisites, definitions, verification, limitations, and alternatives are core content concerns.

### D-006 — Resilient multi-layer preservation

- **Status:** Approved project requirement.
- **Decision:** Plan for independent online, institutional, local, removable-media, and physical/printed copies.
- **Reason:** No single provider, location, medium, or network can be the only copy.
- **Consequence:** Bootstrap, integrity, migration, and restoration procedures are required.

### D-007 — Minimal operating-system core

- **Status:** Approved.
- **Date:** 2026-12-19.
- **Decision:** Civilization OS must have a deliberately small base system containing only what is necessary to boot, manage hardware and resources, provide essential system services, and expose a basic recovery/access environment.
- **Reason:** The OS should remain usable on constrained and older hardware where supported.
- **Consequences:** Keep the knowledge archive, desktop environment, AI, network services, and other optional capabilities outside the mandatory base image. Define measurable hardware and image-size profiles before claiming support.
- **Limit:** “Run anywhere” is an aspiration; compatibility must be demonstrated on documented hardware and CPU architectures.

### D-008 — Knowledge archive independent from OS image

- **Status:** Approved.
- **Date:** 2026-12-19.
- **Decision:** Civilization Knowledge must be distributable and readable independently of Civilization OS. It must not be bundled into the minimum OS image by default.
- **Reason:** The archive must remain accessible if the OS is unavailable, replaced, or incompatible with a device.
- **Consequences:** Provide portable formats, independent readers/tools, external storage support, and documented bootstrap/verification procedures.

### D-009 — Multiple access modes and optional services

- **Status:** Approved.
- **Date:** 2026-12-19.
- **Decision:** Provide a command-line mode and a lightweight graphical mode. Optional services and subsystems must be independently disableable where technically practical.
- **Reason:** Support devices with different capabilities, use cases, and resource budgets.
- **Consequences:** Core workflows must not require a graphical session, network connectivity, or AI. Document dependencies and resource requirements for each optional component.

### D-010 — Foundation v0.1 development stack

- **Status:** Approved for the first prototype.
- **Date:** 2026-12-19.
- **Decision:** Use Python, SQLite, JSON Schema Draft 2020-12, pytest, Markdown/UTF-8, and Git for Civilization Foundation v0.1.
- **Reason:** A small, inspectable, locally usable toolchain with low initial complexity.
- **Consequences:** Keep the data exportable and avoid coupling the permanent archive to SQLite. Reassess individual technologies only through a documented decision based on implementation evidence.

## Proposed implementation directions

### P-001 — Directory-based portable knowledge archive

- **Status:** Proposed; awaiting owner decision.
- **Context:** The Resource Catalog and integrity tooling can validate and index a local collection, but the project still needs a reproducible way to copy a complete knowledge collection together with the schemas required to validate it.
- **Proposal:** Use an ordinary directory as the canonical v0.1 archive export. Proposed layout:

  ```text
  civilization-archive/
    manifest.json
    payload/
      knowledge/
      schemas/
      RESTORE.md
  ```

  The integrity manifest would cover every regular file under `payload/` and remain beside it, outside the hashed payload. Restore would verify the manifest, copy the payload to a selected destination, validate the collection with the included schemas, and rebuild the local SQLite index. ZIP or TAR could later be optional transport wrappers around the same directory layout, not the canonical data model.

- **Alternatives considered:** ZIP as the canonical package; TAR as the canonical package; a single proprietary binary container.
- **Reasons for this proposal:** Ordinary files remain directly readable; no new runtime dependency or compression library is required; directory copies work with common file managers, removable media, and standard backup tools; the package is easy to inspect and recover manually.
- **Trade-offs:** Uses more storage than compressed archives; copying a directory is not automatically atomic; file permissions and timestamps need an explicit preservation policy; the current integrity manifest does not authenticate the publisher.
- **Compatibility note:** This would be a provisional v0.1 export layout, not a guarantee that future archive formats cannot evolve.
- **Owner decision required:** Approve this directory-based layout, or select a different canonical v0.1 archive format before implementation.

## Awaiting owner decision

- Licensing strategy for software, documentation, datasets, and contributed resources.
- Long-term governance and contribution/review authority.
- Canonical CKD package structure and versioning policy.
- Category identifier and localization policy.
- Long-term database/indexing strategy beyond the first prototype.
- Package signing and key custody model.
- Synchronization protocol and conflict-resolution policy.
- Archive node admission and trust model.
- Identity and access-control requirements, if any.
- Base operating system and boot strategy.
- Supported hardware profiles and release cadence.
- Long-term domain, hosting, and organizational stewardship.

## Decision record requirements

For every major decision, record identifier, date, status, context, options considered, evidence, decision, rationale, consequences, migration impact, and review trigger. Use the decision template.
