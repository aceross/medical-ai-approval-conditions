#!/usr/bin/env python3
"""Compute all empirical metrics, reliability statistics, and figure data from derived CSVs.

Pure Python 3 standard library. Reads only sanitized derived files in data/derived/.
"""

from __future__ import annotations

import collections
import csv
import json
from pathlib import Path
from typing import Any

ROLES = (
    "input_preparation",
    "clinical_assistance",
    "output_verification",
    "final_decision",
    "user_competence",
)

ROLE_LABELS = {
    "input_preparation": "Input preparation",
    "clinical_assistance": "Clinical assistance",
    "output_verification": "Output verification",
    "final_decision": "Final decision",
    "user_competence": "User competence",
}

CORR_LEVELS = (
    "direct",
    "partial",
    "different_proposition",
    "insufficient_information",
    "not_assessed",
    "not_applicable",
)

EVIDENCE_KIND_COLUMNS = (
    ("assisted_vs_unassisted_reader_trial", "Assisted vs unassisted reader"),
    ("prospective_clinical_workflow_trial", "Prospective workflow trial"),
    ("standalone_algorithm_clinical_study", "Standalone clinical study"),
    ("subgroup_or_grey_zone_analysis", "Subgroup / gray-zone"),
    ("preclinical_algorithm_or_perturbation", "Preclinical / perturbation"),
    ("usability_or_training_study", "Usability / training"),
    ("clinical_equivalence_or_literature", "Equivalence / literature"),
    ("risk_or_postmarket_reasoning", "Risk / post-market prose"),
    ("none", "None (not applicable)"),
)

EXTERNAL_DOC_IDS = frozenset({"DOC027", "DOC030", "DOC031", "DOC032", "DOC033"})

BARE_LICENSURE_CLAUSE_IDS = frozenset({
    "R06-C01", "R07-C03", "R08-C01", "R09-C01", "R11-C01", "P11-C01", "P13-C01",
})

STANDALONE_P1_IDS = frozenset({
    "R05-E02", "P02-E02", "P05-E02",
    "P06-E02", "P07-E02", "P08-E02", "P10-E02", "P12-E02",
})

OUT_OF_SCOPE_STATUS = frozenset({
    "outside_documented_initial_function",
    "non_image_ai_function_described_later",
})

STAGE3_SUBSET_IDS = frozenset({"P01", "P02", "P04", "P05", "P12", "P13"})
PRECAL_CMDE_IDS = frozenset({f"R{i:02d}" for i in range(1, 16)} | {"H06", "H09", "H11", "H12"})
DUAL25_CMDE_IDS = PRECAL_CMDE_IDS | STAGE3_SUBSET_IDS

CORR_RANK = {
    "direct": 5,
    "partial": 4,
    "different_proposition": 3,
    "insufficient_information": 2,
    "not_assessed": 1,
    "not_applicable": 0,
}

ASCII_MODEL_MAP = {
    "MIDS-PNAS（规格：MIDS-PNAS、MIDS-PNAB、MIDS-PNA）": "MIDS-PNAS",
    "IR-CT-AO (A) 、IR-CT-AO (B)": "IR-CT-AO (A/B)",
    "IR-CT-PE(A)、IR-CT-PE(B)": "IR-CT-PE (A/B)",
    "uAl-CTA-HeadNeckVessels": "uAI-CTA-HeadNeck",
    "uAI–CT_CerebralPerfusion": "uAI-CT_CerebralPerf.",
    "Dr.Wise AI Lung Cancer": "Dr.Wise Lung Cancer",
    "AI-Rad Companion Prostate MR": "AI-Rad Companion",
    "EA PC-LGI": "EndoAngel (EA PC-LGI)",
    "HW-ES": "EndoVigilant (HW-ES)",
    "MC-100i、MC-120i": "MC-100i [Cat.22]",
}

CLINICAL_TASK_MAP = {
    "R01": "Coronary CT-FFR",
    "R02": "Diabetic retinopathy",
    "R03": "Diabetic retinopathy",
    "P01": "Coronary CTA stenosis",
    "R04": "Chest CT lung nodule",
    "P02": "X-ray bone age",
    "R05": "Head CT hemorrhage",
    "R06": "Colonoscopy polyp",
    "R07": "Glaucoma fundus",
    "H06": "Cervical cytology",
    "R08": "Lower-GI endoscopy",
    "R09": "Colonoscopy polyp",
    "P04": "Ischemic stroke CT",
    "P05": "Liver MRI lesion",
    "H09": "Intracranial CTA aneurysm",
    "P06": "Aortic dissection CTA",
    "H11": "Intracranial MRA aneurysm",
    "P07": "Pulmonary embolism CTA",
    "H12": "Head-neck CTA aneurysm",
    "R10": "Chest CT lung nodule",
    "P08": "Aortic dissection CTA",
    "R11": "Lower-GI endoscopy",
    "P09": "Dental panoramic caries",
    "P10": "Pulmonary embolism CTA",
    "P11": "Breast ultrasound",
    "R12": "Thyroid ultrasound",
    "P12": "Cerebral CT perfusion",
    "R13": "Prostate MRI contouring",
    "R15": "Blood cell morphology",
    "P13": "Ophthalmic OCT",
    "R14": "Prostate MRI lesion",
}

DOMAIN_SPECS = (
    ("clinical_image_cad_triage_diag", "Diagnostic & triage CAD"),
    ("vascular_ffr_hemodynamics", "Vascular fractional flow (FFR)"),
    ("rt_contouring", "Radiotherapy auto-contouring"),
    ("surgical_planning_nav", "Surgical planning"),
    ("rt_planning_rv_mgmt", "Radiotherapy management"),
    ("general_imaging_postproc", "Image post-processing"),
)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def pct(num: int, den: int) -> float:
    return round(100.0 * num / den, 1) if den else 0.0


def cohens_kappa_strict(pairs: list[tuple[str, str]]) -> float | None:
    """Unweighted nominal Cohen's kappa; returns None when only 1 class is observed."""
    n = len(pairs)
    if n == 0:
        return None
    cats = sorted({a for a, _ in pairs} | {b for _, b in pairs})
    if len(cats) <= 1:
        return None
    po = sum(1 for a, b in pairs if a == b) / n
    ca = collections.Counter(a for a, _ in pairs)
    cb = collections.Counter(b for _, b in pairs)
    pe = sum((ca[c] / n) * (cb[c] / n) for c in cats)
    if abs(1.0 - pe) < 1e-12:
        return None
    return round((po - pe) / (1.0 - pe), 3)


def gwets_ac1(pairs: list[tuple[str, str]], k_nominal: int | None = None) -> float | None:
    """Gwet's AC1 over fixed nominal cardinality k_nominal (or observed count if None)."""
    n = len(pairs)
    if n == 0:
        return None
    cats = sorted({a for a, _ in pairs} | {b for _, b in pairs})
    q = k_nominal if k_nominal is not None else len(cats)
    if q <= 1:
        return 1.0
    po = sum(1 for a, b in pairs if a == b) / n
    ca = collections.Counter(a for a, _ in pairs)
    cb = collections.Counter(b for _, b in pairs)
    pi = {c: (ca[c] + cb[c]) / (2.0 * n) for c in cats}
    pe = sum(pi[c] * (1.0 - pi[c]) for c in cats) / (q - 1)
    if abs(1.0 - pe) < 1e-12:
        return 1.0 if abs(po - 1.0) < 1e-12 else 0.0
    return round((po - pe) / (1.0 - pe), 3)


def classify_partial_tier(ev: dict[str, str], role: str) -> str:
    """Split partial comparisons into P1 (standalone/predicate core accuracy) vs P2."""
    if ev["correspondence"] != "partial":
        return ev["correspondence"]
    if role == "clinical_assistance" and ev["reader_comparison_id"] in STANDALONE_P1_IDS:
        return "partial_p1"
    return "partial_p2"


def compute_frame_and_screening(data_dir: Path) -> dict[str, Any]:
    annual = read_csv(data_dir / "frame-annual-reconciliation.csv")
    monthly = read_csv(data_dir / "frame-monthly-coverage-72.csv")
    cat21 = read_csv(data_dir / "category-21-screening-210.csv")
    cases = read_csv(data_dir / "cohort-35-cases.csv")
    zy = read_csv(data_dir / "zhang-yan-154-crosswalk.csv")
    raw_summary = json.loads((data_dir / "frame-and-udi-summary.json").read_text(encoding="utf-8"))

    ref_to_case = {c["reference"]: c for c in cases}

    annual_rows = []
    for r in annual:
        annual_rows.append({
            "year": r["year"],
            "annual_report_initial": int(r["reported_initial_registrations"]),
            "monthly_notice_total": int(r["monthly_notice_total"]),
            "extracted_rows": int(r["extracted_row_occurrences"]),
            "excluded_class_ii_and_duplicates": int(r["excluded_class_ii_and_duplicates"]),
            "unique_initial_class_iii": int(r["unique_initial_class_iii"]),
            "recovered_months": int(r["recovered_months"]),
            "status": r["status"],
        })

    # Recompute Category 21 census breakdowns
    in_scope_cat21 = [r for r in cat21 if r["final_screening_status"] not in OUT_OF_SCOPE_STATUS]
    out_of_scope_cat21 = [r for r in cat21 if r["final_screening_status"] in OUT_OF_SCOPE_STATUS]

    by_year: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    dom_counts: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    orig_counts: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)

    for r in in_scope_cat21:
        yr = r["roster_months"].split(";")[0].strip()[:4]
        ref = r["reference"]
        dom = r["domain_bucket"]
        orig = "Imported software (Cat. 21)" if "注进" in ref else "Domestic software (Cat. 21)"
        c = ref_to_case.get(ref)
        if c:
            bucket = "cmde_reviewed" if c["review_status"] != "unrecovered" else "scope_only"
        else:
            bucket = "unincluded"
        by_year[yr][bucket] += 1
        dom_counts[dom][bucket] += 1
        orig_counts[orig][bucket] += 1

    annual_cat21_series = [
        {
            "year": yr,
            "cmde_reviewed": by_year[yr]["cmde_reviewed"],
            "scope_only": by_year[yr]["scope_only"],
            "unincluded": by_year[yr]["unincluded"],
            "clinical_scope": sum(by_year[yr].values()),
        }
        for yr in sorted(by_year)
    ]

    domain_selection = []
    for key, label in DOMAIN_SPECS:
        tot = sum(dom_counts[key].values())
        inc = dom_counts[key]["cmde_reviewed"] + dom_counts[key]["scope_only"]
        domain_selection.append({
            "key": key,
            "label": label,
            "cmde_reviewed": dom_counts[key]["cmde_reviewed"],
            "scope_only": dom_counts[key]["scope_only"],
            "included": inc,
            "unincluded": dom_counts[key]["unincluded"],
            "total": tot,
            "pct": pct(inc, tot),
        })

    origin_selection = []
    for label in ("Domestic software (Cat. 21)", "Imported software (Cat. 21)"):
        tot = sum(orig_counts[label].values())
        inc = orig_counts[label]["cmde_reviewed"] + orig_counts[label]["scope_only"]
        origin_selection.append({
            "label": label,
            "cmde_reviewed": orig_counts[label]["cmde_reviewed"],
            "scope_only": orig_counts[label]["scope_only"],
            "included": inc,
            "unincluded": orig_counts[label]["unincluded"],
            "total": tot,
            "pct": pct(inc, tot),
        })

    zy_buckets = collections.Counter(r["crosswalk_category"] for r in zy)
    zy_digits = {r["registration_digits"] for r in zy}

    def _digits(ref: str) -> str:
        out = "".join(ch for ch in ref if ch.isdigit())
        return out

    cohort_outside_zy = [
        c["case_id"]
        for c in sorted(cases, key=lambda x: x["case_id"])
        if _digits(c["reference"]) not in zy_digits
    ]

    return {
        "monthly_rosters_count": len(monthly),
        "annual_reconciliation": annual_rows,
        "annual_report_total": sum(r["annual_report_initial"] for r in annual_rows),
        "monthly_notice_total": sum(r["monthly_notice_total"] for r in annual_rows),
        "extracted_row_total": sum(r["extracted_rows"] for r in annual_rows),
        "unique_initial_class_iii_total": sum(r["unique_initial_class_iii"] for r in annual_rows),
        "category_21_total": len(cat21),
        "category_21_excluded": len(out_of_scope_cat21),
        "category_21_clinical_scope": len(in_scope_cat21),
        "category_21_multi_cert_ecg_unresolved": sum(
            1 for r in in_scope_cat21 if r["domain_bucket"] == "ecg_waveform"
        ),
        "category_21_corroborated": sum(
            r["cmde_reviewed"] + r["scope_only"] for r in annual_cat21_series
        ),
        "category_21_unincluded": sum(r["unincluded"] for r in annual_cat21_series),
        "annual_cat21_series": annual_cat21_series,
        "domain_selection": domain_selection,
        "origin_selection": origin_selection,
        "zhang_yan_crosswalk": {
            "total_rows": len(zy),
            "buckets": dict(sorted(zy_buckets.items())),
            "provincial_class_ii": zy_buckets["provincial_class_ii"],
            "in_cohort_35": zy_buckets["in_cohort_35"],
            "unreviewed_cat21": sum(v for k, v in zy_buckets.items() if k.startswith("cat21_unreviewed:")),
            "ctaplus_excluded": zy_buckets["cat21_reviewed_excluded_ctaplus"],
            "ecg_total": zy_buckets["cat21_ecg_excluded"] + zy_buckets["roster_class3_non_cat21_ecg"],
            "cat21_ecg": zy_buckets["cat21_ecg_excluded"],
            "non_cat21_ecg": zy_buckets["roster_class3_non_cat21_ecg"],
            "transcription_mismatch": zy_buckets["transcription_mismatch_in_zhang_yan"],
            "cohort_outside_zhang_yan": cohort_outside_zy,
        },
        "raw_audit_summary": raw_summary["frame_and_udi_audit"],
        "raw_pre_reconciliation_substantiation": raw_summary["raw_pre_reconciliation_substantiation"],
    }


def _tally_comparisons(
    evids: list[dict[str, str]],
    *,
    treat_insufficient_as_match: bool = False,
) -> dict[str, int]:
    cc = collections.Counter(e["correspondence"] for e in evids)
    direct = cc["direct"]
    partial = cc["partial"] + (cc["insufficient_information"] if treat_insufficient_as_match else 0)
    insuff = 0 if treat_insufficient_as_match else cc["insufficient_information"]
    return {
        "direct": direct,
        "partial": partial,
        "aligned": direct + partial,
        "different_proposition": cc["different_proposition"],
        "insufficient_information": insuff,
        "not_assessed": cc["not_assessed"],
        "not_applicable": cc["not_applicable"],
    }


def compute_cmde_and_sensitivity(data_dir: Path) -> dict[str, Any]:
    cases = read_csv(data_dir / "cohort-35-cases.csv")
    conds = read_csv(data_dir / "cohort-35-conditions.csv")
    evids = read_csv(data_dir / "cohort-35-evidence.csv")

    cmde_conds = [
        c for c in conds
        if c["cmde_review_published"] == "True" and c["source_scope"] == "detailed_review"
    ]
    cmde_cid_map = {c["reader_condition_id"]: c for c in cmde_conds}
    cmde_evids = [
        e for e in evids
        if e["reader_condition_id"] in cmde_cid_map
        and e["evidence_document_id"] not in EXTERNAL_DOC_IDS
    ]
    ev_by_cid: dict[str, list[dict[str, str]]] = collections.defaultdict(list)
    for e in cmde_evids:
        ev_by_cid[e["reader_condition_id"]].append(e)

    def clause_status(cid: str) -> str:
        sts = [e["correspondence"] for e in ev_by_cid[cid]]
        if not sts or all(s == "not_applicable" for s in sts):
            return "not_applicable"
        if "direct" in sts:
            return "direct"
        if "partial" in sts:
            return "partial"
        return "unaligned"

    by_role: dict[str, dict[str, Any]] = {}
    for role in ROLES:
        rc = [c for c in cmde_conds if c["role"] == role]
        rc_ass = [c for c in rc if clause_status(c["reader_condition_id"]) != "not_applicable"]
        revs = [e for e in cmde_evids if cmde_cid_map[e["reader_condition_id"]]["role"] == role]
        subst = [e for e in revs if e["correspondence"] != "not_applicable"]
        cc = collections.Counter(e["correspondence"] for e in revs)
        p_tiers = collections.Counter(
            classify_partial_tier(e, role) for e in subst if e["correspondence"] == "partial"
        )
        cl_st = collections.Counter(clause_status(c["reader_condition_id"]) for c in rc_ass)
        by_role[role] = {
            "key": role,
            "label": ROLE_LABELS[role],
            "approvals_k_of_31": len({c["case_id"] for c in rc}),
            "conditions_total": len(rc),
            "conditions_assessable": len(rc_ass),
            "conditions_excluded_na": len(rc) - len(rc_ass),
            "clause_direct": cl_st["direct"],
            "clause_partial": cl_st["partial"],
            "clause_aligned": cl_st["direct"] + cl_st["partial"],
            "comparisons_total": len(revs),
            "comparisons_substantive": len(subst),
            "not_applicable": cc["not_applicable"],
            "correspondence": {k: cc[k] for k in CORR_LEVELS},
            "partial_p1": p_tiers["partial_p1"],
            "partial_p2": p_tiers["partial_p2"],
            "specificity": dict(collections.Counter(c["condition_specificity"] for c in rc)),
            "statement_force": dict(collections.Counter(c["statement_force"] for c in rc)),
            "actor_category": dict(collections.Counter(c["actor_category"] for c in rc)),
            "risk_control_reliance": dict(collections.Counter(c["risk_control_reliance"] for c in rc)),
        }

    def agg_roles(role_list: tuple[str, ...]) -> dict[str, int]:
        rc = [c for c in cmde_conds if c["role"] in role_list]
        rc_ass = [c for c in rc if clause_status(c["reader_condition_id"]) != "not_applicable"]
        subst = [
            e for e in cmde_evids
            if cmde_cid_map[e["reader_condition_id"]]["role"] in role_list
            and e["correspondence"] != "not_applicable"
        ]
        cc = collections.Counter(e["correspondence"] for e in subst)
        p_tiers = collections.Counter(
            classify_partial_tier(e, cmde_cid_map[e["reader_condition_id"]]["role"])
            for e in subst if e["correspondence"] == "partial"
        )
        cl_st = collections.Counter(clause_status(c["reader_condition_id"]) for c in rc_ass)
        return {
            "conditions_total": len(rc),
            "conditions_assessable": len(rc_ass),
            "clause_direct": cl_st["direct"],
            "clause_partial": cl_st["partial"],
            "clause_aligned": cl_st["direct"] + cl_st["partial"],
            "comparisons_substantive": len(subst),
            "direct": cc["direct"],
            "partial": cc["partial"],
            "partial_p1": p_tiers["partial_p1"],
            "partial_p2": p_tiers["partial_p2"],
            "different_proposition": cc["different_proposition"],
            "insufficient_information": cc["insufficient_information"],
            "not_assessed": cc["not_assessed"],
            "aligned": cc["direct"] + cc["partial"],
        }

    groups = {
        "core_assistance": agg_roles(("clinical_assistance",)),
        "operational_safeguards": agg_roles(("input_preparation", "output_verification", "final_decision")),
        "all_non_core": agg_roles(("input_preparation", "output_verification", "final_decision", "user_competence")),
        "total": agg_roles(ROLES),
    }

    # Exploratory 3-criterion explicit risk-control reliance
    strict_rc = [
        c for c in cmde_conds
        if c["role"] != "clinical_assistance"
        and c["statement_force"] == "required"
        and c["risk_control_reliance"] == "affirmative"
    ]
    strict_cids = {c["reader_condition_id"] for c in strict_rc}
    strict_ass = [c for c in strict_rc if clause_status(c["reader_condition_id"]) != "not_applicable"]
    strict_cl_st = collections.Counter(clause_status(c["reader_condition_id"]) for c in strict_ass)
    strict_op = [c for c in strict_ass if c["role"] in ("input_preparation", "output_verification", "final_decision")]
    strict_op_st = collections.Counter(clause_status(c["reader_condition_id"]) for c in strict_op)
    strict_evids = [e for e in cmde_evids if e["reader_condition_id"] in strict_cids]
    strict_ev_counts = _tally_comparisons(strict_evids)
    strict_subst_n = len(strict_evids) - strict_ev_counts["not_applicable"]

    exploratory_risk = {
        "reviews_n": len({c["case_id"] for c in strict_rc}),
        "clauses_total": len(strict_rc),
        "clauses_assessable": len(strict_ass),
        "clauses_excluded_na": len(strict_rc) - len(strict_ass),
        "clause_direct": strict_cl_st["direct"],
        "clause_partial": strict_cl_st["partial"],
        "clause_aligned": strict_cl_st["direct"] + strict_cl_st["partial"],
        "clause_aligned_pct": pct(strict_cl_st["direct"] + strict_cl_st["partial"], len(strict_ass)),
        "operational_assessable": len(strict_op),
        "operational_aligned": strict_op_st["direct"] + strict_op_st["partial"],
        "operational_aligned_pct": pct(strict_op_st["direct"] + strict_op_st["partial"], len(strict_op)),
        "comparisons_substantive": strict_subst_n,
        "comparisons": strict_ev_counts,
        "comparisons_aligned_pct": pct(strict_ev_counts["aligned"], strict_subst_n),
    }

    # Within-review paired rollups
    all_case_ids = sorted({c["case_id"] for c in cmde_conds})
    paired = {}
    for group_name, role_set in (
        ("operational_safeguards", {"input_preparation", "output_verification", "final_decision"}),
        ("non_core_all", {"input_preparation", "output_verification", "final_decision", "user_competence"}),
    ):
        paired_n = core_any_n = op_any_n = op_all_n = both_any_n = core_only_n = 0
        for cid in all_case_ids:
            core_c = [
                c for c in cmde_conds
                if c["case_id"] == cid and c["role"] == "clinical_assistance"
                and clause_status(c["reader_condition_id"]) != "not_applicable"
            ]
            op_c = [
                c for c in cmde_conds
                if c["case_id"] == cid and c["role"] in role_set
                and clause_status(c["reader_condition_id"]) != "not_applicable"
            ]
            if core_c and op_c:
                paired_n += 1
                c_any = any(clause_status(c["reader_condition_id"]) in ("direct", "partial") for c in core_c)
                o_any = any(clause_status(c["reader_condition_id"]) in ("direct", "partial") for c in op_c)
                o_all = all(clause_status(c["reader_condition_id"]) in ("direct", "partial") for c in op_c)
                core_any_n += int(c_any)
                op_any_n += int(o_any)
                op_all_n += int(o_all)
                both_any_n += int(c_any and o_any)
                core_only_n += int(c_any and not o_any)
        paired[group_name] = {
            "paired_reviews_n": paired_n,
            "core_any_aligned": core_any_n,
            "target_any_aligned": op_any_n,
            "target_all_aligned": op_all_n,
            "both_any_aligned": both_any_n,
            "core_aligned_target_unaligned": core_only_n,
        }

    # 21-registrant cluster leave-one-out
    case_to_app = {c["case_id"]: c["applicant"] for c in cmde_conds}
    applicants = sorted(set(case_to_app.values()))
    loo_rows = []
    omit_ui = None
    for app in applicants:
        keep_ev = [e for e in cmde_evids if e["correspondence"] != "not_applicable" and case_to_app[e["case_id"]] != app]
        keep_nc = [e for e in keep_ev if cmde_cid_map[e["reader_condition_id"]]["role"] != "clinical_assistance"]
        ov = pct(sum(1 for e in keep_ev if e["correspondence"] in ("direct", "partial")), len(keep_ev))
        nc = pct(sum(1 for e in keep_nc if e["correspondence"] in ("direct", "partial")), len(keep_nc))
        entry = {
            "applicant": app,
            "subst_n": len(keep_ev),
            "overall_aligned_pct": ov,
            "noncore_n": len(keep_nc),
            "noncore_aligned_pct": nc,
        }
        loo_rows.append(entry)
        if "联影" in app:
            omit_ui = entry

    registrant_loo = {
        "registrants_n": len(applicants),
        "overall_min_pct": min(r["overall_aligned_pct"] for r in loo_rows),
        "overall_max_pct": max(r["overall_aligned_pct"] for r in loo_rows),
        "noncore_min_pct": min(r["noncore_aligned_pct"] for r in loo_rows),
        "noncore_max_pct": max(r["noncore_aligned_pct"] for r in loo_rows),
        "omit_united_imaging": omit_ui,
    }

    # Evidence-kind matrix (Online Supplementary Table 7, 161 pure-CMDE comparisons)
    ev_kind_rows = []
    col_totals = collections.Counter()
    for role in ROLES:
        revs = [e for e in cmde_evids if cmde_cid_map[e["reader_condition_id"]]["role"] == role]
        kc = collections.Counter(e["evidence_kind"] for e in revs)
        counts = [kc[ck] for ck, _ in EVIDENCE_KIND_COLUMNS]
        for (ck, _), cnt in zip(EVIDENCE_KIND_COLUMNS, counts):
            col_totals[ck] += cnt
        ev_kind_rows.append({
            "key": role,
            "label": ROLE_LABELS[role],
            "total": len(revs),
            "counts": counts,
        })
    evidence_kind_matrix = {
        "columns": [
            {"key": ck, "label": cl, "total": col_totals[ck]}
            for ck, cl in EVIDENCE_KIND_COLUMNS
        ],
        "rows": ev_kind_rows,
        "grand_total": sum(r["total"] for r in ev_kind_rows),
    }

    # Full 14-row Sensitivity Matrix (Online Supplementary Table 5, Panel 5C)
    # Row 2: Inclusive competence boundary (retain 7 bare-licensure clauses as not_assessed)
    incl_evids = [
        {**e, "correspondence": "not_assessed"} if e["reader_condition_id"] in BARE_LICENSURE_CLAUSE_IDS else e
        for e in cmde_evids
    ]
    incl_t = _tally_comparisons(incl_evids)

    # Row 4: Prespecified 147-clause baseline reconstructed from prespecified_correspondence
    # Add back the 4 coalesced Stage 1 colonoscopy sub-clauses (R06-C03, R08-C04, R09-C03, R11-C03; all partial)
    prespec_c = [c for c in conds if c["cmde_review_published"] == "True" and c["source_scope"] != "research_workflow"]
    prespec_cids = {c["reader_condition_id"] for c in prespec_c}
    prespec_e = [
        {**e, "correspondence": e["prespecified_correspondence"]}
        for e in evids
        if e["reader_condition_id"] in prespec_cids
    ]
    prespec_t = _tally_comparisons(prespec_e)
    prespec_clauses_n = len(prespec_c) + 4
    prespec_subst_n = len(prespec_e) - prespec_t["not_applicable"] + 4
    prespec_partial_n = prespec_t["partial"] + 4

    # Sensitivity rows: S71-supplemented quantitative floor & 146-clause colonoscopy split
    s71_e = [
        {**e, "correspondence": "partial"}
        if (e["reader_comparison_id"] in ("R02-E01", "R02-E06") and e.get("external_corroboration", "").strip())
        else e
        for e in cmde_evids
    ]
    s71_t = _tally_comparisons(s71_e)
    split146_e_n = len(cmde_evids) - _tally_comparisons(cmde_evids)["not_applicable"] + 4

    # Row 5: Full cohort 35 (31 pure-CMDE + 4 scope-only)
    fc_c = [
        c for c in conds
        if (c["cmde_review_published"] == "True" and c["source_scope"] == "detailed_review")
        or c["cmde_review_published"] == "False"
    ]
    fc_cids = {c["reader_condition_id"] for c in fc_c}
    fc_e = [e for e in evids if e["reader_condition_id"] in fc_cids and e["evidence_document_id"] not in EXTERNAL_DOC_IDS]
    fc_t = _tally_comparisons(fc_e)

    # Row 6 & 7: Dual-coded 25 and Pre-calibration 19
    def _subset_by_cases(id_set: frozenset[str]) -> tuple[int, int, dict[str, int]]:
        sc = [c for c in cmde_conds if c["case_id"] in id_set]
        scids = {c["reader_condition_id"] for c in sc}
        se = [e for e in cmde_evids if e["reader_condition_id"] in scids]
        return len(id_set), len(sc), _tally_comparisons(se)

    d25_k, d25_c, d25_t = _subset_by_cases(DUAL25_CMDE_IDS)
    p19_k, p19_c, p19_t = _subset_by_cases(PRECAL_CMDE_IDS)

    # Row 8 & 9: Insufficient-info excluded / treated as match
    no_insuff_e = [e for e in cmde_evids if e["correspondence"] != "insufficient_information"]
    no_insuff_t = _tally_comparisons(no_insuff_e)
    insuff_match_t = _tally_comparisons(cmde_evids, treat_insufficient_as_match=True)

    # Row 10: Leave-out United Imaging (n = 6)
    non_ui_ids = frozenset(c["case_id"] for c in cmde_conds if "联影" not in c["applicant"])
    noui_k, noui_c, noui_t = _subset_by_cases(non_ui_ids)

    # Row 11 & 12: Non-core & Operational safeguards
    nc_t = groups["all_non_core"]
    op_t = groups["operational_safeguards"]
    nc_na = sum(by_role[r]["not_applicable"] for r in ("input_preparation", "output_verification", "final_decision", "user_competence"))
    op_na = sum(by_role[r]["not_applicable"] for r in ("input_preparation", "output_verification", "final_decision"))

    prim_t = _tally_comparisons(cmde_evids)
    prim_subst = len(cmde_evids) - prim_t["not_applicable"]

    def _sens_row(label: str, k: int, c: int, e: int, d: int, p: int, diff: int | None, insuff: int | None, unass: int | None, na: int, unit: str = "comparisons") -> dict[str, Any]:
        return {
            "subset": label,
            "approvals_k": k,
            "clauses_c": c,
            "denom_e": e,
            "unit": unit,
            "direct": d,
            "partial": p,
            "aligned": d + p,
            "aligned_pct": pct(d + p, e),
            "different_proposition": diff,
            "insufficient_information": insuff,
            "not_assessed": unass,
            "not_applicable_excluded": na,
        }

    sensitivity_matrix = [
        _sens_row("Primary pure-CMDE dataset (31 official PDFs)", 31, len(cmde_conds), prim_subst, prim_t["direct"], prim_t["partial"], prim_t["different_proposition"], prim_t["insufficient_information"], prim_t["not_assessed"], prim_t["not_applicable"]),
        _sens_row("Inclusive competence boundary (retain 7 bare-licensure clauses)", 31, len(cmde_conds), len(incl_evids) - incl_t["not_applicable"], incl_t["direct"], incl_t["partial"], incl_t["different_proposition"], incl_t["insufficient_information"], incl_t["not_assessed"], incl_t["not_applicable"]),
        _sens_row("All raw comparisons in denominator (no exclusions)", 31, len(cmde_conds), len(cmde_evids), prim_t["direct"], prim_t["partial"], prim_t["different_proposition"], prim_t["insufficient_information"], prim_t["not_assessed"], prim_t["not_applicable"]),
        _sens_row("Issuer-supplemented quantitative floor (+ Airdoc HKEX S71)", 31, len(cmde_conds), len(s71_e) - s71_t["not_applicable"], s71_t["direct"], s71_t["partial"], s71_t["different_proposition"], s71_t["insufficient_information"], s71_t["not_assessed"], s71_t["not_applicable"]),
        _sens_row("Sub-sentence colonoscopy split + qualitative floor (146-clause specification)", 31, len(cmde_conds) + 4, split146_e_n, prim_t["direct"], prim_t["partial"] + 7, prim_t["different_proposition"], prim_t["insufficient_information"] - 3, prim_t["not_assessed"], prim_t["not_applicable"]),
        _sens_row("Prespecified 147-clause baseline", 31, prespec_clauses_n, prespec_subst_n, prespec_t["direct"], prespec_partial_n, prespec_t["different_proposition"], prespec_t["insufficient_information"], prespec_t["not_assessed"], prespec_t["not_applicable"]),
        _sens_row("Full cohort (31 pure-CMDE + 4 scope-only)", 35, len(fc_c), len(fc_e) - fc_t["not_applicable"], fc_t["direct"], fc_t["partial"], fc_t["different_proposition"], fc_t["insufficient_information"], fc_t["not_assessed"], fc_t["not_applicable"]),
        _sens_row("Dual-coded CMDE reviews, Stages 1-3", d25_k, d25_c, sum(d25_t[x] for x in ("direct", "partial", "different_proposition", "insufficient_information", "not_assessed")), d25_t["direct"], d25_t["partial"], d25_t["different_proposition"], d25_t["insufficient_information"], d25_t["not_assessed"], d25_t["not_applicable"]),
        _sens_row("Pre-calibration CMDE reviews, Stages 1-2", p19_k, p19_c, sum(p19_t[x] for x in ("direct", "partial", "different_proposition", "insufficient_information", "not_assessed")), p19_t["direct"], p19_t["partial"], p19_t["different_proposition"], p19_t["insufficient_information"], p19_t["not_assessed"], p19_t["not_applicable"]),
        _sens_row("Insufficient-info excluded (upper bound)", 31, len(cmde_conds), sum(no_insuff_t[x] for x in ("direct", "partial", "different_proposition", "insufficient_information", "not_assessed")), no_insuff_t["direct"], no_insuff_t["partial"], no_insuff_t["different_proposition"], 0, no_insuff_t["not_assessed"], no_insuff_t["not_applicable"]),
        _sens_row("Insufficient-info treated as match", 31, len(cmde_conds), prim_subst, insuff_match_t["direct"], insuff_match_t["partial"], insuff_match_t["different_proposition"], 0, insuff_match_t["not_assessed"], insuff_match_t["not_applicable"]),
        _sens_row("Leave-out top registrant (United Imaging, n = 6)", noui_k, noui_c, sum(noui_t[x] for x in ("direct", "partial", "different_proposition", "insufficient_information", "not_assessed")), noui_t["direct"], noui_t["partial"], noui_t["different_proposition"], noui_t["insufficient_information"], noui_t["not_assessed"], noui_t["not_applicable"]),
        _sens_row("Non-core roles combined (Roles 1, 3-5)", 31, nc_t["conditions_total"], nc_t["comparisons_substantive"], nc_t["direct"], nc_t["partial"], nc_t["different_proposition"], nc_t["insufficient_information"], nc_t["not_assessed"], nc_na),
        _sens_row("Operational safeguards (Roles 1, 3, 4)", 31, op_t["conditions_total"], op_t["comparisons_substantive"], op_t["direct"], op_t["partial"], op_t["different_proposition"], op_t["insufficient_information"], op_t["not_assessed"], op_na),
        _sens_row("Strict 3-criterion risk-control reliance (clause level)", exploratory_risk["reviews_n"], exploratory_risk["clauses_total"], exploratory_risk["clauses_assessable"], exploratory_risk["clause_direct"], exploratory_risk["clause_partial"], None, None, None, exploratory_risk["clauses_excluded_na"], unit="clauses"),
        _sens_row("Strict 3-criterion risk-control reliance (comparison level)", exploratory_risk["reviews_n"], exploratory_risk["clauses_total"], strict_subst_n, strict_ev_counts["direct"], strict_ev_counts["partial"], strict_ev_counts["different_proposition"], strict_ev_counts["insufficient_information"], strict_ev_counts["not_assessed"], strict_ev_counts["not_applicable"]),
    ]

    # 35-case attribution register (Panel 6A) and 31-review matrix (Online Supplementary Figure 1)
    conds_by_case: dict[str, list[dict[str, str]]] = collections.defaultdict(list)
    for c in conds:
        if (c["cmde_review_published"] == "True" and c["source_scope"] == "detailed_review") or (
            c["cmde_review_published"] == "False" and c["source_scope"] == "supplementary_scope"
        ):
            conds_by_case[c["case_id"]].append(c)

    evids_by_case_subst: dict[str, list[dict[str, str]]] = collections.defaultdict(list)
    for e in evids:
        if e["evidence_document_id"] in EXTERNAL_DOC_IDS:
            continue
        if e["reader_condition_id"] in cmde_cid_map or e["cmde_review_published"] == "False":
            if e["correspondence"] != "not_applicable":
                evids_by_case_subst[e["case_id"]].append(e)

    register_35 = []
    for c in cases:
        cid = c["case_id"]
        sub_e = evids_by_case_subst[cid]
        cc = collections.Counter(e["correspondence"] for e in sub_e)
        register_35.append({
            "case_id": cid,
            "reference": c["reference"],
            "roster_month": c["roster_month"],
            "approval_year": c["approval_year"],
            "era": c["era"],
            "applicant": c["applicant"],
            "observed_model": c["observed_model"],
            "observed_release": c["observed_release"],
            "cmde_review_published": c["cmde_review_published"],
            "review_status": c["review_status"],
            "review_warning_disclosure": c["review_warning_disclosure"],
            "post_market_study_stated": c["post_market_study_stated"],
            "regulatory_conditions": len(conds_by_case[cid]),
            "research_workflow_conditions": int(c["research_workflow_conditions"]),
            "substantive_comparisons": len(sub_e),
            "direct": cc["direct"],
            "partial": cc["partial"],
            "different_proposition": cc["different_proposition"],
            "insufficient_information": cc["insufficient_information"],
            "not_assessed": cc["not_assessed"],
        })

    # Era sensitivity matrix (Online Supplementary Table 6, Panel 6B)
    cmde_cases = [c for c in cases if c["review_status"] != "unrecovered"]

    def _era_block(subset_cases: list[dict[str, str]], label: str) -> dict[str, Any]:
        id_set = {c["case_id"] for c in subset_cases}
        sc = [c for c in cmde_conds if c["case_id"] in id_set]
        se = [e for e in cmde_evids if e["case_id"] in id_set and e["correspondence"] != "not_applicable"]
        gen_n = sum(1 for c in sc if c["condition_specificity"] == "generic_qualification_or_positioning")
        inst_n = sum(1 for c in sc if c["condition_specificity"] == "institutional_or_workflow_rule")
        man_n = sum(1 for c in subset_cases if c["review_warning_disclosure"] == "incorporated_by_reference_to_ifu")
        pm_n = sum(1 for c in subset_cases if c["post_market_study_stated"].startswith("yes_"))
        dir_n = sum(1 for e in se if e["correspondence"] == "direct")
        par_n = sum(1 for e in se if e["correspondence"] == "partial")
        k = len(subset_cases)
        return {
            "era_label": label,
            "reviews_n": k,
            "clauses_c": len(sc),
            "clauses_per_review": round(len(sc) / k, 2) if k else 0.0,
            "generic_n": gen_n,
            "generic_pct": pct(gen_n, len(sc)),
            "institutional_n": inst_n,
            "institutional_pct": pct(inst_n, len(sc)),
            "manual_only_n": man_n,
            "manual_only_pct": pct(man_n, k),
            "post_market_stated_n": pm_n,
            "post_market_stated_pct": pct(pm_n, k),
            "substantive_comparisons_e": len(se),
            "direct": dir_n,
            "partial": par_n,
            "aligned": dir_n + par_n,
            "aligned_pct": pct(dir_n + par_n, len(se)),
        }

    era_early = [c for c in cmde_cases if c["era"] == "2020-2021"]
    era_late = [c for c in cmde_cases if c["era"] == "2022-2025"]
    era_early_non_retinal = [c for c in era_early if c["case_id"] not in ("R02", "R03")]
    era_sensitivity = [
        _era_block(era_early, "2020-21"),
        _era_block(era_late, "2022-25"),
        _era_block(era_early_non_retinal, "Non-retinal 2020-21"),
        _era_block(cmde_cases, "Total reviewed"),
    ]

    # Chronological 31-approval matrix for Online Supplementary Figure 1
    role_conds: dict[tuple[str, str], list[dict[str, str]]] = collections.defaultdict(list)
    for c in cmde_conds:
        role_conds[(c["case_id"], c["role"])].append(c)

    t4_sorted = sorted(cmde_cases, key=lambda x: (x["roster_month"], x["reference"]))
    cohort_31_matrix = []
    for c in t4_sorted:
        cid = c["case_id"]
        raw_m = c["observed_model"]
        disp = ASCII_MODEL_MAP.get(raw_m, raw_m)
        if "联影" in c["applicant"]:
            disp = f"{disp}†"
        role_cells: dict[str, Any] = {}
        for rk in ROLES:
            rc = role_conds[(cid, rk)]
            if not rc:
                role_cells[rk] = None
            else:
                evs = [e for cond in rc for e in ev_by_cid[cond["reader_condition_id"]]]
                best = max((e["correspondence"] for e in evs), key=lambda k: CORR_RANK[k])
                aff = any(cond["risk_control_reliance"] == "affirmative" for cond in rc)
                role_cells[rk] = {"best_correspondence": best, "affirmative_risk": aff}
        all_evs = [e for rk in ROLES for cond in role_conds[(cid, rk)] for e in ev_by_cid[cond["reader_condition_id"]]]
        subst_evs = [e for e in all_evs if e["correspondence"] != "not_applicable"]
        cohort_31_matrix.append({
            "case_id": cid,
            "roster_month": c["roster_month"],
            "era": c["era"],
            "display_model": disp,
            "clinical_task": CLINICAL_TASK_MAP[cid],
            "direct_comparisons": sum(1 for e in subst_evs if e["correspondence"] == "direct"),
            "partial_comparisons": sum(1 for e in subst_evs if e["correspondence"] == "partial"),
            "substantive_comparisons": len(subst_evs),
            "warning_disclosure": c["review_warning_disclosure"],
            "post_market_study": c["post_market_study_stated"],
            "roles": role_cells,
        })

    return {
        "cmde_reviews_n": len(all_case_ids),
        "registrants_n": len(applicants),
        "clauses_total": len(cmde_conds),
        "clauses_assessable": groups["total"]["conditions_assessable"],
        "clauses_excluded_na": len(cmde_conds) - groups["total"]["conditions_assessable"],
        "comparisons_total": len(cmde_evids),
        "comparisons_substantive": prim_subst,
        "by_role": by_role,
        "groups": groups,
        "exploratory_explicit_risk_reliance": exploratory_risk,
        "paired_within_review": paired,
        "registrant_loo": registrant_loo,
        "evidence_kind_matrix": evidence_kind_matrix,
        "sensitivity_matrix": sensitivity_matrix,
        "register_35": register_35,
        "era_sensitivity": era_sensitivity,
        "cohort_31_matrix": cohort_31_matrix,
    }


def compute_reliability(data_dir: Path) -> dict[str, Any]:
    case_rows = read_csv(data_dir / "case-agreement-33.csv")

    by_stage: dict[str, list[dict[str, str]]] = collections.defaultdict(list)
    for r in case_rows:
        by_stage[r["stage"]].append(r)

    def _stat(pairs: list[tuple[str, str]], k_nominal: int | None = None) -> dict[str, Any]:
        n = len(pairs)
        agree = sum(1 for a, b in pairs if a == b)
        return {
            "n": n,
            "agree": agree,
            "pct": pct(agree, n),
            "kappa": cohens_kappa_strict(pairs),
            "ac1": gwets_ac1(pairs, k_nominal),
        }

    case_specs = (
        ("binary_inclusion", lambda r: "supported" if r["a_eligibility_judgement"] == "supported" else "not_supported", lambda r: "supported" if r["b_eligibility_judgement"] == "supported" else "not_supported"),
        ("eligibility_judgement", lambda r: r["a_eligibility_judgement"], lambda r: r["b_eligibility_judgement"]),
        ("review_annex_extractable", lambda r: f"{r['a_review_status']}|{r['a_annex_status']}|{r['a_extractable_conditions_present']}", lambda r: f"{r['b_review_status']}|{r['b_annex_status']}|{r['b_extractable_conditions_present']}"),
        ("post_market_study_stated", lambda r: r["a_post_market_study_stated"], lambda r: r["b_post_market_study_stated"]),
        ("observed_release_norm", lambda r: r["a_observed_release_norm"], lambda r: r["b_observed_release_norm"]),
        ("review_warning_disclosure", lambda r: r["a_review_warning_disclosure"], lambda r: r["b_review_warning_disclosure"]),
    )

    panel_5a: dict[str, dict[str, dict[str, Any]]] = {}
    for stage_key, rows in (
        ("stage1", by_stage["stage1"]),
        ("stage2", by_stage["stage2"]),
        ("stage3", by_stage["stage3"]),
        ("combined_33", case_rows),
    ):
        panel_5a[stage_key] = {}
        for field_key, fa, fb in case_specs:
            pairs = [(fa(r), fb(r)) for r in rows]
            panel_5a[stage_key][field_key] = _stat(pairs, k_nominal=None)

    def _to_3way(val: str) -> str:
        if val in ("direct", "partial"):
            return "aligned"
        if val == "not_applicable":
            return "not_applicable"
        return "unaligned"

    cw_all = read_csv(data_dir / "proposition-agreement-crosswalk.csv")
    panel_5b: dict[str, dict[str, Any]] = {}
    for stage_key in ("stage1", "stage2", "stage3"):
        all_rows = [r for r in cw_all if r["stage"] == stage_key]
        matched = [r for r in all_rows if r.get("a_condition_id") and r.get("b_condition_id")]
        field_stats: dict[str, dict[str, Any]] = {}
        for field_key, a_col, b_col, k_nom in (
            ("role", "a_role", "b_role", 5),
            ("specificity", "a_specificity", "b_specificity", 3),
            ("actor_category", "a_actor_category", "b_actor_category", 4),
            ("statement_force", "a_statement_force", "b_statement_force", 3),
            ("risk_control_reliance", "a_risk_reliance", "b_risk_reliance", 3),
            ("correspondence_6way", "a_correspondence", "b_correspondence", 6),
        ):
            pairs = [(r[a_col], r[b_col]) for r in matched if r.get(a_col) and r.get(b_col)]
            st = _stat(pairs, k_nominal=k_nom)
            st["k_nominal"] = k_nom
            field_stats[field_key] = st
        p3 = [(_to_3way(r["a_correspondence"]), _to_3way(r["b_correspondence"])) for r in matched if r.get("a_correspondence") and r.get("b_correspondence")]
        st3 = _stat(p3, k_nominal=3)
        st3["k_nominal"] = 3
        field_stats["correspondence_3way"] = st3

        # Assessable-only subsets (excluding pairs where either reader coded not_applicable)
        assess_pairs = [
            (r["a_correspondence"], r["b_correspondence"])
            for r in matched
            if r.get("a_correspondence") and r.get("b_correspondence")
            and r["a_correspondence"] != "not_applicable"
            and r["b_correspondence"] != "not_applicable"
        ]
        p_bin = [
            ("aligned" if a in ("direct", "partial") else "unaligned", "aligned" if b in ("direct", "partial") else "unaligned")
            for a, b in assess_pairs
        ]
        st_bin = _stat(p_bin, k_nominal=2)
        st_bin["k_nominal"] = 2
        field_stats["correspondence_assessable_binary"] = st_bin

        p_3lvl = [
            (a if a in ("direct", "partial") else "unaligned", b if b in ("direct", "partial") else "unaligned")
            for a, b in assess_pairs
        ]
        st_3lvl = _stat(p_3lvl, k_nominal=3)
        st_3lvl["k_nominal"] = 3
        field_stats["correspondence_assessable_3level"] = st_3lvl

        # Raw pre-reconciliation non-NA substantiation
        a_subst = [r["a_correspondence"] for r in all_rows if r.get("a_condition_id") and r.get("a_correspondence") and r["a_correspondence"] != "not_applicable"]
        b_subst = [r["b_correspondence"] for r in all_rows if r.get("b_condition_id") and r.get("b_correspondence") and r["b_correspondence"] != "not_applicable"]
        panel_5b[stage_key] = {
            "a_extracted": sum(1 for r in all_rows if r.get("a_condition_id")),
            "b_extracted": sum(1 for r in all_rows if r.get("b_condition_id")),
            "matched": len(matched),
            "raw_subst_a_aligned": sum(1 for x in a_subst if x in ("direct", "partial")),
            "raw_subst_a_total": len(a_subst),
            "raw_subst_b_aligned": sum(1 for x in b_subst if x in ("direct", "partial")),
            "raw_subst_b_total": len(b_subst),
            "fields": field_stats,
        }

    return {"panel_5a_case_agreement": panel_5a, "panel_5b_proposition_agreement": panel_5b}


def build_figure_data(frame: dict[str, Any], cmde: dict[str, Any]) -> dict[str, Any]:
    raw = frame["raw_audit_summary"]
    early = cmde["era_sensitivity"][0]
    late = cmde["era_sensitivity"][1]
    y2020 = next(r for r in frame["annual_cat21_series"] if r["year"] == "2020")
    y_rest = [r for r in frame["annual_cat21_series"] if r["year"] != "2020"]
    y_rest_cmde = sum(r["cmde_reviewed"] for r in y_rest)
    y_rest_tot = sum(r["clinical_scope"] for r in y_rest)

    roles_fig = []
    for rk in ROLES:
        r = cmde["by_role"][rk]
        roles_fig.append({
            "key": rk,
            "label": r["label"],
            "approvals": r["approvals_k_of_31"],
            "approvals_total": 31,
            "conditions": r["conditions_total"],
            "conditions_assessable": r["conditions_assessable"],
            "affirmative_reliance": r["risk_control_reliance"].get("affirmative", 0),
            "substantive_comparisons": r["comparisons_substantive"],
            "not_applicable": r["not_applicable"],
            "correspondence": {k: r["correspondence"][k] for k in ("direct", "partial", "different_proposition", "insufficient_information", "not_assessed")},
            "partial_p1": r["partial_p1"],
            "partial_p2": r["partial_p2"],
        })

    tot_g = cmde["groups"]["total"]
    return {
        "generated_date": "2026-12-26",
        "funnel": {
            "class_iii_certificates": raw["class_iii_certificates"],
            "monthly_rosters": frame["monthly_rosters_count"],
            "udi_union_rows": raw["udi_union_rows"],
            "udi_union_matched": raw["udi_union_matched"],
            "udi_union_matched_pct": raw["udi_union_matched_pct"],
            "udi_union_same_month": raw["udi_union_same_month"],
            "udi_union_same_month_pct": raw["udi_union_same_month_pct"],
            "udi_unaligned_checks": raw["udi_unaligned_checks"],
            "cat21_total": frame["category_21_total"],
            "cat21_excluded": frame["category_21_excluded"],
            "cat21_clinical_scope": frame["category_21_clinical_scope"],
            "all_cmde_2021_2025": 26,
            "corroborated_ai_cmde_2021_2025": y_rest_cmde,
            "cat21_2021_2025_total": y_rest_tot,
            "all_cmde_2021_2025_pct": pct(26, y_rest_tot),
            "corroborated_ai_cmde_2021_2025_pct": pct(y_rest_cmde, y_rest_tot),
            "hardware_screened": raw["hardware_screened"],
            "cat22_added": raw["cat22_added"],
            "cohort_total": len(cmde["register_35"]),
            "cmde_reviews": cmde["cmde_reviews_n"],
            "cmde_conditions": cmde["clauses_total"],
            "cmde_assessable": cmde["clauses_assessable"],
            "cmde_comparisons_substantive": cmde["comparisons_substantive"],
            "cmde_comparisons_total": cmde["comparisons_total"],
            "inspectability_ifu_recovered": raw["inspectability_ifu_recovered"],
            "inspectability_annex_recovered": raw["inspectability_annex_recovered"],
        },
        "roles": roles_fig,
        "groups": cmde["groups"],
        "totals": {
            "approvals": cmde["cmde_reviews_n"],
            "conditions": cmde["clauses_total"],
            "conditions_assessable": cmde["clauses_assessable"],
            "affirmative_reliance": sum(r["affirmative_reliance"] for r in roles_fig),
            "substantive_comparisons": cmde["comparisons_substantive"],
            "not_applicable": cmde["clauses_excluded_na"],
            "correspondence": {k: tot_g[k] for k in ("direct", "partial", "different_proposition", "insufficient_information", "not_assessed")},
            "partial_p1": tot_g["partial_p1"],
            "partial_p2": tot_g["partial_p2"],
        },
        "era_shift": [
            {
                "title": "Substantive evidence alignment",
                "subtitle": "Direct + partial (pure CMDE)",
                "early_label": f"2020-21 (n={early['substantive_comparisons_e']})",
                "early_pct": early["aligned_pct"],
                "early_frac": f"{early['aligned']}/{early['substantive_comparisons_e']}",
                "late_label": f"2022-25 (n={late['substantive_comparisons_e']})",
                "late_pct": late["aligned_pct"],
                "late_frac": f"{late['aligned']}/{late['substantive_comparisons_e']}",
                "delta": f"{late['aligned_pct'] - early['aligned_pct']:+.1f} pp",
                "direction": "up",
            },
            {
                "title": "Public CMDE review visibility",
                "subtitle": "Clinical-scope Cat. 21",
                "early_label": f"2020 (n={y2020['clinical_scope']})",
                "early_pct": pct(y2020["cmde_reviewed"], y2020["clinical_scope"]),
                "early_frac": f"{y2020['cmde_reviewed']}/{y2020['clinical_scope']}",
                "late_label": f"2021-25 (n={y_rest_tot})",
                "late_pct": pct(y_rest_cmde, y_rest_tot),
                "late_frac": f"{y_rest_cmde}/{y_rest_tot}",
                "delta": f"{pct(y_rest_cmde, y_rest_tot) - pct(y2020['cmde_reviewed'], y2020['clinical_scope']):+.1f} pp",
                "direction": "down",
            },
            {
                "title": "Warnings deferred to unrecovered IFU",
                "subtitle": "Incorporated by reference (CMDE reviews)",
                "early_label": f"2020-21 (n={early['reviews_n']})",
                "early_pct": early["manual_only_pct"],
                "early_frac": f"{early['manual_only_n']}/{early['reviews_n']}",
                "late_label": f"2022-25 (n={late['reviews_n']})",
                "late_pct": late["manual_only_pct"],
                "late_frac": f"{late['manual_only_n']}/{late['reviews_n']}",
                "delta": f"{late['manual_only_pct'] - early['manual_only_pct']:+.1f} pp",
                "direction": "warn",
            },
            {
                "title": "Post-market study stated in review",
                "subtitle": "Condition-specific or general (CMDE reviews)",
                "early_label": f"2020-21 (n={early['reviews_n']})",
                "early_pct": early["post_market_stated_pct"],
                "early_frac": f"{early['post_market_stated_n']}/{early['reviews_n']}",
                "late_label": f"2022-25 (n={late['reviews_n']})",
                "late_pct": late["post_market_stated_pct"],
                "late_frac": f"{late['post_market_stated_n']}/{late['reviews_n']}",
                "delta": f"{late['post_market_stated_pct'] - early['post_market_stated_pct']:+.1f} pp",
                "direction": "down",
            },
        ],
        "evidence_kind_matrix": cmde["evidence_kind_matrix"],
        "annual_cat21_series": frame["annual_cat21_series"],
        "cat21_visibility_domains": frame["domain_selection"],
        "cat21_visibility_origin": frame["origin_selection"],
        "cohort_31_matrix": cmde["cohort_31_matrix"],
    }


def compute_all(data_dir: Path) -> dict[str, Any]:
    frame = compute_frame_and_screening(data_dir)
    cmde = compute_cmde_and_sensitivity(data_dir)
    reliability = compute_reliability(data_dir)
    figure_data = build_figure_data(frame, cmde)
    return {
        "frame_and_screening": frame,
        "cmde_primary": cmde,
        "reliability": reliability,
        "figure_data": figure_data,
    }
