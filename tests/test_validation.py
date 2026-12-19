from __future__ import annotations

import json
from pathlib import Path

import pytest

from civilization_foundation.validator import (
    DocumentReadError,
    ValidationSetupError,
    validate_document,
)

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "schemas" / "v0.1"
CKD_SCHEMA = SCHEMAS / "ckd.schema.json"
EXAMPLE = ROOT / "examples" / "basic-electricity-intro.ckd.json"


def test_basic_electricity_example_validates_with_relative_schema_reference() -> None:
    assert validate_document(EXAMPLE, CKD_SCHEMA, SCHEMAS) == []


def test_missing_required_field_is_reported(tmp_path: Path) -> None:
    document = {
        "schema_version": "0.1",
        "metadata": {},
        "content": {"format": "markdown", "body": "Test"},
    }
    path = tmp_path / "invalid.ckd.json"
    path.write_text(json.dumps(document), encoding="utf-8")

    issues = validate_document(path, CKD_SCHEMA, SCHEMAS)

    assert issues
    assert any("required property" in issue.message for issue in issues)


def test_non_object_json_root_is_rejected(tmp_path: Path) -> None:
    path = tmp_path / "array.json"
    path.write_text("[]", encoding="utf-8")
    with pytest.raises(DocumentReadError, match="root"):
        validate_document(path, CKD_SCHEMA, SCHEMAS)


def test_malformed_json_is_reported_as_read_error(tmp_path: Path) -> None:
    path = tmp_path / "broken.json"
    path.write_text("{not-json", encoding="utf-8")
    with pytest.raises(DocumentReadError, match="Cannot read JSON"):
        validate_document(path, CKD_SCHEMA, SCHEMAS)


def test_missing_schema_directory_is_reported(tmp_path: Path) -> None:
    with pytest.raises(ValidationSetupError, match="does not exist"):
        validate_document(EXAMPLE, CKD_SCHEMA, tmp_path / "missing")
