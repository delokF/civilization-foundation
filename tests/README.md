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
civilization catalog show cf:knowledge:mathematics:counting-numbers-and-zero
```

The default local database is `.civilization/catalog.sqlite3`; it is generated data
and is excluded from version control.

Additional catalog tests cover manifest export/restore, digest mismatch detection,
unsafe manifest paths, stale-index rejection, and the CLI export/restore commands.
