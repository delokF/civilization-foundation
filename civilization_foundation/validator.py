"""Validation for Civilization Foundation JSON resources."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource


class ValidationSetupError(Exception):
    """Raised when schemas cannot be loaded or checked."""


class DocumentReadError(Exception):
    """Raised when a document cannot be read as JSON."""


@dataclass(frozen=True, order=True)
class ValidationIssue:
    """One machine-readable document validation issue."""

    instance_path: str
    message: str
    schema_path: str

    def __str__(self) -> str:
        return f"{self.instance_path or '$'}: {self.message}"


def _read_json(path: Path) -> dict[str, Any]:
    try:
        with path.open("r", encoding="utf-8") as stream:
            value = json.load(stream)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise DocumentReadError(f"Cannot read JSON document '{path}': {exc}") from exc

    if not isinstance(value, dict):
        raise DocumentReadError(f"JSON document '{path}' must contain an object at its root.")
    return value


def load_schema_registry(
    schemas_dir: str | Path,
) -> tuple[dict[str, dict[str, Any]], Registry]:
    """Load and meta-validate all schemas in a directory.

    Schemas are indexed by filename and registered by their declared $id,
    allowing local relative references such as resource.schema.json.
    """
    directory = Path(schemas_dir)
    if not directory.is_dir():
        raise ValidationSetupError(f"Schema directory does not exist: {directory}")

    schemas: dict[str, dict[str, Any]] = {}
    resources: list[tuple[str, Resource]] = []

    for schema_path in sorted(directory.glob("*.schema.json")):
        schema = _read_json(schema_path)
        try:
            Draft202012Validator.check_schema(schema)
        except Exception as exc:
            raise ValidationSetupError(f"Invalid JSON Schema '{schema_path}': {exc}") from exc

        schema_id = schema.get("$id")
        if not isinstance(schema_id, str) or not schema_id:
            raise ValidationSetupError(f"Schema '{schema_path}' must declare a non-empty $id.")
        if schema_path.name in schemas:
            raise ValidationSetupError(f"Duplicate schema filename: {schema_path.name}")

        schemas[schema_path.name] = schema
        resources.append((schema_id, Resource.from_contents(schema)))

    if not schemas:
        raise ValidationSetupError(f"No schema files found in {directory}")

    return schemas, Registry().with_resources(resources)


def _validate_instance(
    document: dict[str, Any],
    schema: dict[str, Any],
    registry: Registry,
) -> list[ValidationIssue]:
    return _validate_instance(document, schema, registry)


def validate_data(
    document: dict[str, Any],
    schema_name: str,
    schemas: dict[str, dict[str, Any]],
    registry: Registry,
) -> list[ValidationIssue]:
    """Validate an already-read JSON object using a previously loaded schema registry."""
    if not isinstance(document, dict):
        raise DocumentReadError("JSON document must contain an object at its root.")
    schema = schemas.get(schema_name)
    if schema is None:
        raise ValidationSetupError(f"Schema '{schema_name}' is not present in the loaded schema registry.")
    return _validate_instance(document, schema, registry)


def validate_document(
    document_path: str | Path,
    schema_path: str | Path,
    schemas_dir: str | Path,
) -> list[ValidationIssue]:
    """Validate a JSON document against a schema and its local references."""
    document_file = Path(document_path)
    schema_file = Path(schema_path)
    document = _read_json(document_file)
    schemas, registry = load_schema_registry(schemas_dir)

    try:
        schema = _read_json(schema_file)
    except DocumentReadError as exc:
        raise ValidationSetupError(str(exc)) from exc

    if schema_file.name not in schemas:
        raise ValidationSetupError(
            f"Schema '{schema_file.name}' is not present in schema directory '{Path(schemas_dir)}'."
        )

    validator = Draft202012Validator(
        schema,
        registry=registry,
        format_checker=FormatChecker(),
    )
    issues = [
        ValidationIssue(
            instance_path="/" + "/".join(str(part) for part in error.absolute_path)
            if error.absolute_path else "",
            message=error.message,
            schema_path="/" + "/".join(str(part) for part in error.absolute_schema_path),
        )
        for error in validator.iter_errors(document)
    ]
    return sorted(issues)
