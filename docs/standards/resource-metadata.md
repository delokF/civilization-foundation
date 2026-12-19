# Resource Metadata Standard

**Status:** Draft.

Each preserved resource should have enough metadata to identify, interpret, validate, and lawfully reuse it.

## Recommended fields

- `id`: stable project identifier.
- `title`: human-readable title.
- `resource_type`: article, dataset, image, audio, video, book, software, or other defined type.
- `description`: concise description.
- `language`: language tag where known.
- `creators`: authors or responsible organizations.
- `sources`: origin and provenance references.
- `created_at`: creation date if known.
- `updated_at`: last meaningful update.
- `version`: resource version.
- `license`: license identifier or explicit unknown status.
- `integrity`: cryptographic digest and algorithm where available.
- `review`: review status and review metadata.
- `topics`: controlled or documented topic identifiers.

## Rules

Do not invent unknown metadata. Use explicit null/unknown values according to the eventual schema. Preserve original metadata when importing resources, and distinguish original metadata from project-added metadata.
