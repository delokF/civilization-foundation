# Tests

Run the automated test suite from the repository root:

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

Validate the Basic Electricity CKD example:

```bash
python -m civilization_foundation.cli validate \
  --document examples/basic-electricity-intro.ckd.json \
  --schema schemas/v0.1/ckd.schema.json \
  --schemas-dir schemas/v0.1
```

The test suite covers schema loading, local relative schema references, valid and
invalid CKD documents, malformed JSON, and missing schema directories.

The Resource Catalog tests cover indexing, idempotent rescans, metadata inspection,
invalid-collection safety (the previous index remains intact), stale-entry removal,
Unicode paths, and invalid list limits.

Exercise the catalog manually from the repository root:

```bash
python -m pip install -e ".[dev]"
civilization catalog scan --root knowledge --schemas-dir schemas/v0.1
civilization catalog list
civilization catalog search counting
civilization catalog show cf:knowledge:mathematics:counting-numbers-and-zero
```

Export the CKD inventory manifest and restore a separate local catalog:

```bash
civilization catalog export --root knowledge --output .civilization/catalog-manifest.json
civilization catalog verify --manifest .civilization/catalog-manifest.json --root knowledge
civilization catalog restore \
  --manifest .civilization/catalog-manifest.json \
  --root knowledge --schemas-dir schemas/v0.1 \
  --database .civilization/restored.sqlite3
civilization catalog list --database .civilization/restored.sqlite3
```

The manifest records CKD IDs, relative paths, sizes, and SHA-256 digests. It does
not contain the resource files and is not digitally signed.

The default local database is `.civilization/catalog.sqlite3`; it is generated data
and is excluded from version control.

Additional catalog tests cover Unicode-aware metadata search, manifest export/restore/verification, digest mismatch detection,
unsafe manifest paths, stale-index rejection, and the CLI export/restore commands.

Whole-collection integrity tests cover every regular file (not only CKD), deterministic
manifest generation, changed/added/missing files, unsafe paths, symbolic-link
rejection, and the integrity CLI.

Create and verify an archive-wide manifest:

```bash
civilization integrity create --root knowledge --output .civilization/knowledge-integrity.json
civilization integrity verify --root knowledge --manifest .civilization/knowledge-integrity.json
```

See `docs/architecture/INTEGRITY_MANIFEST.md` for the format and trust boundaries.
