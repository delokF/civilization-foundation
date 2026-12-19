from pathlib import Path

from civilization_foundation.validator import validate_document

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "schemas" / "v0.1"
CKD_SCHEMA = SCHEMAS / "ckd.schema.json"


def test_all_knowledge_ckd_documents_validate() -> None:
    documents = sorted((ROOT / "knowledge").rglob("*.ckd.json"))

    assert documents, "At least one CKD knowledge resource should exist."

    invalid = {
        str(path.relative_to(ROOT)): validate_document(path, CKD_SCHEMA, SCHEMAS)
        for path in documents
    }
    invalid = {path: issues for path, issues in invalid.items() if issues}

    assert not invalid, invalid
