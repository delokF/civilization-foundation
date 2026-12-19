# SQLite Resource Catalog

**Status:** Implemented local catalog prototype with manifest export/restore (catalog schema version 1; manifest format version 1).

## Purpose and storage boundary

The catalog is a rebuildable local index of Civilization Knowledge Document (CKD) files. The CKD files remain the canonical source of truth. SQLite stores searchable metadata, each file's path relative to the scanned collection root, its byte size, and a SHA-256 snapshot of the file at scan time.

The catalog is not the archive, a backup, a signature system, or an editorial review system. A digest can detect that bytes differ from the indexed snapshot; it does not establish publisher identity or factual correctness.

The implementation uses Python's standard-library `sqlite3` module and requires no additional runtime dependency. The database is local and works without network access.

## Commands

From the repository root:

```bash
# Validate the collection and atomically rebuild the index.
civilization catalog scan \
  --root knowledge \
  --schemas-dir schemas/v0.1 \
  --database .civilization/catalog.sqlite3

# List indexed resources.
civilization catalog list --database .civilization/catalog.sqlite3

# Search indexed metadata (Unicode-aware case-insensitive substring match).
civilization catalog search counting --database .civilization/catalog.sqlite3

# Show one resource's indexed metadata.
civilization catalog show \
  cf:knowledge:mathematics:counting-numbers-and-zero \
  --database .civilization/catalog.sqlite3

# Export the indexed CKD inventory and SHA-256 values.
civilization catalog export \
  --root knowledge \
  --output .civilization/catalog-manifest.json

# Verify the manifest without modifying the catalog.
civilization catalog verify --manifest .civilization/catalog-manifest.json --root knowledge

# Verify the manifest against the CKD files and rebuild another local index.
civilization catalog restore \
  --manifest .civilization/catalog-manifest.json \
  --root knowledge \
  --schemas-dir schemas/v0.1 \
  --database .civilization/restored.sqlite3
```

The default database path is `.civilization/catalog.sqlite3`. It is intended to remain local and should not be committed as a substitute for the source files.

## Scan behavior

1. Check that the collection directory exists.
2. Run the existing collection validator against the complete collection.
3. If validation reports any issue, stop without replacing the current index.
4. Discover CKD files recursively and compute each file's SHA-256 digest.
5. Replace the catalog rows in one SQLite transaction.
6. Store resource metadata as UTF-8 JSON text as well as selected query columns.

A successful scan removes stale rows for files that no longer exist. Repeating a scan against unchanged files produces the same indexed records. Paths are stored relative to the collection root using POSIX separators, including for Unicode directory names.

## Database lifecycle

The database records its schema version in SQLite's `PRAGMA user_version`. Version 1 is initialized automatically. A database created by a newer unsupported catalog version is rejected rather than modified.

Because the catalog is derived data, it can be deleted and rebuilt by running `catalog scan`. Do not manually edit its rows. Future database changes require explicit versioned migrations and tests.

## Portable manifest and restore

The version 1 JSON manifest records each indexed CKD resource's stable ID, collection-relative path, byte size, and SHA-256 digest. It contains no absolute paths and does not replace the CKD files.

`catalog export` refuses to export when the current CKD inventory differs from the index or a file has changed since scanning. `catalog verify` performs these checks without changing the database. Catalog search currently scans indexed metadata in title, identifiers, paths, and metadata JSON using Unicode-aware case folding; this is suitable for the small prototype but is not a full-text index. `catalog restore` repeats the checks, validates the collection against the schemas, rejects duplicate IDs/paths and unsafe paths, requires an exact match with the collection's CKD file inventory, verifies each file's size and digest, checks the resource ID inside each document, and then rebuilds the SQLite index through the normal collection-validation gate.

The manifest detects accidental or malicious byte changes relative to the manifest. It is not digitally signed, so it does not prove who created it. Protecting publisher authenticity requires a separately designed signature and key-trust system.

The manifest inventories CKD files only. It does not package or hash category, source, learning-path, schema, or other collection files. Keep the complete knowledge directory when moving an archive; broader archive packaging and manifests remain future work.

## Current limitations

- Only CKD JSON documents are indexed.
- One scan represents one selected collection root per database.
- Search is a simple linear scan over indexed metadata; full-text indexing and category/source/learning-path-specific filters are not yet implemented.
- Full archive packaging, all-file manifests, and independent database backup/restore workflows remain future work.
- `catalog verify` checks the CKD inventory manifest. Use the separate `civilization integrity` commands for all regular files under a collection root.
- The database schema is an initial implementation contract, not a permanent public API.
