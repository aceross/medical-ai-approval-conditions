"""Unit tests for derived-dataset schema, enum, and referential-integrity validation."""

import csv
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.validate_dataset import validate_dataset

ROOT = Path(__file__).resolve().parents[1]
DERIVED = ROOT / "data/derived"


def _copy_required(dst: Path) -> None:
    for name in (
        "cohort-35-cases.csv",
        "cohort-35-conditions.csv",
        "cohort-35-evidence.csv",
        "cohort-35-documents.csv",
        "proposition-agreement-crosswalk.csv",
    ):
        shutil.copy2(DERIVED / name, dst / name)


def _mutate_csv(path: Path, fn) -> None:
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = list(reader.fieldnames or [])
        rows = list(reader)
    fn(rows)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


class ValidateDatasetTests(unittest.TestCase):
    def test_published_dataset_passes_all_checks(self) -> None:
        self.assertEqual(validate_dataset(DERIVED), [])

    def test_rejects_invalid_enum_and_orphan_condition(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp)
            _copy_required(dst)
            _mutate_csv(dst / "cohort-35-conditions.csv", lambda rows: rows[0].update({"role": "invalid_role"}))
            _mutate_csv(dst / "cohort-35-evidence.csv", lambda rows: rows[0].update({"reader_condition_id": "X99-C99"}))
            errors = validate_dataset(dst)
            self.assertTrue(any("invalid role" in e for e in errors), errors)
            self.assertTrue(any("orphan reader_condition_id" in e for e in errors), errors)

    def test_rejects_not_applicable_evidence_kind_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp)
            _copy_required(dst)
            _mutate_csv(
                dst / "cohort-35-evidence.csv",
                lambda rows: rows[0].update({"correspondence": "not_applicable", "evidence_kind": "standalone_algorithm_clinical_study"}),
            )
            errors = validate_dataset(dst)
            self.assertTrue(any("not_applicable must have evidence_kind='none'" in e for e in errors), errors)

    def test_rejects_unknown_document_id(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp)
            _copy_required(dst)
            _mutate_csv(dst / "cohort-35-conditions.csv", lambda rows: rows[0].update({"document_id": "DOC999"}))
            errors = validate_dataset(dst)
            self.assertTrue(any("unknown document_id" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
