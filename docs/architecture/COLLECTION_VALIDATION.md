# Knowledge Collection Validation

**Status:** Initial implementation.

## Purpose

Collection validation checks more than the shape of individual JSON documents.
It verifies that resources, categories, sources, and learning paths refer to
records that actually exist in the same local collection.

## Directory layout

The validator discovers:

- CKD documents recursively under the collection root;
- category records under categories/;
- source records under sources/;
- learning paths under learning-paths/.

The last three directories are optional when a collection does not yet contain
that record type.

## Command

```bash
python -m civilization_foundation.cli validate-collection \
  --root knowledge \
  --schemas-dir schemas/v0.1
```

Exit codes:

- `0`: all discovered documents and checked references are valid.
- `1`: one or more schema or cross-reference issues were found.
- `2`: the collection root or required schema set could not be loaded.

## Checks

The schema registry is loaded and meta-validated once per collection run, then reused for every discovered document through the in-memory `validate_data` API. This avoids repeated schema file reads and schema meta-validation as a collection grows. A regression test ensures the registry loader is called once.

The initial implementation checks document schemas, duplicate resource/category/
source/learning-path IDs, missing resource category/source/related-resource
references, missing category parents or replacements, category parent cycles,
missing learning-path resources and prerequisite steps, duplicate step IDs,
and prerequisite cycles.

## Limits

This is a local structural validator, not an editorial review. It does not
establish factual correctness, source reliability, license permission, safety,
or authenticity. It also does not yet implement schema migrations or a
persistent database catalog.
