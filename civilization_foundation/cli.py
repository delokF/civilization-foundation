"""Command-line interface for Civilization Foundation."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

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
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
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
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
