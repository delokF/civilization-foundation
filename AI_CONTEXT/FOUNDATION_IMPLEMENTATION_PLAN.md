# Civilization Foundation v0.1 — Implementation Plan

**Status:** Execution baseline derived from the project direction.  
**Scope:** First working software deliverable; not the full Civilization OS.

## 1. Objective

Build a small, testable, offline-capable foundation that can describe, organize, validate, search, and verify knowledge resources. Prove the data model and workflow before expanding into a full application or bootable operating system.

## 2. Required capabilities

### Resource Catalog

A local catalog of resources with stable IDs, titles, types, descriptions, languages, categories, versions, sources, licenses, review status, and integrity metadata.

### CKD — Civilization Knowledge Document

A versioned, portable document format based on ordinary readable content plus structured metadata. Avoid a proprietary binary format. Define required and optional sections, and distinguish explanatory articles from practical procedures.

### Category System

An extensible taxonomy supporting parent/child categories, cross-category references, stable identifiers, aliases, and future localization. Do not hard-code a closed subject list into application logic.

### Learning Path

A machine-readable sequence or graph of learning resources with prerequisites, outcomes, difficulty, and assessment references. Detect missing or circular prerequisites where possible.

### Source and License Registry

Track source identity, authorship, publication data, rights/license, attribution requirements, and evidence/review context. Unknown rights must remain explicitly unknown; do not assume a resource is free to redistribute.

### Integrity Verification

Calculate and verify SHA-256 digests for files and packages. Clearly distinguish integrity (bytes unchanged), authenticity (trusted signature), and factual correctness (editorial review).

### Automated Validation

Validate metadata and CKD documents against versioned schemas. Add tests for valid and invalid examples, missing fields, malformed references, and integrity mismatches.

## 3. Proposed initial technology baseline

The following stack is proposed for the first prototype and requires project-owner approval before implementation-specific dependencies are introduced:

- Python for implementation;
- SQLite for a local catalog database;
- JSON Schema Draft 2020-12 for machine-readable validation;
- pytest for tests;
- Markdown and UTF-8 text for human-readable documents;
- Git for source control.

Evaluate portability, maintainability, offline use, dependency burden, and ease of recovery before adding frameworks or services. Keep the catalog exportable to documented files so SQLite is not permanent lock-in.

## 4. Suggested package boundaries

The exact package layout may evolve after inspecting the repository. Keep responsibilities separated:

- `catalog/`: resource records and queries;
- `schemas/`: resource, CKD, category, and learning-path schemas;
- `integrity/`: hash calculation and verification;
- `sources/`: source and license metadata;
- `cli/`: inspect, validate, import, export, and verify commands;
- `tests/`: unit, schema, integration, and fixture tests;
- `examples/`: small original demonstration resources.

Do not create a distributed microservice architecture for a local first version.

## 5. First demonstration resource

Create a small original learning resource titled **Basic Electricity**. It should demonstrate plain-language definitions, explicit prerequisites, progression from basic concepts to more advanced topics, diagrams or diagram source where useful, source references and review status, limitations and safety notes, and links to next learning steps.

This is a test fixture for the format, not a claim that the subject is comprehensively covered.

## 6. Acceptance criteria

The milestone is complete only when:

1. A clean checkout can install documented development dependencies.
2. The catalog can initialize locally without network access.
3. A resource can be added, listed, inspected, and exported.
4. CKD and metadata examples validate against versioned schemas.
5. Invalid documents produce understandable validation errors.
6. A file digest can be generated and verified; a changed file is detected.
7. A learning path can represent prerequisites and detect invalid references.
8. Automated tests run with documented commands.
9. The Basic Electricity example is readable without the application.
10. Documentation accurately states what is implemented and what remains planned.

## 7. Out of scope for v0.1

- A custom kernel or bootloader.
- A production Linux distribution.
- Global peer-to-peer networking.
- A complete encyclopedia or exhaustive history.
- A frontier-scale AI model.
- Automatic trust in AI-generated content.
- Large-scale media hosting.
- Claims of compatibility with untested hardware.

## 8. Development handoff

Every implementation task must identify acceptance criteria, affected files and component boundaries, schema/API impact, tests to run, documentation to update, and unresolved decisions.

Do not start the next major layer until the current milestone has a reproducible test and a verified export/restore path.
