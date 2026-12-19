from __future__ import annotations

import json
import shutil
import sqlite3
from pathlib import Path

import pytest

from civilization_foundation.catalog import CatalogError, ResourceCatalog
from civilization_foundation.cli import main

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "schemas" / "v0.1"
SOURCE_CKD = ROOT / "knowledge/mathematics/arithmetic/counting-numbers-and-zero.ckd.json"
SOURCE_CATEGORY = ROOT / "knowledge/categories/mathematics-arithmetic.json"
SOURCE_MANITOBA = ROOT / "knowledge/sources/manitoba-grade-6-mathematics-2014.json"


def make_collection(root: Path, *, unicode_directory: bool = False) -> Path:
    category_dir = root / "categories"
    source_dir = root / "sources"
    resource_dir = root / ("数学" if unicode_directory else "mathematics")
    category_dir.mkdir(parents=True)
    source_dir.mkdir(parents=True)
    resource_dir.mkdir(parents=True)
    shutil.copyfile(SOURCE_CATEGORY, category_dir / "arithmetic.json")
    shutil.copyfile(SOURCE_MANITOBA, source_dir / "manitoba-grade-6-mathematics-2014.json")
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


def test_catalog_cli_scan_list_and_show(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    root = make_collection(tmp_path / "knowledge")
    database = tmp_path / "catalog.sqlite3"

    assert main([
        "catalog", "scan", "--root", str(root),
        "--schemas-dir", str(SCHEMAS), "--database", str(database),
    ]) == 0
    assert "INDEXED: 1 resource(s)" in capsys.readouterr().out

    assert main(["catalog", "list", "--database", str(database)]) == 0
    assert "Counting Numbers and Zero" in capsys.readouterr().out

    assert main(["catalog", "search", "COUNTING", "--database", str(database)]) == 0
    assert "Counting Numbers and Zero" in capsys.readouterr().out

    assert main([
        "catalog", "show",
        "cf:knowledge:mathematics:counting-numbers-and-zero",
        "--database", str(database),
    ]) == 0
    assert '"title": "Counting Numbers and Zero"' in capsys.readouterr().out

    manifest = tmp_path / "catalog-manifest.json"
    assert main([
        "catalog", "export", "--root", str(root),
        "--output", str(manifest), "--database", str(database),
    ]) == 0
    assert "EXPORTED: 1 resource(s)" in capsys.readouterr().out

    assert main([
        "catalog", "verify", "--manifest", str(manifest), "--root", str(root),
    ]) == 0
    assert "VERIFIED: 1 resource(s)" in capsys.readouterr().out

    restored_database = tmp_path / "restored.sqlite3"
    assert main([
        "catalog", "restore", "--manifest", str(manifest),
        "--root", str(root), "--schemas-dir", str(SCHEMAS),
        "--database", str(restored_database),
    ]) == 0
    assert "RESTORED: 1 resource(s)" in capsys.readouterr().out
    assert ResourceCatalog(restored_database).list_resources()


def test_newer_database_schema_is_rejected_without_modification(tmp_path: Path) -> None:
    database = tmp_path / "catalog.sqlite3"
    connection = sqlite3.connect(database)
    connection.execute("PRAGMA user_version = 99")
    connection.close()

    catalog = ResourceCatalog(database)
    with pytest.raises(CatalogError, match="newer than supported"):
        catalog.list_resources()

    connection = sqlite3.connect(database)
    assert connection.execute("PRAGMA user_version").fetchone()[0] == 99
    connection.close()


def test_manifest_export_and_restore_rebuild_catalog(tmp_path: Path) -> None:
    root = make_collection(tmp_path / "knowledge")
    source_catalog = ResourceCatalog(tmp_path / "source.sqlite3")
    restored_catalog = ResourceCatalog(tmp_path / "restored.sqlite3")
    source_catalog.scan(root, SCHEMAS)
    manifest = tmp_path / "portable-manifest.json"

    assert source_catalog.export_manifest(root, manifest) == 1
    assert source_catalog.verify_manifest(manifest, root) == 1
    payload = json.loads(manifest.read_text(encoding="utf-8"))
    assert payload["format"] == "civilization-resource-catalog"
    assert payload["resource_count"] == 1
    assert payload["resources"][0]["sha256"] == source_catalog.list_resources()[0].sha256

    assert restored_catalog.restore_manifest(manifest, root, SCHEMAS) == 1
    assert restored_catalog.list_resources() == source_catalog.list_resources()


def test_manifest_restore_rejects_modified_source_file(tmp_path: Path) -> None:
    root = make_collection(tmp_path / "knowledge")
    catalog = ResourceCatalog(tmp_path / "catalog.sqlite3")
    catalog.scan(root, SCHEMAS)
    manifest = tmp_path / "manifest.json"
    catalog.export_manifest(root, manifest)
    before = catalog.list_resources()

    resource_file = root / "mathematics" / "numbers.ckd.json"
    document = json.loads(resource_file.read_text(encoding="utf-8"))
    document["metadata"]["title"] += " changed"
    resource_file.write_text(json.dumps(document), encoding="utf-8")

    with pytest.raises(CatalogError, match="Integrity check failed"):
        catalog.verify_manifest(manifest, root)
    with pytest.raises(CatalogError, match="Integrity check failed"):
        catalog.restore_manifest(manifest, root, SCHEMAS)
    assert catalog.list_resources() == before


def test_manifest_restore_rejects_unsafe_paths(tmp_path: Path) -> None:
    root = make_collection(tmp_path / "knowledge")
    catalog = ResourceCatalog(tmp_path / "catalog.sqlite3")
    catalog.scan(root, SCHEMAS)
    manifest = tmp_path / "manifest.json"
    catalog.export_manifest(root, manifest)
    payload = json.loads(manifest.read_text(encoding="utf-8"))
    payload["resources"][0]["path"] = "../outside.ckd.json"
    manifest.write_text(json.dumps(payload), encoding="utf-8")

    with pytest.raises(CatalogError, match="Unsafe resource path"):
        catalog.restore_manifest(manifest, root, SCHEMAS)


def test_export_rejects_stale_catalog_after_source_changes(tmp_path: Path) -> None:
    root = make_collection(tmp_path / "knowledge")
    catalog = ResourceCatalog(tmp_path / "catalog.sqlite3")
    catalog.scan(root, SCHEMAS)
    source = root / "mathematics" / "numbers.ckd.json"
    document = json.loads(source.read_text(encoding="utf-8"))
    document["metadata"]["title"] += " changed"
    source.write_text(json.dumps(document), encoding="utf-8")

    with pytest.raises(CatalogError, match="changed since the last catalog scan"):
        catalog.export_manifest(root, tmp_path / "manifest.json")


def test_search_is_unicode_casefolded_and_matches_metadata(tmp_path: Path) -> None:
    root = make_collection(tmp_path / "knowledge", unicode_directory=True)
    catalog = ResourceCatalog(tmp_path / "catalog.sqlite3")
    catalog.scan(root, SCHEMAS)

    assert len(catalog.search_resources("COUNTING")) == 1
    assert len(catalog.search_resources("数学")) == 1
    assert len(catalog.search_resources("science.mathematics.arithmetic")) == 1
    assert catalog.search_resources("not present") == []


def test_search_rejects_empty_query_and_nonpositive_limit(tmp_path: Path) -> None:
    catalog = ResourceCatalog(tmp_path / "catalog.sqlite3")
    with pytest.raises(CatalogError, match="must not be empty"):
        catalog.search_resources("   ")
    with pytest.raises(CatalogError, match="positive integer"):
        catalog.search_resources("numbers", 0)
