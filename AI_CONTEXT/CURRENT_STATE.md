# Current Project State

**Last documentation update:** 2026-12-19  
**Branch:** `main`  
**Implementation status:** Initial Python validation engine and CLI are implemented; one original Mathematics CKD draft has been added; Resource Catalog is not implemented.

## Verified repository state

The GitHub repository is `delokF/civilization-foundation`. It contains the project specifications, five draft v0.1 JSON Schemas, the Basic Electricity example, an initial Python validation package, and the first Civilization Knowledge draft.

## Implemented

- Python package scaffold under `civilization_foundation/`.
- JSON Schema Draft 2020-12 validation using jsonschema and referencing.
- Local schema registry using declared schema IDs, including relative reference resolution for the CKD-to-resource schema dependency.
- Format checking through JSON Schema's FormatChecker.
- Command-line validation entry point: `civilization validate`.
- Structured validation issues with instance and schema paths.
- Initial pytest coverage for valid CKD, missing required fields, malformed JSON, non-object JSON roots, and missing schema directories.
- A GitHub Actions workflow that installs the package, runs pytest, and validates the Basic Electricity example.
- Component documentation for the Validation Engine.
- Initial Civilization Knowledge directory and editorial conventions.
- One original Mathematics draft: `knowledge/mathematics/arithmetic/counting-numbers-and-zero.ckd.json`.
- One taxonomy record: `knowledge/categories/mathematics-arithmetic.json`.
- An automated test that validates every CKD document under the knowledge directory.

## Validation performed

- Previously confirmed all five schema files and the Basic Electricity example are valid JSON and the CKD schema's relative reference points to the resource schema.
- Python modules were syntax-checked locally.
- An isolated smoke test using a minimal Draft 2020-12 schema pair confirmed that local relative references resolve and invalid nested metadata produces a validation issue.
- GitHub Actions run 1 completed successfully: dependency installation, pytest, and CLI validation of the Basic Electricity example all passed at commit `b56421d1af3a6c89f72c679268259de7a640a2ae`.
- Later pushes triggered additional CI runs for the new knowledge content. Their final results must be checked before declaring the new article validated.
- No claim is made that the Mathematics article has received independent subject-matter review.

## Not implemented or not verified

- No Resource Catalog application or SQLite database.
- No category/taxonomy engine or cross-document reference validator.
- No Learning Path graph validator or cycle detection.
- No source/license registry implementation.
- No SHA-256 file/package verification command.
- No import/export workflow.
- No offline search/viewer.
- No production Civilization OS or custom kernel.
- No complete encyclopedia, history archive, or curriculum corpus.
- No AI model, training pipeline, or AI service.

A passing schema check proves structural conformance only. It does not prove factual correctness, source quality, license permission, safety, or authenticity. The first Mathematics article is explicitly unreviewed and its redistribution license remains unknown.

## Current authoritative direction

The first implementation milestone remains the local, offline-capable resource catalog and knowledge-data foundation described in `FOUNDATION_IMPLEMENTATION_PLAN.md`.

The approved first-prototype stack is Python, SQLite, JSON Schema Draft 2020-12, pytest, Markdown/UTF-8, and Git. The schema contracts remain draft contracts pending technical and owner review.

The owner-approved minimal OS direction remains a small layered base with a separate knowledge archive, CLI and lightweight GUI modes, optional disableable services, and multi-architecture targets published only after testing. A custom kernel remains a long-term research direction; kernel language and architecture are undecided.

## Immediate next work

1. Check the latest CI runs for the knowledge article and its new collection test.
2. Add taxonomy and cross-resource validation for duplicate IDs and missing category/source/resource references.
3. Add Learning Path validation, including prerequisite reference and cycle detection.
4. Review the v0.1 schemas and document unresolved identifier and licensing decisions.
5. Implement the local SQLite Resource Catalog.
6. Implement SHA-256 integrity generation and verification.
7. Continue the Mathematics collection with source-aware, unreviewed drafts while keeping editorial approval separate from authorship.

## Accuracy rule

Update this file only after checking the repository and running relevant commands. Record the branch and revision inspected. Never claim tests passed unless they were actually executed.
