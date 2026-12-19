# Civilization Knowledge

This directory contains portable knowledge resources, not application-specific
database records. Each CKD document remains readable as JSON with Markdown
content even when the catalog or Civilization OS is unavailable.

## Current status

The first article is an original introductory draft in mathematics. It is
marked unreviewed and has unknown redistribution licensing. It must not be
presented as an expert-reviewed or fully approved learning resource.

## Coverage planning

Domain maps and visible topic gaps are maintained in `knowledge/coverage/`. Start with the [coverage planning guide](coverage/README.md) and the [Mathematics coverage map](coverage/mathematics-coverage-map.md). These are planning artifacts, not evidence that listed subjects have already been written or reviewed.

## Quality standard

All contributors must follow `docs/governance/knowledge-quality-standard.md`. For substantial subjects, create a coverage outline and maintain a visible gap list before and during drafting. Prefer a complete, well-sourced sequence of connected resources over isolated shallow articles. Never label a collection complete merely because every currently existing file passes schema validation.

## Resource requirements

- Use the applicable versioned CKD schema.
- Give each resource a stable, unique identifier.
- Record language, category IDs, version, review status, and license status.
- Keep source records separate and connect them through source IDs.
- Do not invent sources or claim a review that did not occur.
- Prefer original explanations; preserve attribution and license conditions
  whenever third-party material is used.
- State prerequisites, learning outcomes, limitations, and next steps where
  appropriate.
- High-consequence practical content requires qualified review before approval.

The current editorial and technical status is tracked in
AI_CONTEXT/CURRENT_STATE.md.
