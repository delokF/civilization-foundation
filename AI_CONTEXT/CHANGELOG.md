# Changelog

Meaningful project changes are recorded here. This is not a substitute for Git history.

## 2026-12-19

- Corrected the architecture: Civilization OS/Foundation has no built-in AI subsystem, assistant, model runtime, or provider integration. Artificial intelligence is a knowledge subject; the encyclopedia will teach its foundations and how to build AI systems independently.
- Updated the master specification, architecture, project overview, decisions, roadmap, and README to remove AI as a required system domain or software milestone.
- Added `docs/governance/knowledge-quality-standard.md`, defining systematic scope and coverage planning, evidence and source quality, beginner-to-advanced instructional depth, uncertainty, review gates, reproducibility, licensing, and explicit gap management.
- Added a broad Mathematics coverage map with topic identifiers, learning levels, cross-domain prerequisites, status tracking, explicit gaps, and a proposed foundational article sequence.
- Added three source records and a detailed Mathematics resource on numerals, decimal place value, zero as a placeholder, decimal fractions, binary, hexadecimal, and metric-prefix relationships. Attached source provenance to the earlier Counting Numbers and Zero draft and updated the coverage map to reflect the actual corpus.
- Required all contributors to read the knowledge quality standard before creating or editing Civilization Knowledge. Updated the knowledge collection guidance and AI agent startup instructions.

- Expanded README to describe the Civilization OS mission and its eight conceptual systems.
- Added the master specification and the Civilization Foundation v0.1 implementation plan.
- Strengthened AI-agnostic startup, decision, validation, documentation-maintenance, and handoff requirements.
- Clarified that the first milestone is a portable knowledge catalog, not a custom kernel.
- Added draft JSON Schema 2020-12 contracts for resource metadata, CKD documents, categories, learning paths, and source records.
- Added an original Basic Electricity CKD example; its review status is explicitly unreviewed.
- Checked JSON syntax and the CKD schema's relative resource-schema reference.
- Recorded owner approval for the minimal layered Civilization OS direction: small base image, independent knowledge archive, CLI and lightweight GUI modes, disableable optional services, and multi-architecture targets validated through testing.
- Recorded that a custom kernel remains a long-term research direction; its language and architecture are intentionally undecided.
- Recorded owner approval of the Civilization Foundation v0.1 stack: Python, SQLite, JSON Schema Draft 2020-12, pytest, Markdown/UTF-8, and Git.
- Added the initial Python package, JSON Schema 2020-12 Validation Engine, local relative-reference registry, and command-line validation entry point.
- Added initial pytest cases and Validation Engine documentation.
- Added a GitHub Actions workflow for dependency installation, automated tests, and validation of the Basic Electricity example.
- GitHub Actions run 1 passed: dependency installation, pytest, and the Basic Electricity CLI validation all completed successfully.
- Added the initial Mathematics category and original CKD article "Counting Numbers and Zero". It is marked unreviewed, has no external source records, and retains unknown redistribution licensing.
- Added knowledge collection conventions and a test that validates all CKD documents under knowledge/.
- Added the Collection Validation module and CLI command. It checks duplicate IDs, missing cross-references, category parent cycles, and learning-path prerequisite cycles.
- Added automated tests for missing category references, duplicate resource IDs, and prerequisite cycles.
- Added Collection Validation documentation and extended GitHub Actions to invoke the collection validator.
- GitHub Actions run 15 passed dependency installation, the complete pytest suite, Basic Electricity validation, and knowledge collection validation.
- Added the initial SQLite Resource Catalog using only the Python standard library. CKD files remain canonical; the catalog is a rebuildable local index.
- Added catalog scan/list/show CLI commands, collection validation before atomic index replacement, SHA-256 snapshot recording, versioned SQLite initialization, and tests for idempotency, invalid collection safety, stale rows, and Unicode paths.
- Documented the catalog and excluded its generated local database from Git.
- GitHub Actions run 50457228780 passed on the catalog CLI and compatibility-test commit: dependency installation, the full pytest suite, Basic Electricity validation, and knowledge collection validation.
- Extended GitHub Actions to build and inspect the local SQLite catalog from the repository's real knowledge collection. Run 50457273237 passed all workflow steps, including the catalog scan/list.
- Added portable CKD inventory manifest export and restore. Restore checks manifest structure, safe relative paths, exact CKD inventory, resource IDs, file sizes, and SHA-256 digests before rebuilding the SQLite index.
- Added tests for manifest round-trip, valid-content tampering, stale catalog exports, unsafe paths, and CLI export/restore.
- Extended GitHub Actions to export the repository catalog manifest and restore a separate SQLite index. Run 50457580372 passed the full workflow, including the round-trip.
- Added Unicode-aware local metadata search and a non-mutating CKD manifest verification command.
- Updated CI to exercise catalog search, manifest verification, and restore. Run 50457849136 passed the full test and end-to-end workflow.
- Refactored collection validation to load and meta-validate schemas once per run and reuse the registry for all documents. Added a regression test for the single-load behavior.
- GitHub Actions run 50458055955 passed the full test suite and end-to-end catalog workflow after the validation optimization.
- Added whole-collection integrity manifests covering every regular file under the selected knowledge root, including CKD, category, source, learning-path, and other files. Verification checks exact inventory, safe relative paths, sizes, and SHA-256; symbolic links and non-regular files are rejected.
- Added integrity CLI commands, tests for content changes and inventory changes, and CI create/verify steps. Run 50458219549 passed all 33 tests and verified all 3 files in the current knowledge collection.
- Recorded proposal P-001 for an ordinary directory-based portable archive layout. It remains unapproved pending the project owner's decision; no archive package format has been silently selected.
