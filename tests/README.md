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
