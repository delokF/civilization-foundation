# Validation Engine

**Status:** Initial implementation.

## Purpose

The Validation Engine checks structural validity of JSON knowledge resources
against the versioned JSON Schema contracts in the schemas directory. It is a
local tool and does not require network access.

## Command

```bash
python -m civilization_foundation.cli validate \
  --document examples/basic-electricity-intro.ckd.json \
  --schema schemas/v0.1/ckd.schema.json \
  --schemas-dir schemas/v0.1
```

Exit codes:

- `0`: document is valid against the selected schema.
- `1`: document is valid JSON but fails schema validation.
- `2`: document, schema, or validation setup could not be read or prepared.

## Python API

The function `validate_document(document_path, schema_path, schemas_dir)`
returns a sorted list of `ValidationIssue` values. An empty list means the
document passed structural validation. For callers that already loaded the local
schema set, `validate_data(document, schema_name, schemas, registry)` validates
an in-memory object against that reusable registry without re-reading schemas.

All schema files matching *.schema.json in the selected directory are loaded
and meta-validated. They are registered by their declared schema IDs, so
relative references between local schemas resolve without fetching remote
resources.

## Validation boundary

A successful result proves only that the JSON document conforms to the selected
schema. It does not prove factual correctness, source quality, license
permission, reference existence across a collection, safe applicability, or
authenticity. Those checks belong to later catalog, integrity, and editorial
components.
