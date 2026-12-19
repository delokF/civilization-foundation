# AI Agent Entry Point

**Mandatory reading for every human contributor and every AI agent, regardless of provider or tool.**

This repository must be understandable without private chat history. No agent may rely on undocumented memory as the only source of project truth.

## Mandatory startup sequence

1. Read this file completely.
2. Read `PROJECT_OVERVIEW.md`.
3. Read `CIVILIZATION_OS_MASTER_SPECIFICATION.md` for the full mission and target architecture.
4. Read `CURRENT_STATE.md` to distinguish implemented work from plans.
5. Read `ARCHITECTURE.md` and relevant documents under `docs/`.
6. Read `DECISIONS.md`; respect approved decisions and do not silently resolve open decisions.
7. Read `ROADMAP.md` and `FOUNDATION_IMPLEMENTATION_PLAN.md` to identify the current milestone.
8. Read applicable workflow, coding, documentation, testing, security, and editorial standards.
9. Inspect the actual repository, branch, Git status, source files, schemas, and tests.
10. Identify conflicts between documentation and implementation before changing affected areas.

If a referenced document is missing, report that fact. Never pretend to have read unavailable files.

## Project truth and authority

When sources conflict, use this priority:

1. Explicit current instruction from the project owner.
2. Approved decisions in `DECISIONS.md`.
3. Current implementation and tests, for claims about what actually works.
4. Current specifications and standards.
5. Roadmaps and proposals.
6. External assumptions or an agent's suggestions.

A conflict between implementation and specification is a finding to report, not permission to silently rewrite either one.

## Mission summary

Civilization OS is a global, resilient human-knowledge preservation, education, access, and restoration ecosystem. Its long-term goal includes a bootable OS for diverse available hardware, a portable knowledge archive, beginner-to-expert learning paths, detailed history, practical resilience knowledge, and the ability to understand and progressively recreate technologies—including computing and modest AI systems.

It must remain useful offline and must not depend on one company, server, operating system, repository, network, AI provider, or original developer.

The first deliverable is not the OS kernel. It is Civilization Foundation v0.1: a working resource catalog and knowledge-data foundation with schemas, categories, learning paths, source/license records, integrity verification, tests, and a small Basic Electricity demonstration resource.

## Mandatory engineering rules

- Inspect before editing; never assume the repository matches a prior chat.
- Preserve user changes and existing behavior unless explicitly tasked to change them.
- Prefer open, documented, portable formats and small dependency sets.
- Keep knowledge readable without the app, database, internet, or AI.
- Keep components modular, but do not introduce microservices without a demonstrated need.
- Separate implemented behavior, tested behavior, proposals, and future aspirations.
- Do not claim compatibility with hardware or platforms that were not tested.
- Do not invent sources, citations, review status, tests, or implementation state.
- Never put secrets, tokens, credentials, or private user data in the repository.
- Respect copyright and license conditions; unknown rights are not permission to redistribute.
- Treat AI output as unverified until checked against sources and appropriate review.
- Require qualified review and explicit limitations for high-consequence knowledge.
- Avoid content that enables violence, weapon construction, or other harmful activity.

## Knowledge quality requirements

Before creating or editing Civilization Knowledge, read `docs/governance/knowledge-quality-standard.md`. It defines source quality, coverage planning, educational depth, uncertainty, review gates, reproducibility, licensing, and explicit gap tracking. Do not claim a resource is complete or verified without meeting its stated criteria.

## AI-agnostic documentation maintenance

Documentation is part of the product. Every significant change must leave enough context for the next contributor, including agents using a different model.

Update only relevant files:

- `CURRENT_STATE.md` when implementation or verified status changes.
- `ARCHITECTURE.md` when boundaries, dependencies, or interfaces change.
- `DECISIONS.md` when the owner approves a decision.
- `ROADMAP.md` when priorities or milestones change.
- `CHANGELOG.md` for meaningful changes.
- schemas and component docs when data contracts or behavior change.
- `CIVILIZATION_OS_MASTER_SPECIFICATION.md` only when the owner-approved mission or requirements change.

Do not mark a task complete solely by updating documentation.

## Decision protocol

Agents may research and recommend options. They may not silently approve major decisions involving architecture, licensing, governance, security, data formats, compatibility, or irreversible migration.

Record a proposal with options, trade-offs, evidence, consequences, and status **Awaiting owner decision**. Only the project owner can approve it.

## Task execution protocol

1. Restate the objective and acceptance criteria.
2. Identify affected components, files, schemas, and consumers.
3. Inspect current implementation and tests.
4. Make the smallest coherent change.
5. Add or update tests for changed behavior.
6. Run relevant validation and record exact commands/results.
7. Review the diff for accidental changes, security, licensing, and compatibility.
8. Update relevant project context.
9. Provide a handoff report.

## Validation and reporting

Classify each check as passed, failed, skipped, or not run. Include exact commands and results. Never state all tests pass if only a subset was run. Never claim a build, release, upload, or deployment succeeded without confirmation.

## Handoff format

Report objective and outcome; files created, modified, and removed; behavior implemented; tests and validation with results; limitations and failures; unresolved owner decisions; exact next recommended task.

## Universal rule

The project must never depend on one AI model, one chat history, or undocumented memory. The repository itself must contain the current, understandable, verifiable context needed by the next contributor.
