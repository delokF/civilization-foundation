# Civilization Foundation

**Preserve Knowledge. Restore Civilization. Enable the Future.**

Civilization Foundation is the first engineering foundation for **Civilization OS**: a long-term, modular ecosystem for preserving human knowledge, making it independently accessible, teaching it from first principles, and supporting the restoration and continued development of human civilization.

This is not merely an operating system, website, encyclopedia, or AI assistant. The long-term vision combines a bootable operating-system environment, a portable knowledge archive, education, historical records, practical resilience knowledge, and globally distributed preservation. Civilization OS does not require or include a built-in AI subsystem.

## Mission

Preserve not only information, but also the context, sources, tools, learning paths, and recovery procedures needed for future generations to understand, verify, teach, reproduce, and extend it—even when internet access, central servers, modern infrastructure, or the original developers are gone.

The long-term system should be useful to a person starting with no assumed technical education. It should provide a path from foundational concepts to advanced science, engineering, computing, and AI, while documenting alternative approaches for different resources and regional conditions.

## Five mission pillars

1. **Preservation** — preserve knowledge and the means to interpret it.
2. **Distribution** — maintain independent copies across regions, institutions, devices, and physical media.
3. **Accessibility** — support offline use, multiple languages, low-resource devices, and beginner-to-expert learning.
4. **Reconstruction** — preserve prerequisite chains and practical knowledge for resilient communities and infrastructure.
5. **Evolution** — allow future generations to maintain and improve the system without dependence on its founders, one AI provider, or any AI system.

## Long-term system domains

| System | Responsibility |
|---|---|
| Civilization Core | Bootable OS environment, kernel integration, drivers, filesystems, device support |
| Civilization Platform | Catalog, search, resource management, packages, storage, import/export, synchronization, clients |
| Civilization Knowledge | Science, engineering, practical knowledge, encyclopedia, knowledge graph |
| Civilization History | Human history, cultures, chronology, discoveries, primary sources |
| Civilization Recovery | Resilient communities, essential services, infrastructure, production, repair |
| Civilization Network | Independent archives, mirrors, replication, integrity, distribution |
| Civilization Education | Curricula, prerequisites, lessons, exercises, assessments, localization |

Artificial intelligence remains an important knowledge subject: the encyclopedia will teach how to understand, design, implement, train, and evaluate AI systems. It is not a required OS or platform subsystem.

These are conceptual responsibility boundaries. They do not require separate services or repositories at the beginning.

## First deliverable: Civilization Foundation v0.1

The first working result is a portable knowledge-data and catalog foundation, not a custom kernel:

- Resource Catalog;
- Civilization Knowledge Document (CKD) schema;
- extensible category system;
- Learning Path schema and prerequisite relationships;
- source, provenance, and license metadata;
- SHA-256 integrity verification;
- automated validation and tests;
- a small original “Basic Electricity” learning resource.

The approved initial prototype stack is Python, SQLite, JSON Schema Draft 2020-12, pytest, Markdown/UTF-8, and Git. This decision applies to Civilization Foundation v0.1; it does not mandate these technologies for every future system.

The long-term Civilization OS direction is a minimal base image with optional layers, CLI and lightweight GUI modes, independently disableable optional services, and a knowledge archive distributed separately from the OS. A custom kernel is a long-term research direction; its language and architecture have not been selected.

## Initial implementation

The first executable components are the Python Validation Engine and Collection Validator. They validate individual JSON resources and check cross-references between resources, categories, sources, and learning paths without requiring a network connection.

Install development dependencies and run tests:

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

Validate the demonstration CKD:

```bash
python -m civilization_foundation.cli validate \
  --document examples/basic-electricity-intro.ckd.json \
  --schema schemas/v0.1/ckd.schema.json \
  --schemas-dir schemas/v0.1
```

Validate the complete knowledge collection:

```bash
python -m civilization_foundation.cli validate-collection \
  --root knowledge \
  --schemas-dir schemas/v0.1
```

See [Validation Engine documentation](docs/architecture/VALIDATION_ENGINE.md), [Collection Validation documentation](docs/architecture/COLLECTION_VALIDATION.md), and [current project state](AI_CONTEXT/CURRENT_STATE.md).

## Civilization Knowledge

The first original Mathematics draft is [Counting Numbers and Zero](knowledge/mathematics/arithmetic/counting-numbers-and-zero.ckd.json). It is intentionally marked unreviewed, and its redistribution license is unknown. Knowledge files remain portable JSON/Markdown documents rather than being stored only in the application database.

See [knowledge collection conventions](knowledge/README.md).

## Repository map

- `AI_CONTEXT/` — mandatory instructions, master specification, implementation plan, current state, decisions, and roadmap for every human and AI contributor.
- `civilization_foundation/` — Python package and local validation tools.
- `components/` — future modular implementation domains.
- `docs/` — architecture, governance, editorial, safety, and technical documentation.
- `knowledge/` — portable CKD resources and taxonomy records.
- `schemas/` — machine-readable data contracts.
- `tests/` — automated validation and quality checks.
- `examples/` — original demonstration resources.

Start with `AI_CONTEXT/START_HERE.md`. The complete mission and target architecture are in `AI_CONTEXT/CIVILIZATION_OS_MASTER_SPECIFICATION.md`.

## Current status

**Stage:** Initial executable validation components and first unreviewed Mathematics knowledge draft; Resource Catalog and complete knowledge corpus are not yet implemented.

A production catalog, complete encyclopedia, bootable OS, or global archive network is not yet claimed. No built-in AI system is part of the approved architecture. The implementation status is tracked in `AI_CONTEXT/CURRENT_STATE.md`.

## Contributor requirements

All contributors—including ChatGPT, Claude, Gemini, Copilot, and other AI agents—must read `AI_CONTEXT/START_HERE.md`, inspect the actual repository, follow approved decisions, run relevant validation, and update relevant project context. The project must never depend on one agent's private memory.

## Licensing

Licensing is not finalized. See `LICENSE-DECISION.md`. Do not assume software, documentation, datasets, and third-party resources share one license.
