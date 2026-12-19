"""Command-line interface for Civilization Foundation."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from civilization_foundation.catalog import CatalogError, ResourceCatalog
from civilization_foundation.integrity import IntegrityError, create_manifest, verify_manifest
from civilization_foundation.collection import validate_collection
from civilization_foundation.validator import (
    DocumentReadError,
    ValidationSetupError,
    validate_document,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="civilization",
        description="Validate and inspect portable Civilization Foundation resources.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate = subparsers.add_parser("validate", help="validate a JSON document against a schema")
    validate.add_argument("--document", required=True, type=Path)
    validate.add_argument("--schema", required=True, type=Path)
    validate.add_argument(
        "--schemas-dir",
        type=Path,
        default=Path("schemas/v0.1"),
        help="directory containing the complete local schema set",
    )

    collection = subparsers.add_parser(
        "validate-collection",
        help="validate all knowledge resources and their cross-references",
    )
    collection.add_argument("--root", type=Path, default=Path("knowledge"))
    collection.add_argument(
        "--schemas-dir",
        type=Path,
        default=Path("schemas/v0.1"),
    )
    integrity = subparsers.add_parser("integrity", help="create and verify whole-collection SHA-256 manifests")
    integrity_commands = integrity.add_subparsers(dest="integrity_command", required=True)

    integrity_create = integrity_commands.add_parser("create", help="create an integrity manifest")
    integrity_create.add_argument("--root", type=Path, default=Path("knowledge"))
    integrity_create.add_argument("--output", type=Path, required=True)

    integrity_verify = integrity_commands.add_parser("verify", help="verify a collection against an integrity manifest")
    integrity_verify.add_argument("--manifest", type=Path, required=True)
    integrity_verify.add_argument("--root", type=Path, default=Path("knowledge"))

    catalog = subparsers.add_parser("catalog", help="manage the local SQLite resource catalog")
    catalog_commands = catalog.add_subparsers(dest="catalog_command", required=True)

    scan = catalog_commands.add_parser("scan", help="validate and rebuild the catalog from CKD files")
    scan.add_argument("--root", type=Path, default=Path("knowledge"))
    scan.add_argument("--database", type=Path, default=Path(".civilization/catalog.sqlite3"))
    scan.add_argument("--schemas-dir", type=Path, default=Path("schemas/v0.1"))

    listing = catalog_commands.add_parser("list", help="list indexed resources")
    listing.add_argument("--database", type=Path, default=Path(".civilization/catalog.sqlite3"))
    listing.add_argument("--limit", type=int, default=100)

    search = catalog_commands.add_parser("search", help="search indexed resource metadata")
    search.add_argument("query")
    search.add_argument("--database", type=Path, default=Path(".civilization/catalog.sqlite3"))
    search.add_argument("--limit", type=int, default=100)

    show = catalog_commands.add_parser("show", help="show indexed resource metadata")
    show.add_argument("resource_id")
    show.add_argument("--database", type=Path, default=Path(".civilization/catalog.sqlite3"))

    export = catalog_commands.add_parser("export", help="export a portable resource inventory manifest")
    export.add_argument("--root", type=Path, default=Path("knowledge"))
    export.add_argument("--output", type=Path, required=True)
    export.add_argument("--database", type=Path, default=Path(".civilization/catalog.sqlite3"))

    restore = catalog_commands.add_parser("restore", help="verify a manifest and rebuild the local catalog")
    restore.add_argument("--manifest", type=Path, required=True)
    restore.add_argument("--root", type=Path, default=Path("knowledge"))
    restore.add_argument("--schemas-dir", type=Path, default=Path("schemas/v0.1"))
    restore.add_argument("--database", type=Path, default=Path(".civilization/catalog.sqlite3"))

    verify = catalog_commands.add_parser("verify", help="verify a CKD inventory manifest without changing the catalog")
    verify.add_argument("--manifest", type=Path, required=True)
    verify.add_argument("--root", type=Path, default=Path("knowledge"))

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == "integrity":
        try:
            if args.integrity_command == "create":
                count = create_manifest(args.root, args.output)
                print(f"CREATED: integrity manifest for {count} file(s) at {args.output}")
                return 0
            if args.integrity_command == "verify":
                count = verify_manifest(args.manifest, args.root)
                print(f"VERIFIED: {count} collection file(s) against {args.manifest}")
                return 0
        except IntegrityError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2

    if args.command == "validate":
        try:
            issues = validate_document(args.document, args.schema, args.schemas_dir)
        except (DocumentReadError, ValidationSetupError) as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2

        if issues:
            print(f"INVALID: {args.document} ({len(issues)} issue(s))")
            for issue in issues:
                print(f"- {issue}")
            return 1

        print(f"VALID: {args.document}")
        return 0

    if args.command == "catalog":
        catalog = ResourceCatalog(getattr(args, "database", Path(".civilization/catalog.sqlite3")))
        try:
            if args.catalog_command == "scan":
                count = catalog.scan(args.root, args.schemas_dir)
                print(f"INDEXED: {count} resource(s) from {args.root}")
                print(f"CATALOG: {args.database}")
                return 0
            if args.catalog_command == "list":
                records = catalog.list_resources(args.limit)
                if not records:
                    print("No resources indexed.")
                    return 0
                for record in records:
                    print(
                        f"{record.resource_id}\t{record.title}\t"
                        f"{record.resource_type}\t{record.language}\t"
                        f"{record.review_status}\t{record.relative_path}"
                    )
                return 0
            if args.catalog_command == "search":
                records = catalog.search_resources(args.query, args.limit)
                if not records:
                    print("No matching resources.")
                    return 0
                for record in records:
                    print(
                        f"{record.resource_id}\t{record.title}\t"
                        f"{record.resource_type}\t{record.language}\t"
                        f"{record.relative_path}"
                    )
                return 0
            if args.catalog_command == "show":
                record = catalog.get_resource(args.resource_id)
                if record is None:
                    print(f"NOT FOUND: {args.resource_id}", file=sys.stderr)
                    return 1
                print(json.dumps(record, ensure_ascii=False, indent=2))
                return 0
            if args.catalog_command == "export":
                count = catalog.export_manifest(args.root, args.output)
                print(f"EXPORTED: {count} resource(s) to {args.output}")
                return 0
            if args.catalog_command == "restore":
                count = catalog.restore_manifest(args.manifest, args.root, args.schemas_dir)
                print(f"RESTORED: {count} resource(s) into {args.database}")
                return 0
            if args.catalog_command == "verify":
                count = catalog.verify_manifest(args.manifest, args.root)
                print(f"VERIFIED: {count} resource(s) against {args.manifest}")
                return 0
        except CatalogError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2

    if args.command == "validate-collection":
        try:
            issues = validate_collection(args.root, args.schemas_dir)
        except (DocumentReadError, ValidationSetupError) as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2

        if issues:
            print(f"INVALID: {args.root} ({len(issues)} issue(s))")
            for issue in issues:
                print(f"- {issue}")
            return 1

        print(f"VALID: {args.root}")
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
