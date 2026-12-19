# Architecture and Project Decisions

This file records decisions that have been explicitly approved. Proposals are not decisions.

## Decision status

- **Approved** — accepted by the project owner.
- **Proposed** — under consideration.
- **Awaiting owner decision** — cannot be finalized by an AI agent or contributor.
- **Superseded** — replaced by a later decision; retain the historical record.

## Approved decisions

### D-001 — Modular, independently usable components
- **Status:** Approved as a project principle.
- **Decision:** Organize the project into components with documented boundaries and replaceable implementations.
- **Reason:** Reduce coupling and improve long-term maintainability.
- **Consequences:** Interfaces and dependencies must be documented.

### D-002 — Knowledge must not depend on the main application
- **Status:** Approved as a project principle.
- **Decision:** Core knowledge must be exportable and readable using ordinary tools.
- **Reason:** Long-term access must survive software and platform changes.
- **Consequences:** Human-readable source formats and documented exports are required.

### D-003 — AI is optional
- **Status:** Approved as a project principle.
- **Decision:** No essential knowledge-access workflow may require a specific AI provider.
- **Reason:** Preserve independence and availability.
- **Consequences:** AI integrations must be replaceable adapters.

## Awaiting owner decision

- Software, documentation, and content licensing strategy.
- Initial programming languages and frameworks.
- Database and indexing strategy.
- Canonical knowledge package format.
- Synchronization and conflict-resolution protocol.
- Identity and access-control model.
- Release and long-term archival policy.

## Decision record template

Use `templates/decision-template.md` for each new decision. Add approved decisions here with a unique identifier and link to supporting detail if needed.
