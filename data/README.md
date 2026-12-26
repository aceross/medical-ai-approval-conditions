# Derived Data and Source Manifest

This directory contains clean derived analytical datasets and a bibliographic manifest of primary sources. Raw bulk Unique Device Identification (UDI) XML packages and downloaded third-party PDFs/DOCXs are not stored here; canonical URLs appear in `source-manifest.csv`.

## Files

| Path | Rows (excl. header) | Primary key | Contents |
| :--- | ---: | :--- | :--- |
| `source-manifest.csv` | 240 | `source_id` | Bibliographic metadata (`source_id`, `title`, `authors_or_institution`, `date`, `source_type`, `legal_or_publication_status`, `url`, `secondary_url`). |
| `derived/cohort-35-cases.csv` | 35 | `case_id` | Case metadata, `cmde_review_published`, warning-disclosure mode, post-market study status, and clause/comparison counts. |
| `derived/cohort-35-conditions.csv` | 160 | `reader_condition_id` | 146 pure-CMDE approval-condition clauses (`cmde_review_published=True`, `source_scope=detailed_review`), 1 Shanghai notice clause (`R14`), 5 study-workflow clauses (`R04`), and 8 scope-only clauses (`H08`, `H10`, `P03`, `P14`). |
| `derived/cohort-35-evidence.csv` | 184 | `reader_comparison_id` | Condition-to-evidence comparisons (161 pure-CMDE excluding external documents `DOC027`, `DOC030`–`DOC033`: 134 substantive + 27 `not_applicable`), plus `prespecified_correspondence` preserving the 147-clause / 150-comparison sensitivity baseline. |
| `derived/cohort-35-documents.csv` | 40 | `document_id` | Document-level crosswalk linking packet document tokens (`DOC001`–`DOC215`) to `case_id`, `source_id` in `source-manifest.csv`, and `document_role`. |
| `derived/category-21-screening-210.csv` | 210 | `reference` | Class III Category 21 standalone-software census (191 clinical-scope, 19 excluded) with domain bucket, UDI linkage flag, and final screening status. |
| `derived/zhang-yan-154-crosswalk.csv` | 154 | `row_num` | Certificate-level reconciliation against Zhang & Yan (2026, *JMIR Med Inform* e85538, Multimedia Appendix 2). |
| `derived/case-agreement-33.csv` | 33 | `(stage, case_id)` | Anonymized dual-reader (`a_*` vs `b_*`) case-level enumerations across Stages 1 (*n* = 15), 2 (*n* = 12), and 3 (*n* = 6). |
| `derived/proposition-agreement-crosswalk.csv` | 179 (100 matched) | `(stage, case_id, a_condition_id, b_condition_id)` | Anonymized dual-reader proposition rows across Stage 1 (60 matched), Stage 2 (17 matched), and Stage 3 (23 matched). |
| `derived/frame-annual-reconciliation.csv` | 6 | `year` | Annual reconciliation of NMPA initial registrations (2020–2025) to 13,497 unique Class III certificates. |
| `derived/frame-monthly-coverage-72.csv` | 72 | `month` | Month-by-month audit of all 72 NMPA initial-approval rosters (Jan 2020 – Dec 2025) with SHA-256 digests and attachment URLs. |
| `derived/frame-and-udi-summary.json` | JSON object | — | Aggregate counts produced externally over the 11,881,832-row dual-release UDI XML releases (Feb and Nov 2026), 1,340-item hardware screen, inspectability audit (0/35 manuals/annexes recovered), and pre-reconciliation reader substantiation counts. |

## Controlled Vocabularies

- **`role` (*K* = 5):** `input_preparation`, `clinical_assistance`, `output_verification`, `final_decision`, `user_competence`.
- **`condition_specificity` (*K* = 3):** `generic_qualification_or_positioning`, `product_specific_task_or_limit`, `institutional_or_workflow_rule`.
- **`actor_category` (*K* = 4):** `operating_clinician`, `upstream_technical_or_lab_staff`, `senior_or_downstream_clinician`, `healthcare_institution`.
- **`statement_force` (*K* = 3):** `required`, `descriptive`, `permitted` (validator also accepts `recommended`, `unclear`).
- **`risk_control_reliance` (*K* = 3):** `affirmative`, `interpretive`, `not_stated` (validator also accepts `unclear`).
- **`correspondence` (*K* = 6):** `direct`, `partial`, `different_proposition`, `insufficient_information`, `not_assessed`, `not_applicable` (three-way collapse: `{direct, partial}` → `aligned`, `{not_applicable}` → `not_applicable`, others → `unaligned`).
- **`review_warning_disclosure` (*K* = 4):** `enumerated_in_review`, `summarised_in_risk_prose`, `incorporated_by_reference_to_ifu`, `not_applicable_no_review`.
- **`post_market_study_stated`:** `yes_condition_specific`, `yes_general_follow_up`, `not_stated`, `not_applicable_no_review`.
