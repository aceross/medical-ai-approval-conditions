#!/usr/bin/env python3
"""Validate published derived datasets against controlled vocabularies and invariants.

Pure Python 3 standard library. Can be run standalone or invoked by reproduce_all.py.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA_DIR = ROOT / "data/derived"

ROLES = frozenset({
    "input_preparation",
    "clinical_assistance",
    "output_verification",
    "final_decision",
    "user_competence",
    "other",
    "unclear",
})

CONDITION_SPECIFICITIES = frozenset({
    "generic_qualification_or_positioning",
    "product_specific_task_or_limit",
    "institutional_or_workflow_rule",
})

ACTOR_CATEGORIES = frozenset({
    "operating_clinician",
    "upstream_technical_or_lab_staff",
    "senior_or_downstream_clinician",
    "healthcare_institution",
    "unspecified",
})

STATEMENT_FORCES = frozenset({
    "required",
    "recommended",
    "permitted",
    "descriptive",
    "unclear",
})

RISK_RELIANCES = frozenset({
    "affirmative",
    "interpretive",
    "not_stated",
    "unclear",
})

SOURCE_SCOPES = frozenset({
    "detailed_review",
    "supplementary_scope",
    "research_workflow",
    "issuer_disclosure",
})

EVIDENCE_KINDS = frozenset({
    "assisted_vs_unassisted_reader_trial",
    "prospective_clinical_workflow_trial",
    "standalone_algorithm_clinical_study",
    "subgroup_or_grey_zone_analysis",
    "preclinical_algorithm_or_perturbation",
    "usability_or_training_study",
    "clinical_equivalence_or_literature",
    "risk_or_postmarket_reasoning",
    "none",
})

CORRESPONDENCES = frozenset({
    "direct",
    "partial",
    "different_proposition",
    "insufficient_information",
    "not_assessed",
    "not_applicable",
})

REVIEW_STATUSES = frozenset({
    "issuer_pdf_present",
    "reproduction_or_mirror_present",
    "unrecovered",
})

WARNING_DISCLOSURES = frozenset({
    "enumerated_in_review",
    "summarised_in_risk_prose",
    "incorporated_by_reference_to_ifu",
    "not_applicable_no_review",
})

POST_MARKET_STATUSES = frozenset({
    "yes_condition_specific",
    "yes_general_follow_up",
    "not_stated",
    "not_applicable_no_review",
})

DOCUMENT_ROLES = frozenset({
    "primary_review",
    "primary_scope",
    "supplementary_scope",
    "external_study",
})

EXPECTED_HEADERS = {
    "cohort-35-cases.csv": (
        "case_id", "partition", "coding_stage", "reference", "roster_month",
        "approval_year", "era", "category", "origin", "domain_bucket",
        "applicant", "product", "cmde_review_published", "review_status",
        "review_warning_disclosure", "post_market_study_stated",
        "observed_model", "observed_release", "regulatory_conditions",
        "research_workflow_conditions", "regulatory_comparisons",
    ),
    "cohort-35-conditions.csv": (
        "case_id", "reader_condition_id", "target_function", "document_id",
        "source_location", "original_passage", "working_translation", "role",
        "condition_specificity", "actor_category", "actor", "action", "object",
        "timing_and_conditions", "statement_force", "risk_control_reliance",
        "risk_and_reason", "source_scope", "uncertainty_or_boundary",
        "partition", "coding_stage", "cmde_review_published", "era", "applicant",
    ),
    "cohort-35-evidence.csv": (
        "case_id", "reader_condition_id", "reader_comparison_id",
        "evidence_document_id", "evidence_location", "proposition",
        "evidence_kind", "reported_design", "reported_users", "reported_tasks",
        "reported_outcome", "correspondence", "rationale", "information_limit",
        "partition", "coding_stage", "cmde_review_published", "era", "applicant",
        "is_regulatory_condition", "prespecified_correspondence",
        "external_corroboration",
    ),
    "cohort-35-documents.csv": (
        "document_id", "case_id", "source_id", "document_role",
        "review_number", "url", "access_date",
    ),
    "proposition-agreement-crosswalk.csv": (
        "stage", "case_id", "match_status", "a_condition_id", "b_condition_id",
        "a_role", "b_role", "a_specificity", "b_specificity",
        "a_actor_category", "b_actor_category", "a_statement_force",
        "b_statement_force", "a_risk_reliance", "b_risk_reliance",
        "a_correspondence", "b_correspondence", "a_evidence_kind",
        "b_evidence_kind", "a_passage", "b_passage",
    ),
}


def _read_strict_csv(path: Path, expected_header: tuple[str, ...] | None = None) -> tuple[list[dict[str, str]], list[str]]:
    errors: list[str] = []
    if not path.is_file():
        return [], [f"Missing required file: {path.name}"]
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return [], [f"{path.name}: invalid UTF-8 ({exc})"]
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        header = tuple(reader.fieldnames or ())
        if expected_header is not None and header != expected_header:
            errors.append(f"{path.name}: header mismatch: got {header}")
        rows = list(reader)
    for idx, row in enumerate(rows, 2):
        if None in row:
            errors.append(f"{path.name}:L{idx}: extra columns present")
    _ = text
    return rows, errors


def _check_enum(errors: list[str], filename: str, row_id: str, field: str, value: str, allowed: frozenset[str], *, allow_blank: bool = False) -> None:
    if allow_blank and value == "":
        return
    if value not in allowed:
        errors.append(f"{filename} [{row_id}]: invalid {field}={value!r}")


def validate_dataset(data_dir: Path = DEFAULT_DATA_DIR) -> list[str]:
    """Return a list of validation error strings (empty if all checks pass)."""
    errors: list[str] = []

    cases, e = _read_strict_csv(data_dir / "cohort-35-cases.csv", EXPECTED_HEADERS["cohort-35-cases.csv"])
    errors.extend(e)
    conds, e = _read_strict_csv(data_dir / "cohort-35-conditions.csv", EXPECTED_HEADERS["cohort-35-conditions.csv"])
    errors.extend(e)
    evids, e = _read_strict_csv(data_dir / "cohort-35-evidence.csv", EXPECTED_HEADERS["cohort-35-evidence.csv"])
    errors.extend(e)
    docs, e = _read_strict_csv(data_dir / "cohort-35-documents.csv", EXPECTED_HEADERS["cohort-35-documents.csv"])
    errors.extend(e)
    cw, e = _read_strict_csv(data_dir / "proposition-agreement-crosswalk.csv", EXPECTED_HEADERS["proposition-agreement-crosswalk.csv"])
    errors.extend(e)

    if errors:
        return errors

    manifest_source_ids: set[str] | None = None
    manifest_path = data_dir.parent / "source-manifest.csv"
    if manifest_path.is_file():
        m_rows, m_err = _read_strict_csv(manifest_path)
        errors.extend(m_err)
        if not m_err:
            manifest_source_ids = {r["source_id"] for r in m_rows}

    case_ids: set[str] = set()
    for r in cases:
        cid = r["case_id"]
        if cid in case_ids:
            errors.append(f"cohort-35-cases.csv: duplicate case_id {cid}")
        case_ids.add(cid)
        _check_enum(errors, "cohort-35-cases.csv", cid, "cmde_review_published", r["cmde_review_published"], frozenset({"True", "False"}))
        _check_enum(errors, "cohort-35-cases.csv", cid, "review_status", r["review_status"], REVIEW_STATUSES)
        _check_enum(errors, "cohort-35-cases.csv", cid, "review_warning_disclosure", r["review_warning_disclosure"], WARNING_DISCLOSURES)
        _check_enum(errors, "cohort-35-cases.csv", cid, "post_market_study_stated", r["post_market_study_stated"], POST_MARKET_STATUSES)

    doc_map: dict[str, dict[str, str]] = {}
    for r in docs:
        did = r["document_id"]
        if did in doc_map:
            errors.append(f"cohort-35-documents.csv: duplicate document_id {did}")
        doc_map[did] = r
        if r["case_id"] not in case_ids:
            errors.append(f"cohort-35-documents.csv [{did}]: unknown case_id {r['case_id']!r}")
        _check_enum(errors, "cohort-35-documents.csv", did, "document_role", r["document_role"], DOCUMENT_ROLES)
        if manifest_source_ids is not None and r["source_id"] not in manifest_source_ids:
            errors.append(f"cohort-35-documents.csv [{did}]: unknown source_id {r['source_id']!r}")

    cond_map: dict[str, dict[str, str]] = {}
    for r in conds:
        rid = r["reader_condition_id"]
        if rid in cond_map:
            errors.append(f"cohort-35-conditions.csv: duplicate reader_condition_id {rid}")
        cond_map[rid] = r
        if r["case_id"] not in case_ids:
            errors.append(f"cohort-35-conditions.csv [{rid}]: unknown case_id {r['case_id']!r}")
        if r["document_id"] not in doc_map:
            errors.append(f"cohort-35-conditions.csv [{rid}]: unknown document_id {r['document_id']!r}")
        _check_enum(errors, "cohort-35-conditions.csv", rid, "role", r["role"], ROLES)
        _check_enum(errors, "cohort-35-conditions.csv", rid, "condition_specificity", r["condition_specificity"], CONDITION_SPECIFICITIES)
        _check_enum(errors, "cohort-35-conditions.csv", rid, "actor_category", r["actor_category"], ACTOR_CATEGORIES)
        _check_enum(errors, "cohort-35-conditions.csv", rid, "statement_force", r["statement_force"], STATEMENT_FORCES)
        _check_enum(errors, "cohort-35-conditions.csv", rid, "risk_control_reliance", r["risk_control_reliance"], RISK_RELIANCES)
        _check_enum(errors, "cohort-35-conditions.csv", rid, "source_scope", r["source_scope"], SOURCE_SCOPES)
        _check_enum(errors, "cohort-35-conditions.csv", rid, "cmde_review_published", r["cmde_review_published"], frozenset({"True", "False"}))

    evid_ids: set[str] = set()
    for r in evids:
        eid = r["reader_comparison_id"]
        if eid in evid_ids:
            errors.append(f"cohort-35-evidence.csv: duplicate reader_comparison_id {eid}")
        evid_ids.add(eid)
        if r["case_id"] not in case_ids:
            errors.append(f"cohort-35-evidence.csv [{eid}]: unknown case_id {r['case_id']!r}")
        if r["reader_condition_id"] not in cond_map:
            errors.append(f"cohort-35-evidence.csv [{eid}]: orphan reader_condition_id {r['reader_condition_id']!r}")
        edid = r["evidence_document_id"]
        if edid:
            if edid not in doc_map:
                errors.append(f"cohort-35-evidence.csv [{eid}]: unknown evidence_document_id {edid!r}")
        elif r["correspondence"] not in ("not_applicable", "not_assessed"):
            errors.append(f"cohort-35-evidence.csv [{eid}]: blank evidence_document_id only allowed for not_applicable or not_assessed")
        _check_enum(errors, "cohort-35-evidence.csv", eid, "evidence_kind", r["evidence_kind"], EVIDENCE_KINDS)
        _check_enum(errors, "cohort-35-evidence.csv", eid, "correspondence", r["correspondence"], CORRESPONDENCES)
        _check_enum(errors, "cohort-35-evidence.csv", eid, "prespecified_correspondence", r["prespecified_correspondence"], CORRESPONDENCES)
        _check_enum(errors, "cohort-35-evidence.csv", eid, "cmde_review_published", r["cmde_review_published"], frozenset({"True", "False"}))
        if r["correspondence"] == "not_applicable" and r["evidence_kind"] != "none":
            errors.append(f"cohort-35-evidence.csv [{eid}]: not_applicable must have evidence_kind='none'")
        if r["correspondence"] != "not_applicable" and r["evidence_kind"] == "none":
            if not (r["cmde_review_published"] == "False" and r["correspondence"] == "not_assessed"):
                errors.append(f"cohort-35-evidence.csv [{eid}]: substantive comparison cannot have evidence_kind='none'")
        if not r["rationale"].strip():
            errors.append(f"cohort-35-evidence.csv [{eid}]: blank rationale")

    for idx, r in enumerate(cw, 2):
        _check_enum(errors, "proposition-agreement-crosswalk.csv", f"L{idx}", "stage", r["stage"], frozenset({"stage1", "stage2", "stage3"}))
        _check_enum(errors, "proposition-agreement-crosswalk.csv", f"L{idx}", "match_status", r["match_status"], frozenset({"matched", "a_only", "b_only", "b_only_research_workflow"}))
        for prefix in ("a", "b"):
            _check_enum(errors, "proposition-agreement-crosswalk.csv", f"L{idx}", f"{prefix}_role", r[f"{prefix}_role"], ROLES, allow_blank=True)
            _check_enum(errors, "proposition-agreement-crosswalk.csv", f"L{idx}", f"{prefix}_specificity", r[f"{prefix}_specificity"], CONDITION_SPECIFICITIES, allow_blank=True)
            _check_enum(errors, "proposition-agreement-crosswalk.csv", f"L{idx}", f"{prefix}_actor_category", r[f"{prefix}_actor_category"], ACTOR_CATEGORIES, allow_blank=True)
            _check_enum(errors, "proposition-agreement-crosswalk.csv", f"L{idx}", f"{prefix}_statement_force", r[f"{prefix}_statement_force"], STATEMENT_FORCES, allow_blank=True)
            _check_enum(errors, "proposition-agreement-crosswalk.csv", f"L{idx}", f"{prefix}_risk_reliance", r[f"{prefix}_risk_reliance"], RISK_RELIANCES, allow_blank=True)
            _check_enum(errors, "proposition-agreement-crosswalk.csv", f"L{idx}", f"{prefix}_correspondence", r[f"{prefix}_correspondence"], CORRESPONDENCES, allow_blank=True)

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    args = parser.parse_args(argv)
    errors = validate_dataset(args.data_dir)
    if errors:
        print(json.dumps({"valid": False, "error_count": len(errors), "errors": errors}, indent=2))
        return 1
    print(json.dumps({"valid": True, "error_count": 0, "data_dir": str(args.data_dir)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
