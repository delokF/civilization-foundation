# Changelog

Meaningful project changes are recorded here. This is not a substitute for Git history.

## 2026-12-19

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
- CI runs triggered by the subsequent knowledge commits were still in progress or queued at the time of this update; do not infer their result from run 1.
