# Collection Integrity Manifests

**Status:** Initial implementation, format version 1.

## Purpose

The collection integrity manifest records every regular file below a selected collection root. It covers CKD documents, category records, source records, learning paths, and other files present in that directory.

The manifest is a sidecar file and must be stored outside the collection root. This prevents the manifest from attempting to include its own digest.

## Commands

```bash
# Create a deterministic SHA-256 inventory.
civilization integrity create \
  --root knowledge \
  --output .civilization/knowledge-integrity.json

# Verify the exact file inventory and every recorded digest.
civilization integrity verify \
  --root knowledge \
  --manifest .civilization/knowledge-integrity.json
```

## Manifest contract

Format identifier: `civilization-collection-integrity`

Format version: `1`

Each file entry contains:
- `path`: normalized collection-relative POSIX path;
- `size`: file size in bytes;
- `sha256`: lowercase SHA-256 digest.

Entries are sorted by path. The manifest contains a total file count and rejects duplicate paths, absolute paths, parent-directory traversal, backslash-separated paths, invalid sizes, and malformed digests.

## Verification behavior

Verification requires an exact match between the manifest's file inventory and the current collection. It detects:
- changed file contents;
- changed file sizes;
- added files;
- missing files;
- unsafe or duplicate manifest paths;
- symbolic links and non-regular files.

The tool does not follow symbolic links. It fails rather than silently omitting or hashing content outside the collection root.

## Trust boundaries

A matching SHA-256 manifest establishes that the current bytes match the manifest. It does not establish who created the manifest, whether the manifest itself is trustworthy, whether the content is factually correct, or whether its license permits redistribution.

The current format is not digitally signed. Publisher authenticity and key management remain unresolved project decisions.

The manifest is an inventory, not a backup or package. It does not contain file contents and cannot restore missing files by itself.
