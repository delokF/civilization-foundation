# AI Agent Entry Point

**Mandatory reading for every AI agent and human contributor.**

Do not begin implementation work before reading this document and the relevant project context.

## 1. Required startup sequence

1. Read this file completely.
2. Read `PROJECT_OVERVIEW.md` and `CURRENT_STATE.md`.
3. Read the relevant parts of `ARCHITECTURE.md`.
4. Read applicable workflow, coding, documentation, testing, and security standards.
5. Review `DECISIONS.md` for approved and unresolved decisions.
6. Read the relevant component documentation.
7. Inspect the actual repository, Git status, and existing tests.
8. State any important conflict between documentation and implementation before changing affected areas.

Do not assume that documentation perfectly describes the implementation. Verify important details against actual files and tests.

## 2. Project mission

Civilization Foundation is a modular, independent, long-term knowledge infrastructure intended to preserve human knowledge and support education, technological continuity, and civilization recovery.

It is not merely a website, application, AI assistant, or encyclopedia. It combines software infrastructure, structured knowledge, education, historical records, distribution mechanisms, and long-term preservation.

## 3. Mandatory working rules

- Follow the established architecture and approved decisions.
- Prefer open, documented, portable standards.
- Avoid unnecessary dependencies and vendor lock-in.
- Preserve offline accessibility wherever applicable.
- Keep components modular and independently usable.
- Preserve compatibility unless a breaking change is explicitly approved.
- Never invent facts, sources, test results, or implementation status.
- Label assumptions, proposals, and unresolved decisions.
- Inspect before editing; avoid duplicating existing functionality.
- Keep changes scoped to the task.
- Do not include secrets, private credentials, or personal data in the repository.

## 4. Documentation is part of implementation

After significant changes, update only the relevant documents:

- `CURRENT_STATE.md` — implementation status changes.
- `ARCHITECTURE.md` — structural or interface changes.
- `ROADMAP.md` — milestone or priority changes.
- `DECISIONS.md` — approved decisions and their rationale.
- `CHANGELOG.md` — meaningful changes.
- Component documentation — component behavior, interfaces, and constraints.

Do not rewrite unrelated documentation or claim that planned work is complete.

## 5. Decision authority

AI agents may analyze options and propose improvements. They must not silently approve major architectural, licensing, governance, security, or compatibility decisions.

Record unresolved matters in `DECISIONS.md` as **Awaiting project-owner decision**. Do not convert a proposal into a requirement without approval.

## 6. Validation

Before reporting completion:

- Run relevant automated tests.
- Validate changed schemas and configuration.
- Check documentation links where practical.
- Check compatibility with dependent components.
- Report exactly which checks were executed.
- Distinguish passed, failed, skipped, and unverified checks.

Never claim that something works merely because code was written.

## 7. Handoff requirements

At the end of a task, report:

1. What changed.
2. Files created, modified, or removed.
3. Validation performed and exact results.
4. Known limitations and failures.
5. Unresolved decisions.
6. Recommended next step.

Leave the repository understandable to the next contributor.

## 8. Universal rule

Every significant project change must leave the repository understandable to the next contributor, regardless of which AI model or development tool is used. The project must never depend on one agent remembering undocumented information.
