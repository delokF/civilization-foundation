from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

from civilization_foundation.catalog import CatalogError, ResourceCatalog

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "schemas" / "v0.1"
SOURCE_CKD = ROOT / "knowledge/mathematics/arithmetic/counting-numbers-and-zero.ckd.json"
SOURCE_CATEGORY = ROOT / "knowledge/categories/mathematics-arithmetic.json"


def make_collection(root: Path, *, unicode_directory: bool = False) -> Path:
    category_dir = root / "categories"
    resource_dir = root / ("数学" if unicode_directory else "mathematics")
    category_dir.mkdir(parents=True)
    resource_dir.mkdir(parents=True)
    shutil.copyfile(SOURCE_CATEGORY, category_dir / "arithmetic.json")
    shutil.copyfile(SOURCE_CKD, resource_dir / "numbers.ckd.json")
    return root


def test_scan_indexes_valid_resources_and_repeated_scan_is_idempotent(tmp_path: Path) -> None:
    root = make_collection(tmp_path / "knowledge")
    catalog = ResourceCatalog(tmp_path / "catalog.sqlite3")

    assert catalog.scan(root, SCHEMAS) == 1
    first = catalog.list_resources()
    assert len(first) == 1
    assert first[0].resource_id == "cf:knowledge:mathematics:counting-numbers-and-zero"
    assert first[0].relative_path == "mathematics/numbers.ckd.json"
    assert len(first[0].sha256) == 64

    assert catalog.scan(root, SCHEMAS) == 1
    assert catalog.list_resources() == first


def test_show_returns_metadata_snapshot(tmp_path: Path) -> None:
    root = make_collection(tmp_path / "knowledge")
    catalog = ResourceCatalog(tmp_path / "catalog.sqlite3")
    catalog.scan(root, SCHEMAS)

    record = catalog.get_resource("cf:knowledge:mathematics:counting-numbers-and-zero")

    assert record is not None
    assert record["metadata"]["title"] == "Counting Numbers and Zero"
    assert record["review_status"] == "unreviewed"


def test_scan_rejects_invalid_collection_without_replacing_existing_index(tmp_path: Path) -> None:
    root = make_collection(tmp_path / "knowledge")
    catalog = ResourceCatalog(tmp_path / "catalog.sqlite3")
    catalog.scan(root, SCHEMAS)
    before = catalog.list_resources()

    broken = root / "mathematics" / "broken.ckd.json"
    broken.write_text("{ invalid json", encoding="utf-8")

    with pytest.raises(CatalogError, match="Collection validation failed"):
        catalog.scan(root, SCHEMAS)

    assert catalog.list_resources() == before


def test_scan_removes_stale_entries_after_source_file_is_removed(tmp_path: Path) -> None:
    root = make_collection(tmp_path / "knowledge")
    catalog = ResourceCatalog(tmp_path / "catalog.sqlite3")
    catalog.scan(root, SCHEMAS)

    (root / "mathematics" / "numbers.ckd.json").unlink()
    assert catalog.scan(root, SCHEMAS) == 0
    assert catalog.list_resources() == []


def test_scan_supports_unicode_paths(tmp_path: Path) -> None:
    root = make_collection(tmp_path / "knowledge", unicode_directory=True)
    catalog = ResourceCatalog(tmp_path / "catalog.sqlite3")

    assert catalog.scan(root, SCHEMAS) == 1
    assert catalog.list_resources()[0].relative_path == "数学/numbers.ckd.json"


def test_list_limit_must_be_positive(tmp_path: Path) -> None:
    catalog = ResourceCatalog(tmp_path / "catalog.sqlite3")
    with pytest.raises(CatalogError, match="positive integer"):
        catalog.list_resources(0)


def test_show_returns_none_for_unknown_id(tmp_path: Path) -> None:
    catalog = ResourceCatalog(tmp_path / "catalog.sqlite3")
    assert catalog.get_resource("missing.resource") is None
