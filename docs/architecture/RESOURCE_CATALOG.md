# SQLite Resource Catalog

**Status:** Implemented initial local index (catalog schema version 1).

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

# Show one resource's indexed metadata.
civilization catalog show \
  cf:knowledge:mathematics:counting-numbers-and-zero \
  --database .civilization/catalog.sqlite3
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

## Current limitations

- Only CKD JSON documents are indexed.
- One scan represents one selected collection root per database.
- Search, categories as query filters, sources as first-class records, and learning-path queries are not yet implemented.
- Import/export and independent database backup/restore workflows remain future work.
- The digest is recorded during scanning; a dedicated verify command is not yet implemented.
- The database schema is an initial implementation contract, not a permanent public API.
