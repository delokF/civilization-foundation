"""Portable SHA-256 manifests for complete local knowledge collections."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path, PurePosixPath
from typing import Any


MANIFEST_FORMAT = "civilization-collection-integrity"
MANIFEST_FORMAT_VERSION = 1


class IntegrityError(Exception):
    """Raised when an integrity manifest cannot be created or verified safely."""


def _collection_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(root.rglob("*")):
        if path.is_symlink() or not path.resolve().is_relative_to(root):
            raise IntegrityError(f"Collection contains a symbolic link: {path}")
        if path.is_dir():
            continue
        if not path.is_file():
            raise IntegrityError(f"Collection contains a non-regular file: {path}")
        files.append(path)
    return files


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    try:
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
    except OSError as exc:
        raise IntegrityError(f"Cannot read collection file '{path}': {exc}") from exc
    return digest.hexdigest()


def create_manifest(root: str | Path, output: str | Path) -> int:
    """Create a deterministic manifest covering every regular file under root."""
    collection_root = Path(root).resolve()
    if not collection_root.is_dir():
        raise IntegrityError(f"Collection directory does not exist: {collection_root}")

    destination = Path(output)
    if destination.resolve().is_relative_to(collection_root):
        raise IntegrityError("Integrity manifest must be stored outside the collection root.")

    entries: list[dict[str, Any]] = []
    for path in _collection_files(collection_root):
        entries.append(
            {
                "path": path.relative_to(collection_root).as_posix(),
                "size": path.stat().st_size,
                "sha256": _sha256(path),
            }
        )

    manifest = {
        "format": MANIFEST_FORMAT,
        "format_version": MANIFEST_FORMAT_VERSION,
        "file_count": len(entries),
        "files": entries,
    }
    temporary: Path | None = None
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        temporary = destination.with_name(destination.name + ".tmp")
        temporary.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\\n",
            encoding="utf-8",
        )
        temporary.replace(destination)
    except OSError as exc:
        raise IntegrityError(f"Cannot write integrity manifest '{destination}': {exc}") from exc
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return len(entries)


def verify_manifest(manifest_path: str | Path, root: str | Path) -> int:
    """Verify exact collection inventory, file sizes, and SHA-256 digests."""
    collection_root = Path(root).resolve()
    if not collection_root.is_dir():
        raise IntegrityError(f"Collection directory does not exist: {collection_root}")
    try:
        with Path(manifest_path).open("r", encoding="utf-8") as stream:
            manifest = json.load(stream)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise IntegrityError(f"Cannot read integrity manifest '{manifest_path}': {exc}") from exc

    if not isinstance(manifest, dict):
        raise IntegrityError("Integrity manifest root must be a JSON object.")
    if set(manifest) != {"format", "format_version", "file_count", "files"}:
        raise IntegrityError("Integrity manifest has missing or unsupported top-level fields.")
    if manifest.get("format") != MANIFEST_FORMAT:
        raise IntegrityError("Unsupported integrity manifest format.")
    version = manifest.get("format_version")
    if isinstance(version, bool) or not isinstance(version, int) or version != MANIFEST_FORMAT_VERSION:
        raise IntegrityError("Unsupported integrity manifest version.")

    entries = manifest.get("files")
    count = manifest.get("file_count")
    if (
        not isinstance(entries, list)
        or isinstance(count, bool)
        or not isinstance(count, int)
        or count != len(entries)
    ):
        raise IntegrityError("Integrity manifest file_count does not match its files array.")

    expected: dict[str, tuple[int, str]] = {}
    for entry in entries:
        if not isinstance(entry, dict) or set(entry) != {"path", "size", "sha256"}:
            raise IntegrityError("Each manifest file must contain exactly path, size, and sha256.")
        relative = entry["path"]
        size = entry["size"]
        digest = entry["sha256"]
        if not isinstance(relative, str) or not relative or "\\\\" in relative:
            raise IntegrityError(f"Invalid portable file path: {relative!r}")
        portable = PurePosixPath(relative)
        if (
            portable.is_absolute()
            or portable.as_posix() != relative
            or any(part in {"", ".", ".."} for part in portable.parts)
        ):
            raise IntegrityError(f"Unsafe file path in integrity manifest: {relative!r}")
        if isinstance(size, bool) or not isinstance(size, int) or size < 0:
            raise IntegrityError(f"Invalid file size for '{relative}'.")
        if not isinstance(digest, str) or re.fullmatch(r"[0-9a-f]{64}", digest) is None:
            raise IntegrityError(f"Invalid SHA-256 digest for '{relative}'.")
        if relative in expected:
            raise IntegrityError(f"Duplicate file path in integrity manifest: {relative}")
        expected[relative] = (size, digest)

    actual_files = _collection_files(collection_root)
    actual_paths = {path.relative_to(collection_root).as_posix() for path in actual_files}
    if actual_paths != set(expected):
        missing = sorted(set(expected) - actual_paths)
        extra = sorted(actual_paths - set(expected))
        raise IntegrityError(
            f"Integrity manifest inventory mismatch. Missing: {missing}; extra: {extra}"
        )

    for path in actual_files:
        relative = path.relative_to(collection_root).as_posix()
        expected_size, expected_digest = expected[relative]
        if path.stat().st_size != expected_size or _sha256(path) != expected_digest:
            raise IntegrityError(f"Integrity check failed for '{relative}'.")
    return len(entries)
