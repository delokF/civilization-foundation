"""Cross-resource validation for a local Civilization Knowledge collection."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from civilization_foundation.validator import (
    DocumentReadError,
    ValidationSetupError,
    validate_document,
)


@dataclass(frozen=True, order=True)
class CollectionIssue:
    """A structural or cross-reference problem in a knowledge collection."""

    code: str
    path: str
    message: str

    def __str__(self) -> str:
        return f"{self.path}: [{self.code}] {self.message}"


def _read_record(path: Path) -> dict[str, Any]:
    try:
        with path.open("r", encoding="utf-8") as stream:
            value = json.load(stream)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise DocumentReadError(f"Cannot read JSON document '{path}': {exc}") from exc
    if not isinstance(value, dict):
        raise DocumentReadError(f"JSON document '{path}' must contain an object at its root.")
    return value


def _find_cycles(graph: dict[str, list[str]]) -> list[list[str]]:
    """Return directed cycles using depth-first traversal."""
    visiting: list[str] = []
    visiting_set: set[str] = set()
    visited: set[str] = set()
    cycles: list[list[str]] = []

    def visit(node: str) -> None:
        if node in visited:
            return
        if node in visiting_set:
            start = visiting.index(node)
            cycle = visiting[start:] + [node]
            if cycle not in cycles:
                cycles.append(cycle)
            return

        visiting.append(node)
        visiting_set.add(node)
        for neighbor in graph.get(node, []):
            if neighbor in graph:
                visit(neighbor)
        visiting.pop()
        visiting_set.remove(node)
        visited.add(node)

    for node in graph:
        visit(node)
    return cycles


def validate_collection(
    root: str | Path,
    schemas_dir: str | Path,
) -> list[CollectionIssue]:
    """Validate CKD documents and cross-references in a knowledge directory.

    Expected optional subdirectories are categories/, sources/, and
    learning-paths/. CKD documents are discovered recursively.
    """
    collection_root = Path(root)
    schema_root = Path(schemas_dir)
    if not collection_root.is_dir():
        raise ValidationSetupError(f"Knowledge directory does not exist: {collection_root}")

    # Load schemas once up front so a broken schema set fails as setup, not as
    # dozens of repeated document errors.
    from civilization_foundation.validator import load_schema_registry

    schemas, _ = load_schema_registry(schema_root)
    required_schemas = {
        "ckd.schema.json",
        "category.schema.json",
        "source.schema.json",
        "learning-path.schema.json",
    }
    missing_schemas = sorted(required_schemas - set(schemas))
    if missing_schemas:
        raise ValidationSetupError(
            "Schema directory is missing required schemas: " + ", ".join(missing_schemas)
        )

    issues: list[CollectionIssue] = []
    resources: dict[str, tuple[Path, dict[str, Any]]] = {}
    categories: dict[str, tuple[Path, dict[str, Any]]] = {}
    sources: dict[str, tuple[Path, dict[str, Any]]] = {}
    learning_paths: dict[str, tuple[Path, dict[str, Any]]] = {}

    def collect(
        paths: list[Path],
        schema_name: str,
        target: dict[str, tuple[Path, dict[str, Any]]],
        kind: str,
    ) -> None:
        for path in paths:
            try:
                document = _read_record(path)
                validation = validate_document(path, schema_root / schema_name, schema_root)
            except (DocumentReadError, ValidationSetupError) as exc:
                issues.append(CollectionIssue("read_or_schema_error", str(path), str(exc)))
                continue

            if validation:
                for problem in validation:
                    issues.append(CollectionIssue("schema_invalid", str(path), str(problem)))
                continue

            record = document.get("metadata", document) if kind == "resource" else document
            identifier = record.get("id")
            if not isinstance(identifier, str) or not identifier:
                # The schema should already catch this; retain a defensive check.
                issues.append(CollectionIssue("missing_id", str(path), f"{kind} has no ID"))
                continue
            if identifier in target:
                previous_path = target[identifier][0]
                issues.append(
                    CollectionIssue(
                        "duplicate_id",
                        str(path),
                        f"{kind} ID '{identifier}' is already used by {previous_path}",
                    )
                )
                continue
            target[identifier] = (path, record)

    collect(
        sorted(collection_root.rglob("*.ckd.json")),
        "ckd.schema.json",
        resources,
        "resource",
    )
    collect(
        sorted((collection_root / "categories").rglob("*.json"))
        if (collection_root / "categories").is_dir() else [],
        "category.schema.json",
        categories,
        "category",
    )
    collect(
        sorted((collection_root / "sources").rglob("*.json"))
        if (collection_root / "sources").is_dir() else [],
        "source.schema.json",
        sources,
        "source",
    )
    collect(
        sorted((collection_root / "learning-paths").rglob("*.json"))
        if (collection_root / "learning-paths").is_dir() else [],
        "learning-path.schema.json",
        learning_paths,
        "learning path",
    )

    resource_ids = set(resources)
    category_ids = set(categories)
    source_ids = set(sources)

    for resource_id, (path, resource) in resources.items():
        for category_id in resource.get("category_ids", []):
            if category_id not in category_ids:
                issues.append(
                    CollectionIssue("missing_category", str(path), f"Unknown category ID '{category_id}'")
                )
        for source_id in resource.get("source_ids", []):
            if source_id not in source_ids:
                issues.append(
                    CollectionIssue("missing_source", str(path), f"Unknown source ID '{source_id}'")
                )
        for related_id in resource.get("related_resource_ids", []):
            if related_id not in resource_ids:
                issues.append(
                    CollectionIssue(
                        "missing_related_resource",
                        str(path),
                        f"Unknown related resource ID '{related_id}'",
                    )
                )

    category_graph: dict[str, list[str]] = {}
    for category_id, (path, category) in categories.items():
        parents = category.get("parent_ids", [])
        category_graph[category_id] = parents
        for parent_id in parents:
            if parent_id not in category_ids:
                issues.append(
                    CollectionIssue("missing_parent_category", str(path), f"Unknown parent category ID '{parent_id}'")
                )
        replacement = category.get("replaced_by")
        if replacement is not None and replacement not in category_ids:
            issues.append(
                CollectionIssue(
                    "missing_replacement_category",
                    str(path),
                    f"Unknown replacement category ID '{replacement}'",
                )
            )

    for cycle in _find_cycles(category_graph):
        path = categories[cycle[0]][0]
        issues.append(
            CollectionIssue("category_cycle", str(path), "Category parent cycle: " + " -> ".join(cycle))
        )

    for path_id, (path, learning_path) in learning_paths.items():
        steps = learning_path.get("steps", [])
        step_ids: set[str] = set()
        step_graph: dict[str, list[str]] = {}
        for step in steps:
            step_id = step["id"]
            if step_id in step_ids:
                issues.append(
                    CollectionIssue("duplicate_step_id", str(path), f"Duplicate step ID '{step_id}'")
                )
                continue
            step_ids.add(step_id)
            step_graph[step_id] = step.get("prerequisite_step_ids", [])

            resource_id = step["resource_id"]
            if resource_id not in resource_ids:
                issues.append(
                    CollectionIssue(
                        "missing_learning_resource",
                        str(path),
                        f"Step '{step_id}' references unknown resource ID '{resource_id}'",
                    )
                )
            for assessment_id in step.get("assessment_resource_ids", []):
                if assessment_id not in resource_ids:
                    issues.append(
                        CollectionIssue(
                            "missing_learning_resource",
                            str(path),
                            f"Step '{step_id}' references unknown assessment resource ID '{assessment_id}'",
                        )
                    )

        for step in steps:
            for prerequisite_id in step.get("prerequisite_step_ids", []):
                if prerequisite_id not in step_ids:
                    issues.append(
                        CollectionIssue(
                            "missing_prerequisite_step",
                            str(path),
                            f"Step '{step['id']}' references unknown prerequisite step '{prerequisite_id}'",
                        )
                    )

        for cycle in _find_cycles(step_graph):
            issues.append(
                CollectionIssue(
                    "learning_path_cycle",
                    str(path),
                    f"Learning path '{path_id}' contains a prerequisite cycle: " + " -> ".join(cycle),
                )
            )

    return sorted(issues)
