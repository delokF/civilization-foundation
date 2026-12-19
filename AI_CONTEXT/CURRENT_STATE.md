# Current Project State

**Last documentation update:** 2026-12-19  
**Branch:** `main`  
**Implementation status:** Initial Python validation engine, collection validator, and CLI are implemented; one original Mathematics CKD draft exists; Resource Catalog is not implemented.

## Verified repository state

The GitHub repository is `delokF/civilization-foundation`. It contains the project specifications, five draft v0.1 JSON Schemas, the Basic Electricity example, the initial Python validation package, and the first Civilization Knowledge draft.

## Implemented

- Python package scaffold under `civilization_foundation/`.
- JSON Schema Draft 2020-12 validation using jsonschema and referencing.
- Local schema registry using declared schema IDs, including relative reference resolution for the CKD-to-resource schema dependency.
- Format checking through JSON Schema's FormatChecker.
- Single-document CLI validation: `civilization validate`.
- Collection CLI validation: `civilization validate-collection`.
- Collection checks for duplicate resource/category/source/learning-path IDs.
- Cross-reference checks for resource categories, sources, related resources, category parents/replacements, learning-path resources, and prerequisite steps.
- Cycle detection for category parent relationships and learning-path prerequisites.
- Structured validation issues with paths and stable issue codes.
- Pytest coverage for document validation, collection references, duplicate IDs, and prerequisite cycles.
- GitHub Actions workflow for package installation, pytest, single-document validation, and collection validation.
- Component documentation for the Validation Engine and Collection Validation.
- Initial Civilization Knowledge directory and editorial conventions.
- One original Mathematics draft: `knowledge/mathematics/arithmetic/counting-numbers-and-zero.ckd.json`.
- One taxonomy record: `knowledge/categories/mathematics-arithmetic.json`.

## Validation performed

- Previously confirmed all five schema files and the Basic Electricity example are valid JSON and the CKD schema's relative reference points to the resource schema.
- Python modules were syntax-checked locally.
- An isolated smoke test using a minimal Draft 2020-12 schema pair confirmed local relative reference resolution and nested validation errors.
- GitHub Actions run 1 completed successfully: dependency installation, pytest, and CLI validation of the Basic Electricity example all passed at commit `b56421d1af3a6c89f72c679268259de7a640a2ae`.
- GitHub Actions runs for the first Mathematics draft also completed successfully, including the test that validates all CKD documents in the knowledge directory.
- The collection validator and its cycle/reference tests have been added to CI. The latest workflow run that also invokes the collection CLI must complete successfully before that CLI step is declared verified.
- No claim is made that the Mathematics article has received independent subject-matter review.

## Not implemented or not verified

- No Resource Catalog application or SQLite database.
- No taxonomy authoring/management interface.
- No persistent source/license registry.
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

1. Verify the latest CI run, including the collection CLI step.
2. Review the v0.1 schemas and document unresolved identifier, compatibility, and licensing decisions.
3. Optimize collection validation so large knowledge archives do not repeatedly reload the schema set.
4. Implement the local SQLite Resource Catalog.
5. Implement SHA-256 integrity generation and verification.
6. Continue the Mathematics collection with source-aware drafts while keeping editorial approval separate from authorship.

## Accuracy rule

Update this file only after checking the repository and running relevant commands. Record the branch and revision inspected. Never claim tests passed unless they were actually executed.
