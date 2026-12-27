"""End-to-end reproduction checks and repository hygiene audit."""

import csv
import json
import re
import tempfile
import unittest
from pathlib import Path

from scripts.reproduce_all import main as reproduce_main

ROOT = Path(__file__).resolve().parents[1]

EXPECTED_TABLES = (
    "table4-role-correspondence.csv",
    "supp-table1-annual-reconciliation.csv",
    "supp-table3b-cat21-selection.csv",
    "supp-table3d-zhang-yan-crosswalk.csv",
    "supp-table5a-case-agreement.csv",
    "supp-table5b-proposition-agreement.csv",
    "supp-table5c-sensitivity-checks.csv",
    "supp-table6a-cohort35-register.csv",
    "supp-table6b-era-sensitivity.csv",
    "supp-table7-evidence-kind-matrix.csv",
)

FORBIDDEN_EXTS = {".pdf", ".docx", ".xlsx", ".zip"}
LOCAL_PATH_PATTERN = re.compile(
    r"(?:^|[\s\"'=])(?:/Users/|/home/|/private/|/var/folders/|C:\\\\|file://)",
    re.MULTILINE,
)
SOURCE_ID_PATTERN = re.compile(r"^S\d{2,3}$")


class ReproduceAllTests(unittest.TestCase):
    def test_end_to_end_reproduction_outputs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp)
            rc = reproduce_main(["--data-dir", str(ROOT / "data/derived"), "--out-dir", str(out_dir), "--no-png"])
            self.assertEqual(rc, 0)

            self.assertTrue((out_dir / "reproduction-report.json").is_file())
            self.assertTrue((out_dir / "figure-data.json").is_file())
            self.assertTrue((out_dir / "figures/fig1-role-substantiation.svg").is_file())
            self.assertTrue((out_dir / "figures/fig-s1-cohort-micro-macro-matrix.svg").is_file())

            for name in EXPECTED_TABLES:
                self.assertTrue((out_dir / "tables" / name).is_file(), f"Missing {name}")

            report = json.loads((out_dir / "reproduction-report.json").read_text(encoding="utf-8"))
            cmde = report["cmde_primary"]
            self.assertEqual(cmde["cmde_reviews_n"], 31)
            self.assertEqual(cmde["clauses_total"], 142)
            self.assertEqual(cmde["clauses_assessable"], 115)
            self.assertEqual(cmde["comparisons_substantive"], 130)
            self.assertEqual(cmde["groups"]["total"]["aligned"], 41)
            self.assertEqual(cmde["groups"]["core_assistance"]["aligned"], 28)
            self.assertEqual(cmde["groups"]["all_non_core"]["aligned"], 13)
            self.assertEqual(cmde["exploratory_explicit_risk_reliance"]["clause_aligned"], 3)
            self.assertEqual(cmde["evidence_kind_matrix"]["grand_total"], 157)

            # Verify every table parses cleanly with DictReader
            for name in EXPECTED_TABLES:
                with (out_dir / "tables" / name).open(encoding="utf-8", newline="") as handle:
                    rows = list(csv.DictReader(handle))
                self.assertGreater(len(rows), 0, name)
                for row in rows:
                    self.assertNotIn(None, row, f"Extra columns in {name}")

            # Verify Panel 6A pure-CMDE clause totals match the 142-clause primary dataset
            with (out_dir / "tables/supp-table6a-cohort35-register.csv").open(encoding="utf-8", newline="") as handle:
                reg_rows = list(csv.DictReader(handle))
            cmde_clause_sum = sum(
                int(r["regulatory_conditions"]) for r in reg_rows if r["cmde_review_published"] == "True"
            )
            self.assertEqual(cmde_clause_sum, 142)
            r14 = next(r for r in reg_rows if r["case_id"] == "R14")
            self.assertEqual(r14["regulatory_conditions"], "3")

    def test_source_manifest_is_well_formed(self) -> None:
        manifest = ROOT / "data/source-manifest.csv"
        with manifest.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            self.assertEqual(len(reader.fieldnames or []), 8)
            rows = list(reader)
        self.assertEqual(len(rows), 241)
        seen_ids: set[str] = set()
        for row in rows:
            self.assertNotIn(None, row)
            sid = row["source_id"]
            self.assertRegex(sid, SOURCE_ID_PATTERN)
            self.assertNotIn(sid, seen_ids, f"Duplicate source_id: {sid}")
            seen_ids.add(sid)
            self.assertTrue(row["title"].strip(), f"Empty title for {sid}")
            self.assertTrue(row["source_type"].strip(), f"Empty source_type for {sid}")
            self.assertTrue(row["url"].startswith(("http://", "https://")), f"Invalid url for {sid}: {row['url']!r}")
            sec = row["secondary_url"].strip()
            if sec:
                for part in sec.split("|"):
                    self.assertTrue(
                        part.strip().startswith(("http://", "https://")),
                        f"Invalid secondary_url for {sid}: {part.strip()!r}",
                    )

    def test_repository_hygiene(self) -> None:
        for path in sorted(ROOT.rglob("*")):
            if not path.is_file():
                continue
            rel = path.relative_to(ROOT)
            if rel.parts[0] in {".git", "outputs", "__pycache__"} or "__pycache__" in rel.parts:
                continue
            if path.name == ".DS_Store":
                continue
            self.assertNotIn(path.suffix.lower(), FORBIDDEN_EXTS, f"Raw binary bundled: {rel}")
            raw = path.read_bytes()
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError as exc:
                self.fail(f"Non-UTF-8 file {rel}: {exc}")
            self.assertIsNone(LOCAL_PATH_PATTERN.search(text), f"Local path detected in {rel}")


if __name__ == "__main__":
    unittest.main()
