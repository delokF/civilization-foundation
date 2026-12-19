from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

from civilization_foundation.cli import main
from civilization_foundation.integrity import IntegrityError, create_manifest, verify_manifest

ROOT = Path(__file__).resolve().parents[1]
SOURCE_CKD = ROOT / "knowledge/mathematics/arithmetic/counting-numbers-and-zero.ckd.json"
SOURCE_CATEGORY = ROOT / "knowledge/categories/mathematics-arithmetic.json"


def make_collection(root: Path) -> Path:
    (root / "categories").mkdir(parents=True)
    (root / "mathematics").mkdir()
    shutil.copyfile(SOURCE_CATEGORY, root / "categories" / "arithmetic.json")
    shutil.copyfile(SOURCE_CKD, root / "mathematics" / "numbers.ckd.json")
    (root / "README.md").write_text("# Local archive\n", encoding="utf-8")
    return root


def test_manifest_covers_every_file_and_is_deterministic(tmp_path: Path) -> None:
    root = make_collection(tmp_path / "knowledge")
    manifest = tmp_path / "integrity.json"

    assert create_manifest(root, manifest) == 3
    first = manifest.read_text(encoding="utf-8")
    payload = json.loads(first)
    assert payload["format"] == "civilization-collection-integrity"
    assert payload["file_count"] == 3
    assert {entry["path"] for entry in payload["files"]} == {
        "README.md",
        "categories/arithmetic.json",
        "mathematics/numbers.ckd.json",
    }
    assert verify_manifest(manifest, root) == 3

    assert create_manifest(root, manifest) == 3
    assert manifest.read_text(encoding="utf-8") == first


def test_manifest_detects_non_ckd_file_modification(tmp_path: Path) -> None:
    root = make_collection(tmp_path / "knowledge")
    manifest = tmp_path / "integrity.json"
    create_manifest(root, manifest)

    category = root / "categories" / "arithmetic.json"
    record = json.loads(category.read_text(encoding="utf-8"))
    record["labels"]["en"] += " changed"
    category.write_text(json.dumps(record), encoding="utf-8")

    with pytest.raises(IntegrityError, match="Integrity check failed"):
        verify_manifest(manifest, root)


def test_manifest_detects_added_and_missing_files(tmp_path: Path) -> None:
    root = make_collection(tmp_path / "knowledge")
    manifest = tmp_path / "integrity.json"
    create_manifest(root, manifest)

    (root / "new-file.txt").write_text("extra", encoding="utf-8")
    with pytest.raises(IntegrityError, match="inventory mismatch"):
        verify_manifest(manifest, root)

    (root / "new-file.txt").unlink()
    (root / "README.md").unlink()
    with pytest.raises(IntegrityError, match="inventory mismatch"):
        verify_manifest(manifest, root)


def test_manifest_must_be_written_outside_collection(tmp_path: Path) -> None:
    root = make_collection(tmp_path / "knowledge")
    with pytest.raises(IntegrityError, match="outside the collection root"):
        create_manifest(root, root / "integrity.json")


def test_manifest_rejects_unsafe_paths(tmp_path: Path) -> None:
    root = make_collection(tmp_path / "knowledge")
    manifest = tmp_path / "integrity.json"
    create_manifest(root, manifest)
    payload = json.loads(manifest.read_text(encoding="utf-8"))
    payload["files"][0]["path"] = "../outside.txt"
    manifest.write_text(json.dumps(payload), encoding="utf-8")

    with pytest.raises(IntegrityError, match="Unsafe file path"):
        verify_manifest(manifest, root)


def test_manifest_rejects_symbolic_links(tmp_path: Path) -> None:
    root = make_collection(tmp_path / "knowledge")
    target = tmp_path / "outside.txt"
    target.write_text("outside", encoding="utf-8")
    link = root / "external.txt"
    try:
        link.symlink_to(target)
    except (OSError, NotImplementedError):
        pytest.skip("Symbolic links are not available in this environment.")

    with pytest.raises(IntegrityError, match="symbolic link"):
        create_manifest(root, tmp_path / "integrity.json")


def test_integrity_cli_create_and_verify(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    root = make_collection(tmp_path / "knowledge")
    manifest = tmp_path / "integrity.json"

    assert main(["integrity", "create", "--root", str(root), "--output", str(manifest)]) == 0
    assert "CREATED: integrity manifest for 3 file(s)" in capsys.readouterr().out

    assert main(["integrity", "verify", "--root", str(root), "--manifest", str(manifest)]) == 0
    assert "VERIFIED: 3 collection file(s)" in capsys.readouterr().out
