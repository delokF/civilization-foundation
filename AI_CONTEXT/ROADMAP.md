# Civilization Development Roadmap

This roadmap translates the long-term Civilization OS goal into staged, testable work. It is a plan, not an implementation report. The sequence prioritizes knowledge survival before custom OS engineering.

## Phase 0 — Foundation, mission, and governance

- [x] Create initial repository and project context.
- [x] Record long-term mission and conceptual system domains.
- [ ] Owner review of governance, licensing, contribution, and decision processes.
- [ ] Establish review roles for high-consequence knowledge.

## Phase 1 — Civilization Foundation v0.1

- [x] Publish the master specification and first implementation plan.
- [x] Add draft v0.1 schemas for resources, CKD documents, categories, learning paths, and sources.
- [x] Add an original Basic Electricity CKD example marked unreviewed.
- [ ] Owner review and approval of schema contracts and identifier conventions.
- [ ] Inspect and clean the remaining repository scaffold.
- [ ] Define the final CKD v0.1 and compatibility/migration policy.
- [ ] Define resource metadata and source/license/provenance rules in detail.
- [ ] Define extensible category taxonomy behavior.
- [ ] Define Learning Path graph validation rules.
- [x] Select and document the initial validation/test stack (Python, SQLite, JSON Schema Draft 2020-12, pytest, Markdown/UTF-8, Git).
- [x] Add the initial Python Validation Engine and single-document CLI.
- [x] Add collection validation for duplicate IDs, missing cross-references, and category/learning-path cycles.
- [x] Reuse one validated schema registry per collection validation run.
- [x] Add pytest cases for CKD schema validation, collection references, duplicate IDs, and prerequisite cycles.
- [x] Add GitHub Actions CI for package installation, tests, and resource/collection validation commands.
- [x] Verify CI: the full test suite, Basic Electricity validation, and knowledge collection validation passed in GitHub Actions run 15.
- [x] Implement the initial rebuildable SQLite index with scan/list/show CLI and collection-validation gate.
- [x] Export a portable CKD inventory manifest and restore/rebuild a local catalog after path, inventory, size, ID, and SHA-256 checks.
- [x] Add local Unicode-aware metadata search to the catalog CLI.
- [x] Add non-mutating SHA-256 verification for CKD inventory manifests.
- [x] Add deterministic SHA-256 integrity manifests and non-mutating verification for all regular files under a selected knowledge collection root.
- [ ] Implement full archive packaging/import/export to documented portable files.
- [ ] Verify clean checkout, offline operation, export, and restore.

**Exit condition:** another contributor can clone the project, run documented tests, create and validate a resource, search/list it locally, export it, and verify its integrity.

## Phase 2 — Civilization Knowledge Infrastructure

- [x] Create the initial portable knowledge directory and editorial conventions.
- [x] Add the first original Mathematics CKD draft, explicitly marked unreviewed.
- [ ] Expand CKD for articles, practical guides, references, diagrams, datasets, and media.
- [x] Add initial cross-resource reference validation.
- [x] Add initial learning-path prerequisite reference and cycle validation.
- [ ] Add evidence, review, uncertainty, and correction workflows.
- [ ] Add multilingual content and translation relationships.
- [ ] Establish editorial review and source-quality practices.
- [ ] Create foundational learning maps across mathematics and natural sciences.

## Phase 3 — Resource Manager

- [ ] Versioned resource packages and manifests.
- [ ] Local storage and catalog indexing.
- [ ] Import/export and removable-media workflows.
- [ ] Integrity audits and recovery from known-good copies.
- [ ] License-aware resource handling.
- [ ] Migration between schema and package versions.

## Phase 4 — Offline Ecosystem

- [ ] Fully local catalog and search.
- [ ] Independent lightweight viewers for knowledge files.
- [ ] Offline documentation and bootstrap instructions.
- [ ] External drive and removable-media support.
- [ ] Low-resource terminal and graphical clients.
- [ ] Demonstrate operation with network access disabled.

## Phase 5 — Global Preservation Network

- [ ] Define archive node roles and trust model.
- [ ] Define synchronization, conflict resolution, and anti-corruption safeguards.
- [ ] Implement independently administered mirrors.
- [ ] Create archive manifests and periodic integrity audits.
- [ ] Test restoration after simulated node/media loss.
- [ ] Develop printed and physical archive procedures.

## Phase 6 — Knowledge, History, and Education collections

- [ ] Build subject taxonomy and knowledge dependency maps.
- [ ] Curate science, engineering, health, agriculture, ecology, and infrastructure knowledge.
- [ ] Develop detailed, source-grounded human history collections.
- [ ] Create beginner-to-advanced curricula and assessments.
- [ ] Add regional adaptations and language coverage.
- [ ] Establish expert review for high-consequence materials.

## Phase 7 — Artificial Intelligence Knowledge Collection

This is a Civilization Knowledge subject area, not a software subsystem.

- [ ] Build a complete learning map from mathematics, logic, statistics, and programming to AI.
- [ ] Explain algorithms, classical AI, machine learning, neural networks, model architectures, data pipelines, training, evaluation, deployment, maintenance, and research methods.
- [ ] Include reproducible educational implementations and progressively more demanding projects.
- [ ] Document hardware, compute, data, energy, licensing, privacy, bias, and safety constraints.
- [ ] Preserve sources, alternative approaches, limitations, and review status.
- [ ] Do not add an AI runtime, assistant, provider adapter, or model dependency to Civilization OS.

## Phase 8 — Civilization Core / OS

- [x] Approve the minimal layered OS direction: small base, separate archive, CLI and lightweight GUI, optional disableable services.
- [ ] Evaluate mature OS foundations and boot approaches.
- [ ] Define measurable minimum hardware profiles and support policy.
- [ ] Define reproducible minimal build process and toolchain preservation.
- [ ] Build a recovery-focused bootable environment.
- [ ] Integrate local catalog, viewer, search, and removable-media tools.
- [ ] Test drivers, filesystems, and hardware compatibility.
- [ ] Preserve reproducible build instructions and toolchains.

## Phase 9 — Universal distribution

- [ ] Validate x86_64, ARM64, and RISC-V support where feasible.
- [ ] Produce live and removable-media distributions.
- [ ] Provide terminal, lightweight desktop, and alternative clients.
- [ ] Test on documented real hardware profiles.

## Phase 10 — Global archive and succession

- [ ] Build partnerships with independent libraries, universities, archives, and communities.
- [ ] Establish geographically and institutionally diverse replicas.
- [ ] Create physical and printed archives.
- [ ] Document stewardship, governance succession, and long-term maintenance.
- [ ] Conduct recurring restoration and preservation exercises.

## Priority rule

When in doubt, prioritize portable knowledge, independent readability, integrity, provenance, and reproducible recovery over visual polish, cloud features, or custom low-level OS work.
