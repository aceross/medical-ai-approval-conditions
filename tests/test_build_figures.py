"""Tests for vector SVG figure generation from reproduced metrics."""

import json
import tempfile
import unittest
from pathlib import Path

from scripts.build_figures import main as build_figures_main
from scripts.compute_metrics import compute_all

ROOT = Path(__file__).resolve().parents[1]


class BuildFiguresTests(unittest.TestCase):
    def test_generates_accessible_svgs_with_expected_totals(self) -> None:
        results = compute_all(ROOT / "data/derived")
        data = results["figure_data"]

        self.assertEqual(data["funnel"]["class_iii_certificates"], 13497)
        self.assertEqual(data["funnel"]["cohort_total"], 35)
        self.assertEqual(data["funnel"]["cmde_reviews"], 31)
        self.assertEqual(sum(r["clinical_scope"] for r in data["annual_cat21_series"]), 191)
        self.assertEqual(len(data["cohort_31_matrix"]), 31)
        self.assertEqual(data["totals"]["conditions"], 146)
        self.assertEqual(data["totals"]["substantive_comparisons"], 134)
        self.assertEqual(data["totals"]["partial_p1"], 9)
        self.assertEqual(data["totals"]["partial_p2"], 36)

        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp)
            data_path = out_dir / "figure-data.json"
            data_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

            rc = build_figures_main(["--data", str(data_path), "--out-dir", str(out_dir), "--no-png"])
            self.assertEqual(rc, 0)
            fig1 = (out_dir / "fig1-role-substantiation.svg").read_text(encoding="utf-8")
            fig_s1 = (out_dir / "fig-s1-cohort-micro-macro-matrix.svg").read_text(encoding="utf-8")

            self.assertIn("Palatino", fig1)
            self.assertIn("Palatino", fig_s1)
            self.assertNotIn("Helvetica Neue", fig1)
            self.assertNotIn("Helvetica Neue", fig_s1)
            self.assertIn("#332288", fig1)
            self.assertIn("#88CCEE", fig1)
            self.assertIn("#882255", fig_s1)
            self.assertIn("71.4% (30)", fig1)
            self.assertIn("7.1% (3)", fig1)
            self.assertIn("27.7% (18)", fig1)
            self.assertIn("19.6% (18)", fig1)
            self.assertIn("35.8% (48)", fig1)
            self.assertIn("p1Hatch", fig1)
            self.assertIn("p2Hatch", fig1)
            self.assertIn("diffStipple", fig1)
            self.assertIn("unassessedHatch", fig1)
            self.assertIn("DEEPVESSEL FFR", fig_s1)
            self.assertIn("146 clauses", fig_s1)
            self.assertIn("48/134", fig_s1)


if __name__ == "__main__":
    unittest.main()
