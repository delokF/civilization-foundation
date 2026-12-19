"""Rebuildable SQLite index for portable Civilization Knowledge files."""

from __future__ import annotations

import hashlib
import json
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from civilization_foundation.collection import validate_collection
from civilization_foundation.validator import DocumentReadError, ValidationSetupError


CATALOG_SCHEMA_VERSION = 1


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

        try:
            issues = validate_collection(collection_root, schemas_dir)
        except (DocumentReadError, ValidationSetupError) as exc:
            raise CatalogError(str(exc)) from exc
        if issues:
            preview = "\\n".join(f"- {issue}" for issue in issues[:20])
            remainder = len(issues) - min(len(issues), 20)
            if remainder:
                preview += f"\\n- ... and {remainder} more issue(s)"
            raise CatalogError(
                f"Collection validation failed with {len(issues)} issue(s); "
                f"the existing catalog was not changed.\\n{preview}"
            )

        records: list[tuple[Any, ...]] = []
        for path in sorted(collection_root.rglob("*.ckd.json")):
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
