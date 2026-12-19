# Current Project State

**Last documentation update:** 2026-12-19  
**Branch:** `main`  
**Implementation status:** Initial Python validation engine, collection validator, CLI, and rebuildable SQLite Resource Catalog are implemented; one original Mathematics CKD draft exists.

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

- Initial SQLite Resource Catalog with atomic full-collection scans, SHA-256 snapshot recording, metadata listing, and resource inspection.
- Catalog CLI commands: `civilization catalog scan`, `list`, `search`, `show`, `export`, `verify`, and `restore`.
- Catalog database schema versioning through SQLite `PRAGMA user_version`; the default local database path `.civilization/catalog.sqlite3` is ignored by Git.
- Catalog tests cover indexing, idempotency, invalid-collection safety, stale-entry removal, Unicode paths, CLI scan/list/search/show/export/verify/restore behavior, manifest tampering and unsafe-path rejection, and rejection of newer unsupported database versions.
- Portable CKD inventory manifest export, non-mutating verification, and restore with exact inventory checks, safe relative paths, file-size checks, SHA-256 verification, and catalog rebuild.
- Unicode-aware case-insensitive substring search over indexed metadata.
- Whole-collection SHA-256 integrity manifests with deterministic file inventories, safe path validation, symlink rejection, and non-mutating verification; covers all regular files under the selected collection root.
- Collection validation now loads and meta-validates the schema registry once per run and reuses it for all resource, category, source, and learning-path documents.
- Catalog architecture and usage are documented in `docs/architecture/RESOURCE_CATALOG.md` and `tests/README.md`.

## Validation performed

- Previously confirmed all five schema files and the Basic Electricity example are valid JSON and the CKD schema's relative reference points to the resource schema.
- Python modules were syntax-checked locally.
- An isolated smoke test using a minimal Draft 2020-12 schema pair confirmed local relative reference resolution and nested validation errors.
- GitHub Actions run 1 passed dependency installation, pytest, and Basic Electricity CLI validation.
- GitHub Actions run 13 passed the full pytest suite, Basic Electricity validation, and Civilization Knowledge collection validation.
- GitHub Actions run 15 also passed all steps after the collection CLI error-handling update.
- Catalog commit `565235beb0f1324cda6b1f49277018701491648b` passed GitHub Actions run 50457273237, including dependency installation, the full pytest suite, CKD validation, collection validation, and an end-to-end catalog scan/list against the repository knowledge collection.
- Run 15: https://github.com/delokF/civilization-foundation/actions/runs/50456656392
- Catalog implementation commit `2723b17428860b23f7513120da9a79fa7ef9d385` passed GitHub Actions run 50457228780: dependency installation, the full pytest suite, Basic Electricity validation, and knowledge collection validation.
- Manifest export/restore commit `77805f90d235ae4414cc070958d547231717c829` passed GitHub Actions run 50457580372, including catalog manifest export and restore into a separate SQLite database.
- Catalog search and non-mutating manifest verification commit `4c6c64118ae8a198b5335bc12b2a9aa0ce0cfe46` passed GitHub Actions run 50457849136, including the full pytest suite and end-to-end catalog search, verification, and restore.
- Schema-registry reuse commit `9f93baa163623abff2706010c7d29f72ebb84d65` passed GitHub Actions run 50458055955, including the full pytest suite, CKD validation, collection validation, and catalog workflow.
- Whole-collection integrity manifest commit `b0ba4aed22e1b1f9f502a1ef1df8ee5b69104c39` passed GitHub Actions run 50458219549: 33 tests passed, the knowledge collection validated, catalog scan/search/export/verify/restore passed, and the full integrity manifest created and verified all 3 files under `knowledge/`.
- No claim is made that the Mathematics article has received independent subject-matter review.

## Not implemented or not verified

- The Resource Catalog prototype supports scan/list/search/show, CKD manifest export/verify/restore, and local index rebuild. A separate integrity manifest covers every regular file under the selected knowledge root; full archive packaging remains incomplete.
- No taxonomy authoring/management interface.
- No persistent source/license registry.
- No manifest covers the entire Git repository or external package dependencies; the whole-collection manifest covers regular files under the selected knowledge root.
- No full archive packaging/import/export workflow; current export/restore handles a CKD inventory manifest and rebuilds the local index.
- No independent offline viewer or full-text search index; current catalog search is a local metadata substring scan.
- No production Civilization OS or custom kernel.
- No complete encyclopedia, history archive, or curriculum corpus.
- No AI model, training pipeline, or AI service; a built-in AI subsystem is not part of the approved architecture.
- Comprehensive Civilization Knowledge quality standard added at `docs/governance/knowledge-quality-standard.md`.
- Initial Mathematics coverage map added at `knowledge/coverage/mathematics-coverage-map.md`, with broad topic inventory, prerequisite route, current gaps, and proposed first article sequence. It is explicitly a planning map, not completed knowledge content.
- Added source records for Open University/TESS-India place-value material, Manitoba Grade 6 Mathematics support document, and NIST SI prefixes.
- Added `knowledge/mathematics/arithmetic/numerals-place-value-decimal-system.ckd.json`, an original 20-exercise resource covering number/numeral/digit, base-ten place value, zero, decimal places, notation conventions, binary, hexadecimal, and SI-prefix connections. It is source-linked but remains unreviewed.
- Attached Manitoba source provenance to the existing Counting Numbers and Zero draft; its review status remains unreviewed.
- Updated the Mathematics coverage map to reflect actual repository drafts and the remaining scope gaps.
- Contributor startup instructions and `knowledge/README.md` now require the quality standard, systematic coverage planning, and visible gap tracking.
- AI clarified as a knowledge subject only: the encyclopedia is expected to explain how to understand and build AI systems, but Civilization OS/Foundation will not include a required AI runtime, assistant, model, or provider integration.

A passing schema check proves structural conformance only. It does not prove factual correctness, source quality, license permission, safety, or authenticity. The first Mathematics article is explicitly unreviewed and its redistribution license remains unknown.

## Current authoritative direction

The first implementation milestone remains the local, offline-capable resource catalog and knowledge-data foundation described in `FOUNDATION_IMPLEMENTATION_PLAN.md`.

The approved first-prototype stack is Python, SQLite, JSON Schema Draft 2020-12, pytest, Markdown/UTF-8, and Git. The schema contracts remain draft contracts pending technical and owner review.

The owner-approved minimal OS direction remains a small layered base with a separate knowledge archive, CLI and lightweight GUI modes, optional disableable services, and multi-architecture targets published only after testing. A custom kernel remains a long-term research direction; kernel language and architecture are undecided.

## Immediate next work

1. Continue the foundational Mathematics sequence: compare/order whole numbers, then addition and subtraction, with separate scope, source records, worked examples, exercises, and solutions.
2. Review both existing Mathematics drafts for mathematical correctness, terminology consistency, prerequisite accuracy, and source support; do not change review status until that review is actually completed.
3. Expand the editorial workflow and machine-readable metadata so source checking, technical review, approval, uncertainty, and licensing are distinct states.
4. Resolve proposal P-001 in `DECISIONS.md` before implementing the canonical portable archive layout.
## Accuracy rule

Update this file only after checking the repository and running relevant commands. Record the branch and revision inspected. Never claim tests passed unless they were actually executed.
