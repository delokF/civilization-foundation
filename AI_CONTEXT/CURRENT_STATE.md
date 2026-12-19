# Current Project State

**Last documentation update:** 2026-12-19  
**Branch:** `main`  
**Implementation status:** Initial Python validation engine and CLI added; Resource Catalog is not implemented.

## Verified repository state

The GitHub repository is `delokF/civilization-foundation`. The repository contains the project specifications, five draft v0.1 JSON Schemas, one unreviewed CKD example, and the first Python implementation.

## Implemented

- Python package scaffold under `civilization_foundation/`.
- JSON Schema Draft 2020-12 validation using the approved jsonschema library.
- Local schema registry using declared schema IDs, including resolution of relative references such as the CKD schema's reference to `resource.schema.json`.
- Format checking through JSON Schema's FormatChecker.
- Command-line validation entry point: `civilization validate`.
- Structured validation issues with instance and schema paths.
- Initial pytest coverage for valid CKD, missing required fields, malformed JSON, non-object JSON roots, and missing schema directories.
- Component documentation for the Validation Engine.

## Validation performed

- Previously confirmed all five schema files and the CKD example are valid JSON and the CKD schema's relative reference points to the resource schema.
- Python modules were syntax-checked locally.
- An isolated smoke test using a minimal Draft 2020-12 schema pair confirmed that local relative schema references resolve and invalid nested metadata produces a validation issue.
- **The repository's full pytest suite has not yet been run against a clean checkout.**
- **The actual Basic Electricity example has not yet been executed through the new CLI in this environment.**
- No CI workflow has been added.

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
- No CI pipeline.

A passing schema check proves structural conformance only. It does not prove factual correctness, source quality, license permission, safety, or authenticity.

## Current authoritative direction

The first implementation milestone remains the local, offline-capable resource catalog and knowledge-data foundation described in `FOUNDATION_IMPLEMENTATION_PLAN.md`.

The approved first-prototype stack is Python, SQLite, JSON Schema Draft 2020-12, pytest, Markdown/UTF-8, and Git. The schema contracts remain draft contracts pending technical and owner review.

The owner-approved minimal OS direction remains a small layered base with a separate knowledge archive, CLI and lightweight GUI modes, optional disableable services, and multi-architecture targets published only after testing. A custom kernel remains a long-term research direction; kernel language and architecture are undecided.

## Immediate next work

1. Run the complete test suite against a clean checkout and fix any failures.
2. Add cross-resource validation for duplicate IDs and missing category/source/resource references.
3. Add Learning Path validation, including prerequisite reference and cycle detection.
4. Implement the local SQLite Resource Catalog.
5. Implement SHA-256 integrity generation and verification.
6. Start the first editorially structured Civilization Knowledge collection while preserving explicit source, rights, and review status.

## Accuracy rule

Update this file only after checking the repository and running relevant commands. Record the branch and revision inspected. Never claim tests passed unless they were actually executed.
