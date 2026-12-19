from __future__ import annotations

import json
from pathlib import Path

import civilization_foundation.collection as collection_module
from civilization_foundation.collection import validate_collection

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "schemas" / "v0.1"
KNOWLEDGE = ROOT / "knowledge"
SOURCE_MANITOBA = ROOT / "knowledge/sources/manitoba-grade-6-mathematics-2014.json"


def copy_required_sources(root: Path) -> None:
    source_dir = root / "sources"
    source_dir.mkdir(exist_ok=True)
    (source_dir / SOURCE_MANITOBA.name).write_bytes(SOURCE_MANITOBA.read_bytes())


def test_current_knowledge_collection_has_valid_schema_and_references() -> None:
    assert validate_collection(KNOWLEDGE, SCHEMAS) == []


def test_missing_category_reference_is_reported(tmp_path: Path) -> None:
    category = {
        "schema_version": "0.1",
        "id": "category.example",
        "labels": {"en": "Example"},
        "status": "active",
    }
    (tmp_path / "categories").mkdir()
    (tmp_path / "categories" / "example.json").write_text(
        json.dumps(category), encoding="utf-8"
    )

    resource = json.loads(
        (ROOT / "knowledge/mathematics/arithmetic/counting-numbers-and-zero.ckd.json").read_text(
            encoding="utf-8"
        )
    )
    resource["metadata"]["category_ids"] = ["category.missing"]
    (tmp_path / "math").mkdir()
    (tmp_path / "math" / "resource.ckd.json").write_text(
        json.dumps(resource), encoding="utf-8"
    )
    copy_required_sources(tmp_path)

    issues = validate_collection(tmp_path, SCHEMAS)

    assert any(issue.code == "missing_category" for issue in issues)


def test_duplicate_resource_ids_are_reported(tmp_path: Path) -> None:
    original = ROOT / "knowledge/mathematics/arithmetic/counting-numbers-and-zero.ckd.json"
    content = original.read_text(encoding="utf-8")
    (tmp_path / "first").mkdir()
    (tmp_path / "second").mkdir()
    (tmp_path / "first" / "one.ckd.json").write_text(content, encoding="utf-8")
    (tmp_path / "second" / "two.ckd.json").write_text(content, encoding="utf-8")
    copy_required_sources(tmp_path)

    issues = validate_collection(tmp_path, SCHEMAS)

    assert any(issue.code == "duplicate_id" for issue in issues)


def test_learning_path_prerequisite_cycle_is_reported(tmp_path: Path) -> None:
    import copy

    resource = json.loads(
        (ROOT / "knowledge/mathematics/arithmetic/counting-numbers-and-zero.ckd.json").read_text(
            encoding="utf-8"
        )
    )
    (tmp_path / "math").mkdir()
    (tmp_path / "math" / "resource.ckd.json").write_text(
        json.dumps(resource), encoding="utf-8"
    )
    copy_required_sources(tmp_path)

    learning_path = {
        "schema_version": "0.1",
        "id": "path.example",
        "title": "Example path",
        "version": "0.1.0",
        "language": "en",
        "goals": ["Test prerequisite validation"],
        "steps": [
            {
                "id": "step-a",
                "resource_id": resource["metadata"]["id"],
                "order": 1,
                "prerequisite_step_ids": ["step-b"],
            },
            {
                "id": "step-b",
                "resource_id": resource["metadata"]["id"],
                "order": 2,
                "prerequisite_step_ids": ["step-a"],
            },
        ],
    }
    (tmp_path / "learning-paths").mkdir()
    (tmp_path / "learning-paths" / "example.json").write_text(
        json.dumps(learning_path), encoding="utf-8"
    )

    issues = validate_collection(tmp_path, SCHEMAS)

    assert any(issue.code == "learning_path_cycle" for issue in issues)

def test_collection_loads_schema_registry_only_once(monkeypatch) -> None:
    original_loader = collection_module.load_schema_registry
    calls = 0

    def counted_loader(schemas_dir):
        nonlocal calls
        calls += 1
        return original_loader(schemas_dir)

    monkeypatch.setattr(collection_module, "load_schema_registry", counted_loader)

    assert collection_module.validate_collection(KNOWLEDGE, SCHEMAS) == []
    assert calls == 1
