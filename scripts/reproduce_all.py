#!/usr/bin/env python3
"""One-command reproduction pipeline for all empirical tables, metrics, and figures.

Usage:
    python3 scripts/reproduce_all.py
    python3 scripts/reproduce_all.py --data-dir data/derived --out-dir outputs --no-png
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.build_figures import render_figures
from scripts.compute_metrics import ROLES, compute_all, pct
from scripts.validate_dataset import validate_dataset


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def assert_invariants(results: dict[str, Any]) -> None:
    frame = results["frame_and_screening"]
    cmde = results["cmde_primary"]
    rel = results["reliability"]
    g = cmde["groups"]

    # Regulatory frame & screening invariants
    assert frame["monthly_rosters_count"] == 72
    assert frame["annual_report_total"] == 15275
    assert frame["monthly_notice_total"] == 15279
    assert frame["extracted_row_total"] == 15280
    assert frame["unique_initial_class_iii_total"] == 13497
    assert frame["raw_audit_summary"]["class_iii_certificates"] == 13497
    assert frame["category_21_total"] == 210
    assert frame["category_21_excluded"] == 20
    assert frame["category_21_clinical_scope"] == 190
    assert frame["category_21_corroborated"] == 34
    assert frame["category_21_unincluded"] == 156
    assert frame["zhang_yan_crosswalk"]["total_rows"] == 154
    assert frame["zhang_yan_crosswalk"]["in_cohort_35"] == 29

    # Primary CMDE counts
    assert cmde["cmde_reviews_n"] == 31
    assert cmde["registrants_n"] == 21
    assert cmde["clauses_total"] == 142
    assert cmde["clauses_assessable"] == 115
    assert cmde["clauses_excluded_na"] == 27
    assert cmde["comparisons_total"] == 157
    assert cmde["comparisons_substantive"] == 130
    assert g["total"]["direct"] == 3
    assert g["total"]["partial"] == 38
    assert g["total"]["partial_p1"] == 8
    assert g["total"]["partial_p2"] == 30
    assert g["total"]["aligned"] == 41
    assert g["total"]["different_proposition"] == 9
    assert g["total"]["insufficient_information"] == 52
    assert g["total"]["not_assessed"] == 28
    assert g["total"]["clause_aligned"] == 39

    # Role splits
    assert g["core_assistance"]["comparisons_substantive"] == 42
    assert g["core_assistance"]["aligned"] == 28
    assert g["core_assistance"]["direct"] == 3
    assert g["all_non_core"]["comparisons_substantive"] == 88
    assert g["all_non_core"]["aligned"] == 13
    assert g["all_non_core"]["direct"] == 0
    assert g["operational_safeguards"]["comparisons_substantive"] == 61
    assert g["operational_safeguards"]["aligned"] == 13
    assert cmde["by_role"]["user_competence"]["comparisons_substantive"] == 27
    assert cmde["by_role"]["user_competence"]["clause_aligned"] == 0

    # Exploratory 3-criterion risk-control reliance
    er = cmde["exploratory_explicit_risk_reliance"]
    assert er["reviews_n"] == 14
    assert er["clauses_total"] == 38
    assert er["clauses_assessable"] == 31
    assert er["clause_aligned"] == 3
    assert er["operational_assessable"] == 22
    assert er["operational_aligned"] == 3
    assert er["comparisons_substantive"] == 34
    assert er["comparisons"]["aligned"] == 3

    # Paired within-review and 21-registrant LOO
    assert cmde["paired_within_review"]["non_core_all"]["core_any_aligned"] == 26
    assert cmde["paired_within_review"]["non_core_all"]["target_any_aligned"] == 11
    assert cmde["paired_within_review"]["non_core_all"]["target_all_aligned"] == 0
    assert cmde["paired_within_review"]["operational_safeguards"]["paired_reviews_n"] == 21
    assert cmde["paired_within_review"]["operational_safeguards"]["core_any_aligned"] == 16
    assert cmde["paired_within_review"]["operational_safeguards"]["target_any_aligned"] == 11
    assert cmde["paired_within_review"]["operational_safeguards"]["target_all_aligned"] == 3
    loo = cmde["registrant_loo"]
    assert (loo["overall_min_pct"], loo["overall_max_pct"]) == (29.3, 35.3)
    assert (loo["noncore_min_pct"], loo["noncore_max_pct"]) == (13.1, 17.1)
    assert loo["omit_united_imaging"]["overall_aligned_pct"] == 29.3
    assert loo["omit_united_imaging"]["noncore_aligned_pct"] == 14.8

    # Era shift
    e1, e2, e1_nr, _ = cmde["era_sensitivity"]
    assert (e1["reviews_n"], e1["clauses_c"], e1["manual_only_n"], e1["post_market_stated_n"], e1["aligned"], e1["substantive_comparisons_e"]) == (6, 40, 0, 5, 1, 43)
    assert (e2["reviews_n"], e2["clauses_c"], e2["manual_only_n"], e2["post_market_stated_n"], e2["aligned"], e2["substantive_comparisons_e"]) == (25, 102, 18, 0, 40, 87)
    assert (e1_nr["reviews_n"], e1_nr["clauses_c"], e1_nr["manual_only_n"], e1_nr["post_market_stated_n"]) == (4, 18, 0, 4)

    # Reliability (Panel 5B Stage 3 substantiation across all aggregations)
    s3_fields = rel["panel_5b_proposition_agreement"]["stage3"]["fields"]
    s3_3way = s3_fields["correspondence_3way"]
    assert s3_3way["agree"] == 20 and s3_3way["n"] == 23
    assert s3_3way["kappa"] == 0.803 and s3_3way["ac1"] == 0.806
    s3_bin = s3_fields["correspondence_assessable_binary"]
    assert s3_bin["agree"] == 14 and s3_bin["n"] == 17
    assert s3_bin["kappa"] == 0.653 and s3_bin["ac1"] == 0.652
    s3_3lvl = s3_fields["correspondence_assessable_3level"]
    assert s3_3lvl["agree"] == 10 and s3_3lvl["n"] == 17
    assert s3_3lvl["kappa"] == 0.367 and s3_3lvl["ac1"] == 0.417
    assert rel["panel_5b_proposition_agreement"]["stage1"]["matched"] == 60
    assert rel["panel_5b_proposition_agreement"]["stage2"]["matched"] == 17
    assert rel["panel_5b_proposition_agreement"]["stage3"]["matched"] == 23

    # Sensitivity checks (S71-supplemented, 146-clause split, prespecified 147 / 150 / 60)
    r_s71 = cmde["sensitivity_matrix"][3]
    assert (r_s71["clauses_c"], r_s71["denom_e"], r_s71["aligned"], r_s71["aligned_pct"]) == (142, 130, 43, 33.1)
    r_146 = cmde["sensitivity_matrix"][4]
    assert (r_146["clauses_c"], r_146["denom_e"], r_146["aligned"], r_146["aligned_pct"]) == (146, 134, 48, 35.8)
    r_pre = cmde["sensitivity_matrix"][5]
    assert (r_pre["clauses_c"], r_pre["denom_e"], r_pre["aligned"], r_pre["aligned_pct"]) == (147, 150, 60, 40.0)


def export_tables(results: dict[str, Any], tables_dir: Path) -> list[str]:
    frame = results["frame_and_screening"]
    cmde = results["cmde_primary"]
    rel = results["reliability"]
    written: list[str] = []

    def _save(name: str, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
        p = tables_dir / name
        write_csv(p, fieldnames, rows)
        written.append(str(p))

    # 1. Main Table 4 + Supp Table 4D
    t4_rows = []
    for rk in ROLES:
        r = cmde["by_role"][rk]
        c = r["correspondence"]
        sp = r["specificity"]
        sf = r["statement_force"]
        ac = r["actor_category"]
        rr = r["risk_control_reliance"]
        t4_rows.append({
            "role": rk,
            "label": r["label"],
            "approvals_k_of_31": r["approvals_k_of_31"],
            "clauses_total": r["conditions_total"],
            "clauses_assessable": r["conditions_assessable"],
            "clauses_excluded_na": r["conditions_excluded_na"],
            "clause_aligned": r["clause_aligned"],
            "comparisons_substantive": r["comparisons_substantive"],
            "direct": c["direct"],
            "partial": c["partial"],
            "partial_p1": r["partial_p1"],
            "partial_p2": r["partial_p2"],
            "aligned": c["direct"] + c["partial"],
            "aligned_pct": pct(c["direct"] + c["partial"], r["comparisons_substantive"]),
            "different_proposition": c["different_proposition"],
            "insufficient_information": c["insufficient_information"],
            "not_assessed": c["not_assessed"],
            "not_applicable": r["not_applicable"],
            "spec_product_specific": sp.get("product_specific_task_or_limit", 0),
            "spec_generic": sp.get("generic_qualification_or_positioning", 0),
            "spec_institutional": sp.get("institutional_or_workflow_rule", 0),
            "force_required": sf.get("required", 0),
            "force_descriptive": sf.get("descriptive", 0),
            "force_permitted": sf.get("permitted", 0),
            "actor_clinician": ac.get("operating_clinician", 0),
            "actor_tech_staff": ac.get("upstream_technical_or_lab_staff", 0),
            "actor_senior": ac.get("senior_or_downstream_clinician", 0),
            "actor_institution": ac.get("healthcare_institution", 0),
            "risk_affirmative": rr.get("affirmative", 0),
            "risk_interpretive": rr.get("interpretive", 0),
            "risk_not_stated": rr.get("not_stated", 0),
        })
    _save("table4-role-correspondence.csv", list(t4_rows[0].keys()), t4_rows)

    # 2. Supp Table 1C annual reconciliation
    _save(
        "supp-table1-annual-reconciliation.csv",
        list(frame["annual_reconciliation"][0].keys()),
        frame["annual_reconciliation"],
    )

    # 3. Supp Table 3B Category 21 selection
    cat21_rows = [
        {"dimension": "domain", **r} for r in frame["domain_selection"]
    ] + [
        {"dimension": "origin", "key": r["label"], **r} for r in frame["origin_selection"]
    ]
    _save("supp-table3b-cat21-selection.csv", list(cat21_rows[0].keys()), cat21_rows)

    # 4. Supp Table 3D Zhang & Yan crosswalk summary
    zy_rows = [
        {"crosswalk_category": k, "count": v}
        for k, v in frame["zhang_yan_crosswalk"]["buckets"].items()
    ]
    _save("supp-table3d-zhang-yan-crosswalk.csv", ["crosswalk_category", "count"], zy_rows)

    # 5. Supp Table 5A case-level agreement
    t5a_rows = []
    for st_key, fields in rel["panel_5a_case_agreement"].items():
        for field_key, st in fields.items():
            t5a_rows.append({"stage": st_key, "field": field_key, **st})
    _save("supp-table5a-case-agreement.csv", list(t5a_rows[0].keys()), t5a_rows)

    # 6. Supp Table 5B proposition-level agreement
    t5b_rows = []
    for st_key, payload in rel["panel_5b_proposition_agreement"].items():
        for field_key, st in payload["fields"].items():
            t5b_rows.append({
                "stage": st_key,
                "a_extracted": payload["a_extracted"],
                "b_extracted": payload["b_extracted"],
                "matched": payload["matched"],
                "field": field_key,
                **st,
            })
    _save("supp-table5b-proposition-agreement.csv", list(t5b_rows[0].keys()), t5b_rows)

    # 7. Supp Table 5C sensitivity checks
    _save(
        "supp-table5c-sensitivity-checks.csv",
        list(cmde["sensitivity_matrix"][0].keys()),
        cmde["sensitivity_matrix"],
    )

    # 8. Supp Table 6A 35-approval register
    _save(
        "supp-table6a-cohort35-register.csv",
        list(cmde["register_35"][0].keys()),
        cmde["register_35"],
    )

    # 9. Supp Table 6B era sensitivity
    _save(
        "supp-table6b-era-sensitivity.csv",
        list(cmde["era_sensitivity"][0].keys()),
        cmde["era_sensitivity"],
    )

    # 10. Supp Table 7 evidence-kind matrix
    ek = cmde["evidence_kind_matrix"]
    col_keys = [c["key"] for c in ek["columns"]]
    t7_rows = []
    for row in ek["rows"]:
        entry: dict[str, Any] = {"role": row["key"], "label": row["label"], "total": row["total"]}
        for ck, cnt in zip(col_keys, row["counts"]):
            entry[ck] = cnt
        t7_rows.append(entry)
    _save("supp-table7-evidence-kind-matrix.csv", list(t7_rows[0].keys()), t7_rows)

    return written


def print_summary(results: dict[str, Any], out_dir: Path, figures: list[dict[str, str]]) -> None:
    frame = results["frame_and_screening"]
    cmde = results["cmde_primary"]
    rel = results["reliability"]
    g = cmde["groups"]
    er = cmde["exploratory_explicit_risk_reliance"]
    loo = cmde["registrant_loo"]
    e1, e2, _, _ = cmde["era_sensitivity"]
    s3 = rel["panel_5b_proposition_agreement"]["stage3"]["fields"]["correspondence_3way"]

    print("=== Medical AI Approval Conditions — Reproduction Verification ===")
    print(f"Class III initial certificates : {frame['raw_audit_summary']['class_iii_certificates']:,} (72 monthly rosters; {frame['annual_report_total']:,} annual report total)")
    print(f"Category 21 software census    : {frame['category_21_total']} ({frame['category_21_clinical_scope']} clinical-scope; {frame['category_21_excluded']} excluded)")
    print(f"Corroborated cohort / CMDE PDFs: {len(cmde['register_35'])} approvals / {cmde['cmde_reviews_n']} official CMDE PDFs ({cmde['registrants_n']} registrants)")
    print(f"Pure-CMDE clauses (assessable) : {cmde['clauses_total']} ({cmde['clauses_assessable']} assessable; {cmde['clauses_excluded_na']} non-empirical exclusions)")
    print(f"Comparisons (substantive/total): {cmde['comparisons_substantive']} / {cmde['comparisons_total']}")
    print(f"Overall aligned (direct+part.) : {g['total']['aligned']}/{cmde['comparisons_substantive']} ({pct(g['total']['aligned'], cmde['comparisons_substantive'])}%) "
          f"[direct={g['total']['direct']} ({pct(g['total']['direct'], cmde['comparisons_substantive'])}%), "
          f"partial={g['total']['partial']} ({pct(g['total']['partial'], cmde['comparisons_substantive'])}%): "
          f"{g['total']['partial_p1']} P1 + {g['total']['partial_p2']} P2]")
    print(f"Core clinical assistance       : {g['core_assistance']['aligned']}/{g['core_assistance']['comparisons_substantive']} "
          f"({pct(g['core_assistance']['aligned'], g['core_assistance']['comparisons_substantive'])}%), direct={g['core_assistance']['direct']} "
          f"({pct(g['core_assistance']['direct'], g['core_assistance']['comparisons_substantive'])}%)")
    print(f"Operational safeguards (1,3,4) : {g['operational_safeguards']['aligned']}/{g['operational_safeguards']['comparisons_substantive']} "
          f"({pct(g['operational_safeguards']['aligned'], g['operational_safeguards']['comparisons_substantive'])}%), direct=0")
    print(f"All non-core roles (1,3-5)     : {g['all_non_core']['aligned']}/{g['all_non_core']['comparisons_substantive']} "
          f"({pct(g['all_non_core']['aligned'], g['all_non_core']['comparisons_substantive'])}%), direct=0")
    print(f"Exploratory 3-criterion risk   : {er['clause_aligned']}/{er['clauses_assessable']} clauses ({er['clause_aligned_pct']}%) "
          f"| {er['comparisons']['aligned']}/{er['comparisons_substantive']} comps ({er['comparisons_aligned_pct']}%)")
    print(f"21-registrant LOO range        : {loo['overall_min_pct']}%-{loo['overall_max_pct']}% overall | {loo['noncore_min_pct']}%-{loo['noncore_max_pct']}% non-core")
    print(f"Era shift (manual-only / PM)   : 2020-21 {e1['manual_only_n']}/{e1['reviews_n']} manual, {e1['post_market_stated_n']}/{e1['reviews_n']} PM | "
          f"2022-25 {e2['manual_only_n']}/{e2['reviews_n']} ({e2['manual_only_pct']}%) manual, {e2['post_market_stated_n']}/{e2['reviews_n']} PM")
    print(f"Stage 3 3-way substantiation   : {s3['agree']}/{s3['n']} ({s3['pct']}%), kappa={s3['kappa']}, AC1={s3['ac1']}")
    print(f"Zhang & Yan (2026) crosswalk   : {frame['zhang_yan_crosswalk']['total_rows']}/154 reconciled")
    print(f"Outputs written to             : {out_dir}")
    print(f"Figures generated              : {len(figures)} ({', '.join(Path(f['svg']).name for f in figures)})")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data/derived")
    parser.add_argument("--out-dir", type=Path, default=ROOT / "outputs")
    parser.add_argument("--no-png", action="store_true", help="Skip PNG rasterization of generated SVG figures")
    args = parser.parse_args(argv)

    validation_errors = validate_dataset(args.data_dir)
    if validation_errors:
        print(json.dumps({"valid": False, "errors": validation_errors}, indent=2), file=sys.stderr)
        return 1

    results = compute_all(args.data_dir)
    assert_invariants(results)

    args.out_dir.mkdir(parents=True, exist_ok=True)
    report_path = args.out_dir / "reproduction-report.json"
    fig_data_path = args.out_dir / "figure-data.json"
    report_path.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    fig_data_path.write_text(json.dumps(results["figure_data"], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    export_tables(results, args.out_dir / "tables")
    figures = render_figures(results["figure_data"], args.out_dir / "figures", no_png=args.no_png)
    print_summary(results, args.out_dir, figures)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
