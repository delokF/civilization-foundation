"""Rebuildable SQLite index for portable Civilization Knowledge files."""

from __future__ import annotations

import hashlib
import json
import re
import sqlite3
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any

from civilization_foundation.collection import validate_collection
from civilization_foundation.validator import DocumentReadError, ValidationSetupError


CATALOG_SCHEMA_VERSION = 1
MANIFEST_FORMAT = "civilization-resource-catalog"
MANIFEST_FORMAT_VERSION = 1


class CatalogError(Exception):
    """Raised when a catalog operation cannot be completed safely."""


@dataclass(frozen=True)
class CatalogRecord:
    resource_id: str
    title: str
    resource_type: str
    version: str
    language: str
    relative_path: str
    sha256: str
    file_size: int
    license_status: str
    review_status: str


def _read_ckd(path: Path) -> dict[str, Any]:
    try:
        with path.open("r", encoding="utf-8") as stream:
            value = json.load(stream)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise CatalogError(f"Cannot read CKD file '{path}': {exc}") from exc
    if not isinstance(value, dict) or not isinstance(value.get("metadata"), dict):
        raise CatalogError(f"CKD file '{path}' has no metadata object.")
    return value


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    try:
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
    except OSError as exc:
        raise CatalogError(f"Cannot hash CKD file '{path}': {exc}") from exc
    return digest.hexdigest()


class ResourceCatalog:
    """A local SQLite index whose records can always be rebuilt from CKD files."""

    def __init__(self, database: str | Path) -> None:
        self.database = Path(database)

    def _connect(self) -> sqlite3.Connection:
        try:
            self.database.parent.mkdir(parents=True, exist_ok=True)
            connection = sqlite3.connect(self.database)
            connection.row_factory = sqlite3.Row
            connection.execute("PRAGMA foreign_keys = ON")
            connection.execute("PRAGMA journal_mode = WAL")
            self._initialize(connection)
            return connection
        except (OSError, sqlite3.Error) as exc:
            raise CatalogError(f"Cannot open catalog database '{self.database}': {exc}") from exc

    @staticmethod
    def _initialize(connection: sqlite3.Connection) -> None:
        version = connection.execute("PRAGMA user_version").fetchone()[0]
        if version > CATALOG_SCHEMA_VERSION:
            raise CatalogError(
                f"Catalog database version {version} is newer than supported "
                f"version {CATALOG_SCHEMA_VERSION}."
            )
        if version == 0:
            connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS catalog_resources (
                    resource_id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    resource_type TEXT NOT NULL,
                    version TEXT NOT NULL,
                    language TEXT NOT NULL,
                    relative_path TEXT NOT NULL UNIQUE,
                    sha256 TEXT NOT NULL,
                    file_size INTEGER NOT NULL CHECK (file_size >= 0),
                    license_status TEXT NOT NULL,
                    review_status TEXT NOT NULL,
                    metadata_json TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_catalog_title
                    ON catalog_resources(title COLLATE NOCASE);
                CREATE INDEX IF NOT EXISTS idx_catalog_type
                    ON catalog_resources(resource_type);
                CREATE INDEX IF NOT EXISTS idx_catalog_language
                    ON catalog_resources(language);
                PRAGMA user_version = 1;
                """
            )

    def scan(self, root: str | Path, schemas_dir: str | Path) -> int:
        """Validate a complete collection, then atomically replace its catalog index."""
        collection_root = Path(root).resolve()
        if not collection_root.is_dir():
            raise CatalogError(f"Knowledge directory does not exist: {collection_root}")

        source_paths = self._resource_files(collection_root)
        try:
            issues = validate_collection(collection_root, schemas_dir)
        except (DocumentReadError, ValidationSetupError) as exc:
            raise CatalogError(str(exc)) from exc
        if issues:
            preview = "\n".join(f"- {issue}" for issue in issues[:20])
            remainder = len(issues) - min(len(issues), 20)
            if remainder:
                preview += f"\n- ... and {remainder} more issue(s)"
            raise CatalogError(
                f"Collection validation failed with {len(issues)} issue(s); "
                f"the existing catalog was not changed.\n{preview}"
            )

        records: list[tuple[Any, ...]] = []
        for path in source_paths:
            document = _read_ckd(path)
            metadata = document["metadata"]
            relative_path = path.relative_to(collection_root).as_posix()
            file_size = path.stat().st_size
            records.append(
                (
                    metadata["id"],
                    metadata["title"],
                    metadata["resource_type"],
                    metadata["version"],
                    metadata["language"],
                    relative_path,
                    _sha256(path),
                    file_size,
                    metadata["license"]["status"],
                    metadata["review"]["status"],
                    json.dumps(metadata, ensure_ascii=False, sort_keys=True),
                )
            )

        connection = self._connect()
        try:
            with connection:
                connection.execute("DELETE FROM catalog_resources")
                connection.executemany(
                    """
                    INSERT INTO catalog_resources (
                        resource_id, title, resource_type, version, language,
                        relative_path, sha256, file_size, license_status,
                        review_status, metadata_json
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    records,
                )
        except sqlite3.Error as exc:
            raise CatalogError(f"Cannot update catalog database: {exc}") from exc
        finally:
            connection.close()
        return len(records)

    def list_resources(self, limit: int = 100) -> list[CatalogRecord]:
        if limit < 1:
            raise CatalogError("Limit must be a positive integer.")
        connection = self._connect()
        try:
            rows = connection.execute(
                """
                SELECT resource_id, title, resource_type, version, language,
                       relative_path, sha256, file_size, license_status, review_status
                FROM catalog_resources
                ORDER BY title COLLATE NOCASE, resource_id
                LIMIT ?
                """,
                (limit,),
            ).fetchall()
            return [CatalogRecord(**dict(row)) for row in rows]
        except sqlite3.Error as exc:
            raise CatalogError(f"Cannot list catalog resources: {exc}") from exc
        finally:
            connection.close()

    @staticmethod
    def _resource_files(root: Path) -> list[Path]:
        files = sorted(root.rglob("*.ckd.json"))
        for path in files:
            if path.is_symlink() or not path.resolve().is_relative_to(root):
                raise CatalogError(f"CKD file must be a regular file inside the collection: {path}")
            if not path.is_file():
                raise CatalogError(f"CKD resource is not a regular file: {path}")
        return files

    def export_manifest(self, root: str | Path, output: str | Path) -> int:
        """Write a portable inventory of indexed CKD files and their SHA-256 digests."""
        collection_root = Path(root).resolve()
        if not collection_root.is_dir():
            raise CatalogError(f"Knowledge directory does not exist: {collection_root}")

        records = self.list_resources(limit=2**31 - 1)
        indexed_paths = {record.relative_path: record for record in records}
        source_paths = self._resource_files(collection_root)
        discovered_paths = {path.relative_to(collection_root).as_posix() for path in source_paths}
        if discovered_paths != set(indexed_paths):
            raise CatalogError(
                "The catalog does not match the current CKD file inventory; run catalog scan first."
            )

        manifest_resources: list[dict[str, Any]] = []
        for path in source_paths:
            relative_path = path.relative_to(collection_root).as_posix()
            record = indexed_paths[relative_path]
            size = path.stat().st_size
            digest = _sha256(path)
            if size != record.file_size or digest != record.sha256:
                raise CatalogError(
                    f"Resource '{relative_path}' changed since the last catalog scan; run catalog scan first."
                )
            manifest_resources.append(
                {"id": record.resource_id, "path": relative_path, "sha256": digest, "size": size}
            )

        destination = Path(output)
        if destination.resolve() in {path.resolve() for path in source_paths}:
            raise CatalogError("Manifest output must not overwrite a CKD source file.")
        manifest = {
            "format": MANIFEST_FORMAT,
            "format_version": MANIFEST_FORMAT_VERSION,
            "resource_count": len(manifest_resources),
            "resources": manifest_resources,
        }
        temporary: Path | None = None
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            temporary = destination.with_name(destination.name + ".tmp")
            temporary.write_text(
                json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            temporary.replace(destination)
        except OSError as exc:
            raise CatalogError(f"Cannot write catalog manifest '{destination}': {exc}") from exc
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
        return len(manifest_resources)

    def verify_manifest(
        self,
        manifest_path: str | Path,
        root: str | Path,
    ) -> int:
        """Verify a portable manifest against CKD files without changing the catalog."""
        collection_root = Path(root).resolve()
        if not collection_root.is_dir():
            raise CatalogError(f"Knowledge directory does not exist: {collection_root}")
        try:
            with Path(manifest_path).open("r", encoding="utf-8") as stream:
                manifest = json.load(stream)
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            raise CatalogError(f"Cannot read catalog manifest '{manifest_path}': {exc}") from exc

        if not isinstance(manifest, dict):
            raise CatalogError("Catalog manifest root must be a JSON object.")
        if manifest.get("format") != MANIFEST_FORMAT:
            raise CatalogError("Unsupported catalog manifest format.")
        manifest_version = manifest.get("format_version")
        if (
            isinstance(manifest_version, bool)
            or not isinstance(manifest_version, int)
            or manifest_version != MANIFEST_FORMAT_VERSION
        ):
            raise CatalogError("Unsupported catalog manifest version.")
        entries = manifest.get("resources")
        resource_count = manifest.get("resource_count")
        if (
            not isinstance(entries, list)
            or isinstance(resource_count, bool)
            or not isinstance(resource_count, int)
            or resource_count != len(entries)
        ):
            raise CatalogError("Catalog manifest resource_count does not match its resources array.")

        expected: dict[str, tuple[str, str, int]] = {}
        seen_ids: set[str] = set()
        for entry in entries:
            if not isinstance(entry, dict) or set(entry) != {"id", "path", "sha256", "size"}:
                raise CatalogError("Each manifest resource must contain exactly id, path, sha256, and size.")
            resource_id = entry["id"]
            relative = entry["path"]
            digest = entry["sha256"]
            size = entry["size"]
            if not isinstance(resource_id, str) or not resource_id:
                raise CatalogError("Manifest resource IDs must be non-empty strings.")
            if resource_id in seen_ids:
                raise CatalogError(f"Duplicate resource ID in manifest: {resource_id}")
            if not isinstance(relative, str) or not relative or "\\\\" in relative:
                raise CatalogError(f"Invalid portable resource path: {relative!r}")
            portable_path = PurePosixPath(relative)
            if (
                portable_path.is_absolute()
                or portable_path.as_posix() != relative
                or any(part in {"", ".", ".."} for part in portable_path.parts)
            ):
                raise CatalogError(f"Unsafe resource path in manifest: {relative!r}")
            if not isinstance(digest, str) or re.fullmatch(r"[0-9a-f]{64}", digest) is None:
                raise CatalogError(f"Invalid SHA-256 digest for resource '{resource_id}'.")
            if isinstance(size, bool) or not isinstance(size, int) or size < 0:
                raise CatalogError(f"Invalid file size for resource '{resource_id}'.")
            if relative in expected:
                raise CatalogError(f"Duplicate resource path in manifest: {relative}")
            expected[relative] = (resource_id, digest, size)
            seen_ids.add(resource_id)

        actual_files = self._resource_files(collection_root)
        actual_paths = {path.relative_to(collection_root).as_posix() for path in actual_files}
        if actual_paths != set(expected):
            missing = sorted(set(expected) - actual_paths)
            extra = sorted(actual_paths - set(expected))
            raise CatalogError(
                f"Manifest inventory does not match collection files. Missing: {missing}; extra: {extra}"
            )

        for path in actual_files:
            relative = path.relative_to(collection_root).as_posix()
            resource_id, expected_digest, expected_size = expected[relative]
            if not path.resolve().is_relative_to(collection_root):
                raise CatalogError(f"Manifest path escapes the collection root: {relative}")
            actual_size = path.stat().st_size
            actual_digest = _sha256(path)
            if actual_size != expected_size or actual_digest != expected_digest:
                raise CatalogError(f"Integrity check failed for resource '{relative}'.")
            document = _read_ckd(path)
            actual_id = document["metadata"].get("id")
            if actual_id != resource_id:
                raise CatalogError(
                    f"Resource ID mismatch for '{relative}': manifest has '{resource_id}', file has '{actual_id}'."
                )

        return len(entries)

    def restore_manifest(
        self,
        manifest_path: str | Path,
        root: str | Path,
        schemas_dir: str | Path,
    ) -> int:
        """Verify a manifest, then rebuild the local index from canonical CKD files."""
        verified_count = self.verify_manifest(manifest_path, root)
        restored_count = self.scan(root, schemas_dir)
        if restored_count != verified_count:
            raise CatalogError(
                "The CKD inventory changed between manifest verification and catalog rebuild."
            )
        return restored_count


    def search_resources(self, query: str, limit: int = 100) -> list[CatalogRecord]:
        """Search indexed metadata using a Unicode-aware case-insensitive substring match."""
        needle = query.strip().casefold()
        if not needle:
            raise CatalogError("Search query must not be empty.")
        if limit < 1:
            raise CatalogError("Limit must be a positive integer.")

        connection = self._connect()
        try:
            cursor = connection.execute(
                """
                SELECT resource_id, title, resource_type, version, language,
                       relative_path, sha256, file_size, license_status, review_status,
                       metadata_json
                FROM catalog_resources
                ORDER BY title COLLATE NOCASE, resource_id
                """
            )
            matches: list[CatalogRecord] = []
            for row in cursor:
                searchable = " ".join(
                    str(row[key])
                    for key in (
                        "resource_id", "title", "resource_type", "version",
                        "language", "relative_path", "metadata_json",
                    )
                )
                if needle in searchable.casefold():
                    values = {key: row[key] for key in row.keys() if key != "metadata_json"}
                    matches.append(CatalogRecord(**values))
                    if len(matches) >= limit:
                        break
            return matches
        except sqlite3.Error as exc:
            raise CatalogError(f"Cannot search catalog resources: {exc}") from exc
        finally:
            connection.close()

    def get_resource(self, resource_id: str) -> dict[str, Any] | None:
        connection = self._connect()
        try:
            row = connection.execute(
                """
                SELECT resource_id, title, resource_type, version, language,
                       relative_path, sha256, file_size, license_status,
                       review_status, metadata_json
                FROM catalog_resources WHERE resource_id = ?
                """,
                (resource_id,),
            ).fetchone()
            if row is None:
                return None
            result = dict(row)
            result["metadata"] = json.loads(result.pop("metadata_json"))
            return result
        except (sqlite3.Error, json.JSONDecodeError) as exc:
            raise CatalogError(f"Cannot inspect catalog resource '{resource_id}': {exc}") from exc
        finally:
            connection.close()
