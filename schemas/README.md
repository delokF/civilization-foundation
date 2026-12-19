# Schema Registry

## Status

The schemas under `v0.1/` are an initial draft for review. They are not a finalized compatibility promise until the project owner approves the data contracts.

## Versioning

- Each schema version lives in its own directory.
- Do not silently change the meaning of a published schema version.
- Breaking changes require a new schema version and migration notes.
- Use JSON Schema Draft 2020-12.
- Validate examples against the exact schema version they declare.

## v0.1 schema set

- `resource.schema.json` — resource metadata, category/source references, rights, review, and integrity.
- `ckd.schema.json` — portable Civilization Knowledge Document envelope and Markdown content.
- `category.schema.json` — extensible multilingual category records.
- `learning-path.schema.json` — learning goals, ordered steps, and prerequisite references.
- `source.schema.json` — source provenance and rights information.

## Validation boundaries

JSON Schema validates document shape and local field constraints. It does not, by itself, verify that referenced IDs exist, that a learning graph is acyclic, that a URL is reachable, that a hash matches file bytes, that a source supports a claim, or that content is safe and correct. Those require application-level checks and human review.

## Open questions

The canonical identifier format, localization strategy, package layout, and compatibility policy remain subject to project-owner review. Do not infer approval from the existence of these draft files.
