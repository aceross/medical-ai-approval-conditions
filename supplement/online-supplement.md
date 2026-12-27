---
title: "Online Supplementary Material: Regulatory Frame, Inspectability Audit, Selection Comparison, and Coding Schema"
subtitle: "Accompanying Testing Clinical Assistance, Mandating Human Oversight: Approval Conditions and Liability in High-Risk Medical AI"
lang: en-US
---

## Scope Note and Release Boundary

This document sets out the methodological, documentary, validation, and attribution architecture supporting Sections II to VII of the main manuscript. Every proportion, sensitivity bound, and attribution entry reproduces verified primary-source extracts and deterministic post-review reconciliations, while preserving the prespecified 147-clause and 150-comparison dataset and the 146-clause sub-sentence colonoscopy split explicitly in Panel 5C. Three-stage dual-reader evaluation spans independent pre-calibration Stage 1 (15 cases) and blinded Stage 2 (12 cases), followed by a post-calibration Stage 3 agreement check (six stratified CMDE-reviewed cases), covering 33 dual-coded cases and 25 of 31 official CMDE reviews. Primary clause coding spans all 31 official CMDE PDFs (142 clauses, 115 assessable, 130 substantive comparisons), with external corroboration isolated in a dedicated column and contextual notice and study-protocol records reported separately in Panel 5C.

---

## Online Supplementary Table 1. Seventy-Two-Month Regulatory Frame and Monthly-to-Annual Reconciliation (2020–2025)

### Panel 1A. Four-Level Nested Denominator Funnel and Document Reconciliation

| Frame layer / source stream | Coverage window | Observed count | Reconciliation and denominator notes |
| :---------- | :-------- | :-------- | :---------------- |
| Monthly NMPA initial approval notices | 72 monthly attachments (1 Jan 2020 – 31 Dec 2025) | 15,275 reconciled notice entries (15,279 initial-capture headers; 15,280 parsed rows) | Matches the 15,275 six-year initial-registration total across NMPA's 2020–2025 annual reports after reconciling the revised 171-row May 2023 roster (Panel 1B) |
| Distinct deduplicated initial keys | 2020–2025 monthly notices | 15,270 distinct keys | Eliminates duplicate publication artifacts across monthly rosters without conflating certificate variants or UDI packaging rows |
| Denominator 1: Class III initial approvals | 2020–2025 (*Guóxiè Zhùzhǔn*, 国械注准, domestic + *Guóxiè Zhùjìn*, 国械注进, imported Class III) | 13,497 certificates | Separates 13,497 Class III initial medical-device approvals from 1,773 Class II imported / Hong Kong-Macao-Taiwan / change notices (13,497 + 1,773 = 15,270) |
| Denominator 2: Category 21 software census | All Class III standalone software (21) | 210 certificates | Exhaustive item-by-item census of every 321 classification code in the 13,497 frame (20 non-image/ECG exclusions; 190 clinical-scope items) |
| Hardware periphery: Non-Category 21 active hardware & Cat. 22 check | Innovative-list cross-check + bounded hardware screen | 1,340 peripheral entries (+1 Cat. 22 inclusion) | Comprises 1,323 routine active hardware items plus 17 priority-flagged hardware leads (0 additional inclusions; 0 unassessed innovative leads), alongside 1 Category 22 inclusion (20253221692) captured via innovative-device lists |
| Denominator 3: Corroborated clinical image-AI cohort | 2020–2025 (34 Cat. 21 + 1 Cat. 22) | 35 approvals (25 registrants) | Five registrants hold 6, 3, 2, 2, 2 approvals each; twenty registrants hold single approvals |
| Denominator 4: Published CMDE technical reviews | Public CMDE reports | 31 official CMDE PDFs | Remainder 4 cohort entries enter on verified approval scope alone; compared against 9 anonymized AI device examples in the finalized 9 November 2026 CFDI *Inspection Points* (posted 10 November 2026, Annex) |

### Panel 1B. Logged Monthly Sequence and Arithmetic Anomalies Reconciled Prior to Category 21 and Hardware Screening

| Monthly roster | Recorded anomaly | Verification outcome |
| :------ | :------------ | :------------------------- |
| May 2021 | Notice-header vs row-list discrepancy | Reconciled directly against attached product table and annual Class III totals without omission |
| February 2022 | Sequence / line-numbering irregularity | Resolved via unique registration-certificate key deduplication across Class III and Class II filings |
| August 2022 | Attachment parsing and count offset | Cross-checked against official monthly index and certificate serial identifiers |
| September 2022 | Monthly notice vs parsed row discrepancy | Audited row-by-row to confirm zero omitted Category 21 certificates |
| May 2023 | Initial vs revised roster count (175 to 171) | Row-by-row comparison against the revised 171-row official roster (2023 No. 78: 126 domestic Class III, 27 imported Class III, 18 imported Class II) confirms all 171 certificates match in exact sequence with zero substitutions, removing solely 2 March Class III duplicates and 2 June Class II reagent overlaps |

### Panel 1C. Annual Initial Class III Registration Reconciliation (2020–25)

| Approval year | Annual report central initial (Class III+II) | Monthly notice Class III+II rows | Excluded Class II & dup. rows | Unique initial Class III certificates | Reconciliation status |
| :----- | :------ | :------- | :-------- | :------- | :----------- |
| 2020 | 1,572 | 1,572 | 306 (304 Class II + 2 dup.) | 1,266 | Reconciled |
| 2021 | 1,710 | 1,710 | 281 (281 Class II + 0 dup.) | 1,429 | Reconciled |
| 2022 | 2,500 | 2,501 | 313 (309 Class II + 4 dup.) | 2,188 | +1 monthly row variance resolved |
| 2023 | 2,728 | 2,732 | 304 (300 Class II + 4 dup.) | 2,428 | +4 monthly notice difference (2023 No. 78 audited) |
| 2024 | 3,363 | 3,363 | 309 (309 Class II + 0 dup.) | 3,054 | Reconciled |
| 2025 | 3,402 | 3,402 | 270 (270 Class II + 0 dup.) | 3,132 | Reconciled |
| **Total (2020–25)** | **15,275** | **15,280** | **1,783** (1,773 distinct Class II + 10 dup. rows) | **13,497** | **100% census reconciliation (15,270 distinct keys)** |

---

## Online Supplementary Table 2. Dual-Release UDI Database Audit and 0/35 Public-Domain Inspectability Audit

### Panel 2A. Cross-Validation Against Full NMPA Unique Device Identification (UDI) Releases (11,881,832 Rows)

| UDI verification pass | Package scale & date | Class III linkage (n = 13,497) | Key structural findings |
| :-------- | :--------- | :---------- | :----------------- |
| February 2026 UDI full extract | 1,096 XML parts; 5,479,464 product records (declared 5 Feb. 2026) | 11,828 matched (87.63%); 1,776 (13.16%) Rule 1 approval-month match; 1,296 (9.60%) Rule 2 match | Confirms registration-to-UDI publication lag across all 13,497 keys (corrected regex extraction across all keys, not only keyword-flagged rows) |
| November 2026 UDI full extract | 1,281 XML parts; 6,402,368 product records (declared 1 Nov. 2026) | 12,060 exact / 12,314 normalized; 1,779 (13.18%) Rule 1; 1,182 (8.76%) Rule 2 | Confirms version-format normalization is essential when joining registration certificate numbers across XML exports |
| Dual-release union check | 2,377 XML parts; 11,881,832 total rows | 12,319 (91.27%) any-date matched; 1,779 (13.18%) Rule 1; 1,298 (9.62%) Rule 2 | Breakdown of 13,497 = 210 Cat. 21 + 1,323 hardware + 11,964 remaining: Rule 1 = 42 (20.00%) + 216 (16.33%) + 1,521 (12.71%); Rule 2 = 39 (18.57%) + 185 (13.98%) + 1,074 (8.98%); 82 off-roster Class III items yield 0 overlooked image-AI approvals |
| Category 21 software UDI match | 210 Class III Category 21 certificates | 195 UDI-linked (92.86%); 15 UDI-absent (7.14%) | 42 Rule 1 / 39 Rule 2 approval-month matches; 7 linked records listed only installation discs in `<cpms>` product-description text without describing AI functionality |
| Active imaging hardware UDI match | 1,323 active hardware certificates | 1,207 UDI-linked (91.23%); 116 UDI-absent (8.77%) | 216 Rule 1 / 185 Rule 2 approval-month matches; 64 multi-certificate records; all 49 national and 13 Guangdong provincial innovative entries verified |

### Panel 2B. Public-Domain Inspectability Audit Across 35 Included Approvals

| Public channel audited | Scope examined | Operative texts recovered | Legal and governance implication |
| :-------- | :---------- | :----------- | :--------------- |
| NMPA & CMDE public portals | Notice attachments, CMDE review portal, and official archive pages | 0 / 35 issued registration certificates; 0 / 35 issued Chinese instructions for use; 0 / 35 technical annexes | Published CMDE reviews (31 official issuer PDFs) summarize evaluation logic and selective risks, whereas full operative manuals are not published online |
| UDI external-link XML fields | All 11,881,832 UDI records across Feb and Nov 2026 packages | 7 non-trivial external URLs; 0 usable software or AI instructions for use | Statutory UDI repositories verify commercial device packaging rather than approval conditions |
| Corporate websites & client portals | Manufacturer product pages, investor prospectuses, software portals | Scope specs and marketing summaries only (0 full initial instructions for use) | Public disclosures corroborate indications and pathways but cannot replace approved warning texts |
| 2026 hospital public tenders | Inspected provincial/municipal hospital procurement announcements | Hardware bundle pricing and commercial parameters (0 full initial instructions for use) | Hospital tender notices specify commercial procurement parameters without reproducing approved Chinese contraindications for pre-tender market screening |
| November 2026 CFDI Inspection Points | Final 9 Nov. 2026 CFDI *Inspection Points* (posted 10 Nov. 2026, Annex pp. 34–40) | 9 anonymized AI device examples (0 named instructions for use) | Author comparison indicating that CMDE § I summaries parallel the Annex's scope-and-module structure |

---

## Online Supplementary Table 3. Class III Screening Ledger, Category 21 Observable Selection Comparison, and Hardware Periphery

### Panel 3A. Hierarchical Screening Disposition Across 210 Category 21 Registrations and Adjacent Image-AI Stratum

| Screening stratum | Count | Inclusion / exclusion rule | Breakdown and key excluded anchors |
| :---------- | :--- | :------------ | :------------------ |
| Category 21 corroborated inclusions | 34 | Clinical image-AI (standalone 321 software) corroborated by CMDE review or official release | Enters 35-approval cohort (30 Category 21 CMDE reviews + 4 scope-only; 20213210270 unanimously downgraded during blinded Stage 2 validation to uncertain initial machine-learning scope) |
| Category 21 unincluded clinical scope | 156 | Remaining clinical-scope imaging, planning, FFR, and post-processing software unincluded under initial-approval rules | 82 undated/post-approval AI leads + 74 unresolved packages; 155 certificates lack public CMDE reviews + 1 reviewed coronary CT-QFR record (20233210450, CQZ2200284) did not establish initial machine learning |
| Category 21 out-of-scope exclusions | 20 | Definitively outside diagnostic or procedural clinical image-AI | 12 non-image/non-learning (7 genetics/IVD, 3 dosing/pump/cognitive therapy, 1 urea clearance 20233210219, 1 non-learning pixel-intensity radiotherapy planning 20233210665) + 8 ECG waveform/signal products (incl. 20223210631, titled 心电信号分析软件 on the official NMPA roster despite multi-certificate UDI cross-contamination) |
| Adjacent Category 22 inclusion | 1 | Automated blood-cell morphology clinical-laboratory analyzer (Category 22 / 322) with embedded deep-learning microscopy software | 20253221692 (MC-100i) corroborated via innovative-device cross-checks alongside bounded 1,340-item hardware screen (0 additional corroborated approvals), bringing the corroborated cohort to 35 |

### Panel 3B. Observable Category 21 Selection Comparison: Corroborated Inclusions (34) vs Remaining Clinical Scope (156)

| Observable covariate | Corroborated cohort (34: 30 CMDE + 4 scope-only) | Remaining clinical scope (156: 1 CMDE + 155 unreviewed) | Total clinical-scope Category 21 (190) | Corroborated share (published CMDE review rate) | Structural implication |
| :--------- | :------- | :------- | :---- | :-------- | :------------ |
| Era: 2020 initial approvals | 6 (5 CMDE + 1 scope-only) | 6 | 12 | 50.0% (41.7% CMDE: 5/12) | Early pioneering and innovative clearances triggered comparatively frequent CMDE disclosure (P14 imported scope-only) |
| Era: 2021–2025 initial approvals | 28 (25 CMDE + 3 scope-only) | 150 (incl. *CtaPlus* CMDE) | 178 | 15.7% (14.6% all CMDE: 26/178; 14.0% AI: 25/178; 2021: 1/25 [4.0%]) | Disclosure contracted markedly across post-2021 unreviewed volume expansion (pathway not stated in public record) |
| Domain: diagnostic & triage CAD | 31 (28 CMDE + 3 scope-only) | 88 | 119 | 26.1% (23.5% CMDE: 28/119) | Public documentation skews heavily toward high-profile thoracic, stroke, and fundus CAD |
| Domain: vascular fractional flow (FFR) | 1 (1 CMDE) | 14 (incl. *CtaPlus* CMDE) | 15 | 6.7% (13.3% all CMDE: 2/15; 6.7% AI: 1/15) | Lower public visibility across computational physiology tools (20213210270 moved to unincluded scope-unresolved) |
| Domain: radiotherapy auto-contouring | 1 (1 CMDE) | 17 | 18 | 5.6% (5.6% CMDE: 1/18) | Nearly invisible publicly despite direct therapeutic organ-boundary impact |
| Domain: surgical planning | 1 (0 CMDE; 1 scope-only) | 17 | 18 | 5.6% (0.0% CMDE: 0/18) | Zero published CMDE reviews across all 18 surgical-planning packages (H08 corroborated via Beijing MPA notice) |
| Domain: radiotherapy management | 0 | 14 | 14 | 0.0% (0.0% CMDE: 0/14) | Zero clinical image-AI public review coverage (non-learning radiotherapy planning uTPS 20233210665 excluded in Panel 3A) |
| Domain: general image post-processing | 0 | 6 | 6 | 0.0% (0.0% CMDE: 0/6) | Domain counts sum exactly to 190 (119 + 15 + 18 + 18 + 14 + 6 = 190); 20223210631 moved to ECG exclusions in Panel 3A |
| Origin: domestic registrations (*Guóxiè Zhùzhǔn*, 国械注准) | 33 (30 CMDE + 3 scope-only) | 145 (incl. *CtaPlus* CMDE) | 178 | 18.5% (17.4% all CMDE: 31/178; 16.9% AI: 30/178) | All 30 Category 21 AI CMDE PDFs are domestic approvals |
| Origin: imported registrations (*Guóxiè Zhùjìn*, 国械注进) | 1 (0 CMDE; 1 scope-only) | 11 | 12 | 8.3% (0.0% CMDE: 0/12) | Imported share is 1/34 (2.9%, 0 CMDE PDFs) vs 11/156 (7.1%) |

### Panel 3C. Class III Non-Category 21 Active Hardware Screening Periphery (1,340 Peripheral Records; 0 Innovative Leads Unassessed)

| Hardware screening stratum | Total screened | Disposition breakdown | Documented verification outcome |
| :-------- | :---- | :------------------- | :------------- |
| Priority-flagged hardware | 17 | 1 bone-age AI lead (20243060357); 2 OmniECG AI; 2 multi-cert bundles (20213061046, 20213160291); 12 non-image exclusions (incl. aluminum [*lǚ*, 铝] OCR false positive for 'AI') | 0 unassessed; zero missed standalone clinical image-AI review reports added to the reviewed cohort |
| Routine active hardware | 1,323 | 365 verified non-image/non-AI outside scope (incl. non-AI microwave ablation robot 20243011651 / CQZ2301283); 8 registrant/UDI AI-claimed; 100 unresolved without public AI proof (0 innovative leads unassessed); 850 negative-trigger routine active hardware items retained unassessed | Establishes bounded saturation of Category 21 + 1 Category 22 capture (20253221692) against the 1,340-record hardware periphery |

### Panel 3D. Certificate-Level Crosswalk Against Zhang & Yan (2026, *JMIR Med Inform* e85538, Multimedia Appendix 2, n = 154)

| Zhang & Yan stratum | Count | Reconciliation against 2020–25 Class III census |
| :------------ | :--- | :---------------------------- |
| Provincial Class II registrations | 31 | Outside national Class III boundary (Beijing 6, Shanghai 10, Guangdong 3, Yunnan 3, Fujian 2, others 7) |
| Matched to our 35-approval Class III cohort | 29 | Core overlap (missing 5 July–Nov. 2025 cohort approvals approved after their June 2025 search cutoff and 1 2020 import HABMCMCN0003) |
| Unreviewed Category 21 imaging items | 83 | Included in our 190 clinical-scope Category 21 frame; no published CMDE review (pathway not stated / unresolved) |
| *CtaPlus* (20233210450, CQZ2200284) | 1 | Reviewed Category 21 item excluded from cohort (initial machine learning not established in CMDE review) |
| Electrocardiography (ECG) devices | 9 | Non-imaging exclusions: 7 Category 21 ECG software + 2 Category 07 Class III electrocardiographs (20203070658, 20213070059) |
| Transcription mismatch | 1 | Printed 20223210998 corresponds to Siemens Shanghai 20223211098 (Thoracic Spine CT, 16 Aug. 2022, in Cat. 21 unreviewed) |
| **Total Zhang & Yan rows reconciled** | **154** | **100.0% certificate-level accounting** |

---

## Online Supplementary Table 4. Protocol-Locked Measurement Manual, Controlled Vocabularies, Validator Invariants, and 142-Clause Distribution

### Panel 4A. Case-Level Review Schema (18 Columns) and Enumerated Document-Status Vocabularies

| Case field | Allowed enumerated values or format | Analytical role in Sections III–VII |
| :---------- | :----------------- | :------------------ |
| `case_id`, `source_checked`, `reference_and_applicant_match` | Unique case token; source pointer; match verification flag | Enforces cohort and CMDE-review attribution parity |
| `observed_model`, `observed_release`, `release_locator`, `initial_release_link_judgement` | Text / structured release verification | Distinguishes initial approval versions from later UDI/marketing declarations |
| `review_status` | `issuer_pdf_present`, `reproduction_or_mirror_present`, unrecovered | Tracks CMDE-review documentary provenance |
| `certificate_status` | `issued_certificate_present`, `secondary_or_issuer_disclosure_only`, unrecovered | Separates primary issued certificates from registry mirrors |
| `annex_status` | `technical_annex_present`, `summary_in_review_only`, unrecovered | Tracks 0/35 product technical requirements (*chǎnpǐn jìshù yāoqiú*, 产品技术要求) inspectability ceiling |
| `instructions_status` | `initial_chinese_instructions_present`, `other_market_or_later_manual_only`, `quoted_excerpts_only`, unrecovered | Tracks 0/35 online availability of issued Chinese instructions for use |
| `review_warning_disclosure` | `enumerated_in_review`, `summarised_in_risk_prose`, `incorporated_by_reference_to_ifu`, `not_applicable_no_review` | Measures post-2021 summary compression of warnings into unpublicized instructions for use |
| `post_market_study_stated` | `yes_condition_specific`, `yes_general_follow_up`, `not_stated`, `not_applicable_no_review` | Tests whether pre-market gaps trigger targeted post-market studies |
| `eligibility_judgement`, `uncertain_eligibility_elements` | `supported`, `uncertain`, `excluded`; optional: `input`, `software_action`, `clinical_output_use`, `learning_method`, `registrant_or_event_link` | Structures Stage 1 and Stage 2 inclusion adjudication |
| `prior_exposure`, `extractable_conditions_present`, `rationale_or_discrepancy` | `none`, `metadata_only`, `prior_summary_read`, `prior_coding_development`; `yes`, `no_eligible_case_silent`, `not_extracted_ineligible_or_uncertain`; free text | Preserves blinding audit trail and mandates explicit justification on exclusions/uncertainties |

### Panel 4B. Condition-Level Proposition Vocabularies, Two-Track Risk-Control Distinction, and Evidence Correspondence

| Condition field | Controlled vocabulary | Core operational rules (Rules 1–5) |
| :--------- | :------------------ | :------------------- |
| `role` | `input_preparation`, `clinical_assistance`, `output_verification`, `final_decision`, `user_competence`, `other`, `unclear` | Maps onto the 5 analytical roles in Main Table 3; excludes passive UI/module labels from substantive verification conditions (Rule 1) |
| `condition_specificity` | `generic_qualification_or_positioning`, `product_specific_task_or_limit`, `institutional_or_workflow_rule` | Separates boilerplate practitioner-qualification phrases from specific clinical/hardware boundaries (Order 8 Art. 23 triggers) |
| `actor_category` | `operating_clinician`, `upstream_technical_or_lab_staff`, `senior_or_downstream_clinician`, `healthcare_institution`, unspecified | Identifies statutory addressee inside hospital delivery workflows |
| `statement_force` | `required`, `recommended`, `permitted`, `descriptive`, `unclear` | Distinguishes binding prohibition/mandate from permissive or purely descriptive prose |
| `risk_control_reliance` | `affirmative`, `interpretive`, `not_stated`, `unclear` | **Two-track rule (Rule 2):** codes `affirmative` only where the review links clinical action directly to risk mitigation; avoids over-reading Order 47 Art. 52(5) summary compression |
| `source_scope` | `detailed_review`, `supplementary_scope`, `research_workflow`, `issuer_disclosure` | Separates coded CMDE technical review text from notice/corporate scope descriptions (Rule 5) |
| `evidence_kind` | `assisted_vs_unassisted_reader_trial`, `prospective_clinical_workflow_trial`, `standalone_algorithm_clinical_study`, `subgroup_or_grey_zone_analysis`, `preclinical_algorithm_or_perturbation`, `usability_or_training_study`, `clinical_equivalence_or_literature`, `risk_or_postmarket_reasoning`, `none` | Classifies empirical or technical support claimed inside the dossier |
| `correspondence` | `direct`, `partial`, `different_proposition`, `insufficient_information`, `not_applicable`, `not_assessed` | Evaluates causal proposition match rather than trial existence (Rule 4) |

### Panel 4C. Automated Validation and Pairing Invariants

| Validator invariant | Automated enforcement rule | Methodological guarantee |
| :--------- | :------------------- | :--------------- |
| Strict schema and enum checking | Rejects undeclared columns, missing keys, or unrecognized vocabulary tokens at ingestion | Prevents retrospective schema drift across readers and reconciliations |
| Cross-table eligibility parity | Checks that `supported` + `yes` cases carry $\ge 1$ coded condition row, while `excluded` or silent cases carry none | Eliminates orphan condition coding and unanchored denominator inflation |
| Mandatory rationale checks | Requires non-empty justification whenever `eligibility_judgement` $\ne$ `supported`, `initial_release_link_judgement` flags discrepancy, or `correspondence` is `different_proposition`/`insufficient_information` | Documents negative and uncertain cases symmetrically alongside inclusions |
| Raw pre-reconciliation preservation | Stores Reader A and Reader B returns separately prior to running `reconcile`, emitting exact agreement and disagreement logs | Implements pre-reconciliation transparency: reports raw agreement alongside adjudicated resolution |

### Panel 4D. Full Specificity, Normative Force, Regulated Actor, and Risk-Reliance Distribution (142 Pure-CMDE Clauses)

| Workflow role | Clauses (*c*) | Specificity (Prod. / Gen. / Inst.) | Force (Req. / Desc. / Perm.) | Actor (Clin. / Tech. / Sen. / Hosp.) | Risk reliance (Aff. / Interp. / Unstated) |
| :--------- | :---- | :-------- | :------- | :-------- | :-------- |
| **1. Input preparation** | 29 | 29 / 0 / 0 | 29 / 0 / 0 | 17 / 11 / 0 / 1 | 8 / 20 / 1 |
| **2. Clinical assistance** | 32 | 32 / 0 / 0 | 0 / 32 / 0 | 31 / 1 / 0 / 0 | 2 / 4 / 26 |
| **3. Output verification** | 15 | 13 / 0 / 2 | 11 / 1 / 3 | 12 / 1 / 2 / 0 | 8 / 5 / 2 |
| **4. Final decision** | 32 | 5 / 27 / 0 | 32 / 0 / 0 | 28 / 0 / 4 / 0 | 14 / 11 / 7 |
| **5. User competence** | 34 | 0 / 29 / 5 | 34 / 0 / 0 | 29 / 1 / 0 / 4 | 9 / 11 / 14 |
| **Total** | **142** | **79 / 56 / 7** | **106 / 33 / 3** | **117 / 14 / 6 / 5** | **41 / 51 / 50** |

---

## Online Supplementary Table 5. Pre-Calibration Independent Validation, Post-Calibration Stage 3 Agreement, and Sensitivity Checks

### Panel 5A. Case-Level Inter-Reader Agreement (Reader A vs Reader B; N = 33 Across Stages 1–3)

| Case field | Stage 1 pre-cal. (n = 15) | Stage 2 pre-cal. (n = 12) | Stage 3 calibrated (n = 6) | Combined (N = 33) | Diagnostic note |
| :--------- | :------ | :------ | :------ | :------ | :----------- |
| Binary cohort inclusion (`supported` vs `not_supported`) | 15/15 (100.0%), $\kappa$ undefined (1 obs. class), AC1 $= 1.000$ | 12/12 (100.0%), $\kappa = 1.000$, AC1 $= 1.000$ | 6/6 (100.0%), $\kappa$ undefined (1 obs. class), AC1 $= 1.000$ | 33/33 (100.0%), $\kappa = 1.000$, AC1 $= 1.000$ | Unanimous blinded downgrade of H01 (Guoxie Zhuzhun 20213210270, 国械注准20213210270) to `uncertain` (`learning_method`) |
| Three-way `eligibility_judgement` (`supported` / `uncertain` / `excluded`) | 15/15 (100.0%), $\kappa$ undefined (1 obs. class), AC1 $= 1.000$ | 9/12 (75.0%), $\kappa = 0.600$, AC1 $= 0.644$ | 6/6 (100.0%), $\kappa$ undefined (1 obs. class), AC1 $= 1.000$ | 30/33 (90.9%), $\kappa = 0.711$, AC1 $= 0.892$ | Three Stage 2 hardware/navigation negatives (H02, H03, H05) coded `uncertain` by Reader A vs `excluded` by Reader B |
| `review_status` & `annex_status` & `extractable_conditions_present` | 15/15 (100.0%), $\kappa$ undefined (1 obs. class), AC1 $= 1.000$ | 12/12 (100.0%), $\kappa$ undefined / $1.000$, AC1 $= 1.000$ | 6/6 (100.0%), $\kappa$ undefined (1 obs. class), AC1 $= 1.000$ | 33/33 (100.0%), AC1 $= 1.000$ | Complete agreement on CMDE review presence and unrecovered technical annexes |
| Post-market study status | 12/15 (80.0%), $\kappa = 0.196$, AC1 $= 0.773$ | 11/12 (91.7%), $\kappa = 0.846$, AC1 $= 0.886$ | 6/6 (100.0%), $\kappa = 1.000$, AC1 $= 1.000$ | 29/33 (87.9%), $\kappa = 0.755$, AC1 $= 0.855$ | Four pre-calibration splits (R01, R02, R04, H07); 6/6 agreement on Stage 3 cases (100.0%) |
| Normalized `observed_release` token | 15/15 (100.0%), $\kappa$ undefined (1 obs. class), AC1 $= 1.000$ | 9/12 (75.0%), $\kappa = 0.647$, AC1 $= 0.709$ | 6/6 (100.0%), $\kappa = 1.000$, AC1 $= 1.000$ | 30/33 (90.9%), $\kappa = 0.898$, AC1 $= 0.903$ | Three Stage 2 scope/IPO cases differed on later-catalog/filing versions (H01, H02, H03) |
| Review warning disclosure | 3/15 (20.0%), $\kappa = 0.000$, AC1 $= -0.111$ | 7/12 (58.3%), $\kappa = 0.412$, AC1 $= 0.471$ | 5/6 (83.3%), $\kappa = 0.714$, AC1 $= 0.767$ | 15/33 (45.5%), $\kappa = 0.327$, AC1 $= 0.285$ | Written calibration resolved Reader A's 21/21 included-case `enumerated_in_review` threshold (pre-calibration splits: 17/20 CMDE PDFs [16/19 cohort + H07 *CtaPlus*] and 17/27 overall); sole Stage 3 split on P02 (`incorporated_by_reference_to_ifu` vs `summarised_in_risk_prose`) |

### Panel 5B. Proposition-Level Agreement Across Matched Clauses (100 Matched: 60 Stage 1 + 17 Stage 2 + 23 Stage 3)

| Coded dimension (nominal $K$) | Stage 1 pre-cal. (n = 60) | Stage 2 pre-cal. (n = 17) | Stage 3 calibrated (n = 23) | Threshold calibration & crosswalk note |
| :-------- | :------- | :------- | :------- | :-------------- |
| `role` ($K = 5$) | 53/60 (88.3%), $\kappa = 0.850$, AC1 $= 0.855$ | 16/17 (94.1%), $\kappa = 0.923$, AC1 $= 0.927$ | 21/23 (91.3%), $\kappa = 0.889$, AC1 $= 0.892$ | High structural alignment (pre-matching: Stages 1–2 Reader A 120 vs Reader B 106 regulatory clauses [excluding 5 `research_workflow` rows out of 111 total], yielding 77 matched; Stage 3 Reader A 25 vs Reader B 23, yielding 23 matched) |
| `condition_specificity` ($K = 3$) | 53/60 (88.3%), $\kappa = 0.767$, AC1 $= 0.845$ | 17/17 (100.0%), $\kappa = 1.000$, AC1 $= 1.000$ | 22/23 (95.7%), $\kappa = 0.922$, AC1 $= 0.940$ | Consistent separation of boilerplate positioning from product-specific limits |
| `actor_category` ($K = 4$) | 51/60 (85.0%), $\kappa = 0.521$, AC1 $= 0.833$ | 17/17 (100.0%), $\kappa = 1.000$, AC1 $= 1.000$ | 22/23 (95.7%), $\kappa = 0.858$, AC1 $= 0.952$ | Near-perfect actor attribution post-calibration |
| `statement_force` ($K = 3$) | 49/60 (81.7%), $\kappa = 0.623$, AC1 $= 0.760$ | 16/17 (94.1%), $\kappa = 0.885$, AC1 $= 0.921$ | 23/23 (100.0%), $\kappa = 1.000$, AC1 $= 1.000$ | 100.0% agreement on mandatory vs `descriptive` vs `permitted` clauses in Stage 3 |
| `risk_control_reliance` ($K = 3$) | 17/60 (28.3%), $\kappa = 0.000$, AC1 $= 0.031$ | 0/17 (0.0%), $\kappa = 0.000$, AC1 $= -0.381$ | 17/23 (73.9%), $\kappa = 0.534$, AC1 $= 0.638$ | Calibration lifted $\kappa$ from 0.000 to 0.534 (Reader A moved from 120/120 `affirmative` to 11 `affirmative`, 4 `interpretive`, 10 `not_stated`; binary `affirmative` agreement = 19/23 [82.6%], $\kappa = 0.652$) |
| `correspondence` (3-way collapsed: aligned / unaligned / NA, $K = 3$) | 25/60 (41.7%), $\kappa = 0.158$, AC1 $= 0.198$ | 11/17 (64.7%), $\kappa = 0.440$, AC1 $= 0.507$ | 20/23 (87.0%), $\kappa = 0.803$, AC1 $= 0.806$ | Collapses `{direct, partial}` to `aligned`, `{not_applicable}` to `NA`, and `{different_proposition, insufficient_information, not_assessed}` to `unaligned`. Raw un-reconciled substantiation: Stage 1 A 69/72 (95.8%) vs B 30/89 (33.7%); Stage 2 A 27/27 (100.0%) vs B 7/13 (53.8%); Stage 3 A 6/19 (31.6%) vs B 9/17 (52.9%) (reconciled Stage 3 subset: 6/16 [37.5%] under pure-CMDE quantitative floor) |
| `correspondence` (assessable binary: aligned vs unaligned, $K = 2$) | 21/53 (39.6%), $\kappa = 0.060$, AC1 $= -0.118$ | 7/13 (53.8%), $\kappa = 0.000$, AC1 $= 0.284$ | 14/17 (82.4%), $\kappa = 0.653$, AC1 $= 0.652$ | Restricts to pairs where both readers coded an assessable (non-`not_applicable`) condition; excludes 6 mutual NA pairs in Stage 3 |
| `correspondence` (assessable 3-level: direct / partial / unaligned, $K = 3$) | 4/53 (7.5%), $\kappa = 0.027$, AC1 $= -0.350$ | 0/13 (0.0%), $\kappa = 0.000$, AC1 $= -0.454$ | 10/17 (58.8%), $\kappa = 0.367$, AC1 $= 0.417$ | Separates `direct` from `partial`: all 4 Stage 3 `direct`/`partial` splits occurred in `clinical_assistance` (P01, P04, P05, P12) and all 3 `partial`/`unaligned` splits occurred in P13 |
| `correspondence` (6-level exact, $K = 6$) | 6/60 (10.0%), $\kappa = 0.076$, AC1 $= -0.055$ | 4/17 (23.5%), $\kappa = 0.190$, AC1 $= 0.101$ | 10/23 (43.5%), $\kappa = 0.347$, AC1 $= 0.330$ | 13/23 (56.5%) 6-level splits in Stage 3 (4 `direct`/`partial`, 3 `partial`/`not_assessed` in P13, 6 among unaligned subtypes; zero required `output_verification` mandates appeared in Stage 3) |

*Note:* Unweighted nominal Cohen's $\kappa$ is reported as undefined when only one category is observed in a stage; Gwet's AC1 is computed over fixed nominal category cardinality $K_{\text{nominal}}$ (2, 3, 4, 5, or 6) across all panels. Stages 1 and 2 were coded independently before any calibration; Stage 3 followed written threshold calibration on Stages 1 and 2 and is therefore reported as a post-calibration agreement check rather than an uncalibrated validation.

### Panel 5C. Boundary and Cohort Sensitivity Checks (Primary Pure-CMDE Dataset vs Issuer-Supplemented, 146-Clause Split, Prespecified 147-Clause Baseline, and Leave-One-Out)

| Analytical subset | Approvals (k) | Clauses (c) | Substantive comparisons (e) | Direct + partial | Different proposition | Insufficient information | Not assessed | Not applicable (excluded) |
| :------------------------ | :------- | :------ | :---------- | :---------- | :-------- | :-------- | :-------- | :--------- |
| **Primary pure-CMDE dataset (31 official PDFs)** | **31** | **142** | **130** | **3 + 38 = 41 (31.5%)** | **9 (6.9%)** | **52 (40.0%)** | **28 (21.5%)** | **27 (20 Decis. + 7 Comp.)** |
| Inclusive competence boundary (retain 7 bare-licensure clauses) | 31 | 142 | 137 | 3 + 38 = 41 (29.9%) | 9 (6.6%) | 52 (38.0%) | 35 (25.5%) | 20 (Decis. only) |
| All raw comparisons in denominator (no exclusions) | 31 | 142 | 157 | 3 + 38 = 41 (26.1%) | 9 (5.7%) | 52 (33.1%) | 28 (17.8%) | 27 (counted in denom.) |
| Issuer-supplemented quantitative floor (+ Airdoc HKEX S71) | 31 | 142 | 130 | 3 + 40 = 43 (33.1%) | 9 (6.9%) | 50 (38.5%) | 28 (21.5%) | 27 (20 Decis. + 7 Comp.) |
| Sub-sentence colonoscopy split + qualitative floor (146-clause spec.) | 31 | 146 | 134 | 3 + 45 = 48 (35.8%) | 9 (6.7%) | 49 (36.6%) | 28 (20.9%) | 27 (20 Decis. + 7 Comp.) |
| Prespecified 147-clause baseline (+Shanghai notice clause, 9 external-study rows, & 7 licensure clauses) | 31 | 147 | 150 | 3 + 57 = 60 (40.0%) | 9 (6.0%) | 55 (36.7%) | 26 (17.3%) | 21 |
| Full cohort (31 pure-CMDE + 4 scope-only) | 35 | 150 | 136 | 3 + 38 = 41 (30.1%) | 9 (6.6%) | 54 (39.7%) | 32 (23.5%) | 29 |
| Dual-coded CMDE reviews, Stages 1–3 | 25 | 122 | 116 | 1 + 33 = 34 (29.3%) | 9 (7.8%) | 51 (44.0%) | 22 (19.0%) | 21 |
| Pre-calibration CMDE reviews, Stages 1–2 | 19 | 99 | 100 | 0 + 28 = 28 (28.0%) | 4 (4.0%) | 48 (48.0%) | 20 (20.0%) | 14 |
| Insufficient-info excluded (upper bound) | 31 | 142 | 78 | 3 + 38 = 41 (52.6%) | 9 (11.5%) | 0 | 28 (35.9%) | 27 |
| Insufficient-info treated as match | 31 | 142 | 130 | 3 + 90 = 93 (71.5%) | 9 (6.9%) | 0 | 28 (21.5%) | 27 |
| Leave-out top registrant (United Imaging, *n* = 6) | 25 | 124 | 116 | 3 + 31 = 34 (29.3%) | 9 (7.8%) | 50 (43.1%) | 23 (19.8%) | 22 |
| Non-core roles combined (Roles 1, 3–5) | 31 | 110 | 88 | 0 + 13 = 13 (14.8%) | 9 (10.2%) | 38 (43.2%) | 28 (31.8%) | 27 |
| Operational safeguards (Roles 1, 3, 4) | 31 | 76 | 61 | 0 + 13 = 13 (21.3%) | 1 (1.6%) | 30 (49.2%) | 17 (27.9%) | 20 |
| Strict 3-criterion risk-control reliance (clause level) | 14 | 38 | 31 clauses | 0 + 3 = 3 (9.7%) | — | — | — | 7 |
| Strict 3-criterion risk-control reliance (comparison level) | 14 | 38 | 34 | 0 + 3 = 3 (8.8%) | 5 (14.7%) | 13 (38.2%) | 13 (38.2%) | 7 |

*Note:* All primary manuscript counts use the strict pure-CMDE dataset (142 pure-CMDE clauses, 115 assessable, 130 substantive comparisons). Under the uniform pure-CMDE quantitative floor, primary rows rely strictly on quantitative parameters printed inside the 31 official CMDE PDFs, moving R02-E01, R02-E06 (whose numeric figures derive from Airdoc's HKEX prospectus S71, now isolated in `external_corroboration`), and P01-E02 (zero sample size or numeric estimates in DOC201 p. 6) to *insufficient information*; P02-E02 (*N* = 1,000 in DOC202 p. 6) remains *partial*. Under the coalesced single-sentence colonoscopy rule, four split sub-sentence Role 3 rows (R06-C03, R08-C04, R09-C03, R11-C03) are folded into their complete Role 4 sentences (matching P11-C04 and Reader A's Stage 1 segmentation); the prior 146-clause / 134-comparison specification (48/134 = 35.8%) is preserved above. Under the Role 4 synthesis-dominance rule, the ten compound sentences pairing clinical synthesis with a non-sole-reliance tail (R01–R04, R06, R08–R09, R11, R15, P11) are coded once under their testable synthesis duty, and P13's first clause (*MIAS-3000*) is harmonized to generic qualification (operating clinician). The 21-registrant leave-one-out range is 29.3%–35.3% overall and 13.1%–17.1% non-core, and omitting United Imaging (*n* = 6) yields 34/116 (29.3%) overall and 12/81 (14.8%) non-core. Crediting each of the 115 assessable conditions with its strongest reported study yields 39 aligned conditions (33.9%: 3 direct + 36 partial), including 3 of 22 strict risk-controlling operational-safeguard clauses (13.6%). Across all 31 reviews, 26 align on core assistance (83.9%), 11 on any non-core safeguard (35.5%), and 0 on all non-core safeguards (16, 11, and 3 across the 21 reviews imposing operational safeguards). Excluding all 52 incompletely reported comparisons yields 41/78 (52.6%) aligned overall (28/28 core vs 13/50 [26.0%] non-core); even an extreme dossier upper bound crediting every incompletely reported non-core comparison as substantiated would reach at most 51/88 (58.0%), still with 0.0% direct validation.

---

## Online Supplementary Table 6. Included 35-Approval Attribution Register and Era Sensitivity Matrix

### Panel 6A. Complete 35-Approval Attribution and Coding Register (15 Stage 1 + 6 Stage 2 + 14 Additional Cohort Cases; P01, P02, P04, P05, P12, P13 Dual-Coded in Post-Calibration Stage 3)

| Case | Registration ref | Month | Registrant | Model & release | Review / attribution | Warning disclosure | Post-market study | Reg. conds | Substantive comparisons (direct / partial / diff / insuff / unass) |
| :--- | :---------- | :---- | :----------- | :------------- | :----------- | :--------- | :-------- | :---- | :------------ |
| R01 | 国械注准20203210035 | 2020-01 | 北京昆仑医云科技有限公司 | DEEPVESSEL FFR (1.0) | Issuer PDF (CQZ1900346) | Enumerated | Condition-specific | 7 | 8 (0/0/0/4/4) |
| R02 | 国械注准20203210686 | 2020-08 | 上海鹰瞳医疗科技有限公司 | Airdoc-AIFUNDUS (V1.0) | Issuer PDF (CQZ1900653) | Enumerated | Condition-specific | 10 | 12 (0/0/0/7/5) |
| R03 | 国械注准20203210687 | 2020-08 | 深圳硅基智能科技有限公司 | AIDRscreening (V01) | Issuer PDF (CQZ1900668) | Enumerated | Not stated | 12 | 14 (0/0/0/9/5) |
| R04 | 国械注准20203210920 | 2020-12 | 杭州深睿博联科技有限公司 | MIDS-PNAS (1) | Issuer PDF (CQZ2000139) | Risk prose | General follow-up | 4 *(+5 rw)* | 4 (0/0/0/3/1) |
| R05 | 国械注准20223210309 | 2022-03 | 上海联影智能医疗科技有限公司 | uAI-HematomaCare (R002) | Issuer PDF (CQZ2100676) | Manual only | Not stated | 3 | 2 (0/1/0/0/1) |
| R06 | 国械注准20223210981 | 2022-08 | 成都微识医疗设备有限公司 | EndoScreener (V1) | Issuer PDF (CQZ2100679) | Risk prose | Not stated | 5 | 4 (0/2/0/2/0) |
| R07 | 国械注准20223211140 | 2022-08 | 腾讯医疗健康（深圳）有限公司 | MY-YD-01 (V1) | Issuer PDF (CQZ2100700) | Risk prose | Not stated | 5 | 4 (0/1/0/3/0) |
| R08 | 国械注准20233210629 | 2023-05 | 武汉楚精灵医疗科技有限公司 | EndoAngel (EA PC-LGI; V1.0) | Issuer PDF (CQZ2200536) | Risk prose | Not stated | 6 | 6 (0/2/0/4/0) |
| R09 | 国械注准20233210707 | 2023-06 | 腾讯医疗健康（深圳）有限公司 | MY-CJ-01 (V2) | Issuer PDF (CQZ2200455) | Risk prose | Not stated | 5 | 4 (0/2/0/2/0) |
| R10 | 国械注准20243211932 | 2024-09 | 北京深睿博联科技有限责任公司 | Dr.Wise AI Lung Cancer (1) | Issuer PDF (CQZ2302309) | Manual only | Not stated | 4 | 3 (0/1/1/1/0) |
| R11 | 国械注准20243212606 | 2024-12 | 长沙慧维智能医疗科技有限公司 | EndoVigilant (HW-ES; V1) | Issuer PDF (CQZ2302046) | Risk prose | Not stated | 5 | 4 (0/2/0/2/0) |
| R12 | 国械注准20253210557 | 2025-03 | 脉得智能科技（无锡）有限公司 | ITS-200 (1) | Issuer PDF (CQZ2400633) | Manual only | Not stated | 6 | 5 (0/2/1/2/0) |
| R13 | 国械注准20253211569 | 2025-08 | 上海联影智能医疗科技有限公司 | uAI-ProstateMR (1.0) | Issuer PDF (CQZ2401566) | Manual only | Not stated | 3 | 3 (0/2/0/1/0) |
| R14 | 国械注准20253212197 | 2025-11 | 上海西门子医疗器械有限公司 | AI-Rad Companion Prostate MR (VA11) | Issuer PDF (CQZ2401376) | Manual only | Not stated | 3 | 2 (0/1/0/1/0) |
| R15 | 国械注准20253221692 | 2025-08 | 深圳迈瑞生物医疗电子股份有限公司 | MC-100i (01) | Issuer PDF (CQZ2401223) | Manual only | Not stated | 6 | 9 (0/5/0/2/2) |
| H06 | 国械注准20233210272 | 2023-03 | 玖壹叁陆零医学科技南京有限公司 | CCAA.91360 (V2) | Issuer PDF (CQZ2101339) | Manual only | Not stated | 5 | 6 (0/3/0/2/1) |
| H08 | 国械注准20233211543 | 2023-10 | 北京长木谷医疗科技有限公司 | unrecovered (unrecovered) | Beijing MPA notice | No review | No review | 1 *(scope)* | 1 (0/0/0/1/0) |
| H09 | 国械注准20243210396 | 2024-03 | 杭州深睿博联科技有限公司 | Dr.Wise–AADS (1) | Issuer PDF (CQZ2301114) | Manual only | Not stated | 3 | 3 (0/1/1/1/0) |
| H10 | 国械注准20243211109 | 2024-06 | 北京致远慧图科技有限公司 | unrecovered (unrecovered) | Beijing MPA notice | No review | No review | 1 *(scope)* | 1 (0/0/0/1/0) |
| H11 | 国械注准20243211567 | 2024-08 | 复影（上海）医疗科技有限公司 | AIneurysm (1) | Issuer PDF (CQZ2301701) | Manual only | Not stated | 4 | 4 (0/2/1/1/0) |
| H12 | 国械注准20243211923 | 2024-09 | 上海联影智能医疗科技有限公司 | uAI-CTA-HeadNeckVessels (2.2) | Issuer PDF (CQZ2302223) | Manual only | Not stated | 3 | 3 (0/1/0/1/1) |
| P01 | 国械注准20203210844 | 2020-11 | 语坤（北京）网络科技有限公司 | CoronaryDoc (2.0) | Issuer PDF (CQZ2000143) | Enumerated | General follow-up | 4 | 3 (0/0/1/2/0) |
| P02 | 国械注准20213210177 | 2021-03 | 杭州依图医疗技术有限公司 | Yitu\_AICare\_Bone\_Age (2) | Issuer PDF (CQZ2000273) | Risk prose | Condition-specific | 3 | 2 (0/1/1/0/0) |
| P03 | 国械注准20223210625 | 2022-05 | 上海杏脉信息科技有限公司 | Aitrox-Lung (1) | Commercial registry | No review | No review | 3 *(scope)* | 2 (0/0/0/0/2) |
| P04 | 国械注准20233210976 | 2023-07 | 语坤（北京）网络科技有限公司 | EASYASPECT (1.0) | Issuer PDF (CQZ2201543) | Manual only | Not stated | 4 | 3 (0/1/2/0/0) |
| P05 | 国械注准20233211772 | 2023-11 | 语坤（北京）网络科技有限公司 | LiverMRDoc (2.0) | Issuer PDF (CQZ2201476) | Manual only | Not stated | 4 | 3 (0/1/1/0/1) |
| P06 | 国械注准20243211446 | 2024-08 | 推想医疗科技股份有限公司 | IR-CT-AO (A/B; 1) | Issuer PDF (CQZ2302385) | Manual only | Not stated | 4 | 3 (0/1/0/0/2) |
| P07 | 国械注准20243211866 | 2024-09 | 上海联影智能医疗科技有限公司 | uAI-PulmonaryEmbolism (1.0) | Issuer PDF (CQZ2400084) | Manual only | Not stated | 3 | 2 (0/1/0/0/1) |
| P08 | 国械注准20243212363 | 2024-11 | 上海联影智能医疗科技有限公司 | uAI-AorticDissection (1.0) | Issuer PDF (CQZ2400640) | Manual only | Not stated | 3 | 2 (0/1/0/0/1) |
| P09 | 国械注准20253210395 | 2025-02 | 北京羽医甘蓝信息技术有限公司 | DC-OPGAI-01 (1) | Issuer PDF (CQZ2400448) | Manual only | Not stated | 3 | 2 (1/0/0/1/0) |
| P10 | 国械注准20253210435 | 2025-02 | 推想医疗科技股份有限公司 | IR-CT-PE (A/B; 1) | Issuer PDF (CQZ2400926) | Manual only | Not stated | 3 | 2 (0/1/0/0/1) |
| P11 | 国械注准20253210506 | 2025-03 | 北京医准医疗科技有限公司 | Yizhun-DBU (4) | Issuer PDF (CQZ2400392) | Risk prose | Not stated | 4 | 3 (1/1/0/0/1) |
| P12 | 国械注准20253211313 | 2025-07 | 上海联影智能医疗科技有限公司 | uAI–CT\_CerebralPerfusion (1.1) | Issuer PDF (CQZ2401663) | Manual only | Not stated | 3 | 2 (0/1/0/0/1) |
| P13 | 国械注准20253212107 | 2025-10 | 苏州比格威医疗科技有限公司 | MIAS-3000 (V1) | Issuer PDF (CQZ2400999) | Risk prose | Not stated | 5 | 3 (1/1/0/1/0) |
| P14 | 国械注进20203210321 | 2020-06 | Hanalytics Pte.Ltd. | HABMCMCN0003 (1.0) | Commercial registry | No review | No review *(bèizhù, 备注)* | 3 *(scope)* | 2 (0/0/0/0/2) |

*Note:* Registration prefixes *Guóxiè Zhùzhǔn* (国械注准) and *Guóxiè Zhùjìn* (国械注进) denote domestic and imported National Medical Device Registration Approvals respectively, and *bèizhù* (备注) denotes a certificate remark field. The Registrant column reproduces the verbatim legal entity name (*zhùcèrén míngchēng*, 注册人名称) printed on the official NMPA registration announcement (domestic approvals record Chinese legal names only, whereas imported approval P14 records the foreign registrant's English name). R01–R15 (Stage 1), H06, H09, H11, and H12 (Stage 2 CMDE reviews, alongside scope-only H08 and H10), and P01, P02, P04, P05, P12, and P13 (Stage 3 post-calibration check) comprise the 25 dual-coded CMDE reviews; P06–P11 (and scope-only P03 and P14) were coded by Reader B under the reconciled post-calibration rules.

### Panel 6B. Era Sensitivity Matrix Across Published CMDE Technical Reviews (2020–21 vs 2022–25)

| Review structural metric | 2020–21 (*n* = 6 reviews) | 2022–25 (*n* = 25 reviews) | Non-retinal 2020–21 (*n* = 4) | Total reviewed (*N* = 31) |
| :------------ | :------- | :-------- | :------- | :------- |
| Approval conditions (*c*) | 40 (6.67 per review) | 102 (4.08 per review) | 18 (4.50 per review vs 4.08) | 142 (4.58 per review) |
| Generic qualification or positioning share | 8/40 (20.0%) | 48/102 (47.1%) | 8/18 (44.4%) | 56/142 (39.4%) |
| Institutional or workflow rule share | 6/40 (15.0%) | 1/102 (1.0%) | 1/18 (5.6%) | 7/142 (4.9%) |
| Warnings incorporated by reference to instructions | 0/6 (0.0%) | 18/25 (72.0%) | 0/4 (0.0%) | 18/31 (58.1%) |
| Explicit post-market study stated | 5/6 (83.3%; 3 spec. + 2 gen.) | 0/25 (0.0%) | 4/4 (100.0%) | 5/31 (16.1%) |
| Substantive comparisons (*e*) & direct/partial | 43 (1/43 = 2.3% partial, 0 direct) | 87 (40/87 = 46.0%: 3 direct + 37 partial) | 17 (1/17 = 5.9%) | 130 (41/130 = 31.5%) |

---

### Panel 6C. 31-Review Trial Architecture, Corroboration Tier, and Cited Regulatory Instruments

| Case | CQZ report | Corroboration tier | Stated pathway (PDF) | Trial route & comparator | Enrollment timing | Trial geography | Cited registration baseline |
| :--- | :------- | :-------- | :------- | :------------ | :------- | :--------- | :-------------- |
| R01 | CQZ1900346 | [A] CMDE PDF | Innovative | Standalone clinical trials (prosp. + retro.) | Prospective | Multi-center domestic | Decree 680, Order 4, 2019 No. 7 |
| R02 | CQZ1900653 | [A] CMDE PDF | Innovative | Standalone clinical trial | Prospective | Multi-center domestic | Decree 680, Order 4, 2019 No. 7 |
| R03 | CQZ1900668 | [A] CMDE PDF | Innovative | Aided-reader single-arm + retro. trial | Prospective | Multi-center domestic | Decree 680, Order 4, 2019 No. 7 |
| R04 | CQZ2000139 | [A] CMDE PDF | Innovative | Randomized crossover reader trial | Prospective | Multi-center domestic | Decree 680, Order 4, 2019 No. 7 |
| R05 | CQZ2100676 | [A] CMDE PDF | Innovative | Standalone clinical trial | Retrospective | Multi-center domestic | Decree 739, Order 4, 2019 No. 7 |
| R06 | CQZ2100679 | [A] CMDE PDF | Innovative | Live clinical workflow RCT | Prospective | 4 overseas sites | Decree 739, Order 4, 2019 No. 7 |
| R07 | CQZ2100700 | [A] CMDE PDF | Innovative | Controlled aided-reader trial | Not stated | Multi-center domestic | Decree 680, Order 4, 2019 No. 7 |
| R08 | CQZ2200536 | [A] CMDE PDF | Innovative | Prospective parallel-controlled live trial | Prospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| R09 | CQZ2200455 | [A] CMDE PDF | Innovative | Live clinical workflow RCT | Prospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| R10 | CQZ2302309 | [A] CMDE PDF | Not stated | Multi-reader (MRMC) trial | Not stated | Multi-center domestic | Decree 739, Order 47, 2019 No. 7 |
| R11 | CQZ2302046 | [A] CMDE PDF | Innovative | Live clinical workflow RCT | Prospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| R12 | CQZ2400633 | [A] CMDE PDF | Not stated | Randomized aided-reader trial | Prospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| R13 | CQZ2401566 | [A] CMDE PDF | Not stated | Aided vs manual contouring trial | Retrospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| R14 | CQZ2401376 | [A] CMDE PDF | Innovative | Multi-reader (MRMC) trial | Retrospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| R15 | CQZ2401223 | [A] CMDE PDF | Innovative | Paired aided-review smear trial | Not stated | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| H06 | CQZ2101339 | [A] CMDE PDF | Not stated | Paired 3-mode aided-reader trial | Not stated | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| H09 | CQZ2301114 | [A] CMDE PDF | Innovative | Randomized crossover reader trial | Retrospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| H11 | CQZ2301701 | [A] CMDE PDF | Not stated | Multi-reader (MRMC) trial | Retrospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| H12 | CQZ2302223 | [A] CMDE PDF | Innovative | Multi-reader (MRMC) trial | Retrospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| P01 | CQZ2000143 | [A] CMDE PDF | Innovative | Blinded aided-reader trial | Retrospective | Multi-center domestic | Decree 680, Order 4, 2019 No. 7 |
| P02 | CQZ2000273 | [A] CMDE PDF | Priority | Standalone clinical trial | Prospective | Multi-center domestic | Decree 680, Order 4, 2019 No. 7 |
| P04 | CQZ2201543 | [A] CMDE PDF | Not stated | Multi-reader (MRMC) trial | Retrospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| P05 | CQZ2201476 | [A] CMDE PDF | Not stated | Standalone clinical trial | Retrospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| P06 | CQZ2302385 | [A] CMDE PDF | Not stated | Standalone clinical trial | Prospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| P07 | CQZ2400084 | [A] CMDE PDF | Not stated | Standalone clinical trial | Retrospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| P08 | CQZ2400640 | [A] CMDE PDF | Not stated | Standalone clinical trial | Retrospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| P09 | CQZ2400448 | [A] CMDE PDF | Not stated | Multi-reader (MRMC) trial | Retrospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| P10 | CQZ2400926 | [A] CMDE PDF | Not stated | Standalone clinical trial | Not stated | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| P11 | CQZ2400392 | [A] CMDE PDF | Not stated | Multi-reader (MRMC) trial | Prospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| P12 | CQZ2401663 | [A] CMDE PDF | Not stated | Predicate + 6-center consistency | Retrospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |
| P13 | CQZ2400999 | [A] CMDE PDF | Not stated | Prospective single-group target (aided vs unaided reader) | Prospective | Multi-center domestic | Decree 739, Order 47, 2022 No. 8 |

*Note:* All 15 Innovative approvals explicitly state the Innovative pathway inside the CMDE report body (R01–R09, R11, R14, R15, H09, H12, P01) and also appear on NMPA's public Innovative Device roster; one states Priority (P02); and 15 state no special pathway in the public record (R10, R12, R13, H06, H11, P04–P13). Report-level trial counts reported in the main text reflect this table directly: 13 reviews record prospective enrollment in the *Enrollment timing* column (R01–R04, R06, R08, R09, R11, R12, P02, P06, P11, P13); four colonoscopy trials evaluate live workflows (three explicitly randomized: R06, R09, R11; one parallel-controlled without random allocation stated in DOC039: R08); and 11 CMDE reviews report secondary operational-convenience, interface-friendliness, or stability questionnaires in Section III clinical summaries (R01, R03, R04, R10, R12, H09, H11, P01, P02, P04, P05).

### Panel 6D. Verbatim Chinese Warning-Disclosure Excerpts and English Summaries Across 31 Official CMDE PDFs

| Case | CQZ report | Disclosure mode | Verbatim Chinese excerpt | Concise English summary |
| :--- | :------ | :------ | :---------------------- | :--------------------- |
| R01 | CQZ1900346 | Enumerated | 2.禁忌症 该产品不适用于急性冠脉综合征（ACS）等急性胸痛患者。其余禁忌症与冠脉CTA检查相同，包括：造影剂过敏，肾功能不全，急性左心功能不全，肺水肿，血流动力学不稳定，严重心律不齐（含房颤、严重心动过速），体重指数BMI≥35，孕期妇女。 | Enumerates specific contraindications, image-quality thresholds, or clinical exclusions directly in the CMDE report (other precautions cross-referenced to the approved Chinese manual). |
| R02 | CQZ1900653 | Enumerated | （二）警示及注意事项1.产品仅用于检测糖尿病视网膜病变，不用于检测其他眼科或全身性疾病。如果未检测到中度非增殖性（含）以上的糖尿病视网膜病变，不意味着不存在其他眼部疾病。 | Enumerates specific contraindications, image-quality thresholds, or clinical exclusions directly in the CMDE report (other precautions cross-referenced to the approved Chinese manual). |
| R03 | CQZ1900668 | Enumerated | （二）警示及注意事项1.产品仅用于检测糖尿病视网膜病变，不用于检测其他眼科或全身性疾病。如果未检测到II期或II期以上的糖尿病视网膜病变，不意味着不存在其他眼部疾病。 | Enumerates specific contraindications, image-quality thresholds, or clinical exclusions directly in the CMDE report (other precautions cross-referenced to the approved Chinese manual). |
| R04 | CQZ2000139 | Risk prose | 该产品临床主要风险为：（1）假阳性结果导致不必要后续检查和随访的风险。 | Summarizes clinical risk-benefit limits, qualified-physician use, and non-sole-reliance restrictions in Section IV prose. |
| R05 | CQZ2100676 | Manual only | 明确该产品仅供经培训合格的医师使用，不能单独作为临床诊疗决策的依据，并在说明书中对相应风险进行了提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('corresponding risks have been prompted in the manual'). |
| R06 | CQZ2100679 | Risk prose | 四、产品受益风险判定产品的主要风险：在动态视频中的检测提示功能会对内镜医师的检查有导向性作用，漏报可能导致无临床效果的增益，误报可能会给内镜医师造成干扰耽误时间。 | Summarizes false-positive/false-negative clinical risks and qualified-physician / non-sole-reliance limits in Section IV risk-benefit prose. |
| R07 | CQZ2100700 | Risk prose | 四、产品受益风险判定主要风险：图像分析算法不准确，存在一定的漏诊和误诊风险。 | Summarizes clinical risk-benefit limits, qualified-physician use, and non-sole-reliance restrictions in Section IV prose. |
| R08 | CQZ2200536 | Risk prose | 本产品存在误报或漏报的风险，漏报可能导致无临床效果的增益，误报可能会给内镜医师造成干扰从而延长手术时间。 | Summarizes clinical risk-benefit limits, qualified-physician use, and non-sole-reliance restrictions in Section IV prose. |
| R09 | CQZ2200455 | Risk prose | 四、产品受益风险判定产品的主要风险：在动态视频中的检测提示功能会对内镜医师的检查有导向性作用，漏报可能导致无临床效果的增益，误报可能会给内镜医师造成干扰耽误时间。 | Summarizes false-positive/false-negative clinical risks and qualified-physician / non-sole-reliance limits in Section IV risk-benefit prose. |
| R10 | CQZ2302309 | Manual only | 以上风险通过设计、防护等措施进行控制，相关警示、注意事项均已在说明书中进行提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('relevant warnings and precautions are prompted in the manual'). |
| R11 | CQZ2302046 | Risk prose | 本产品存在误报或漏报的风险，漏报可能导致无临床效果的增益，误报可能会给内镜医师造成干扰从而延长手术时间。 | Summarizes false-positive/false-negative clinical risks and qualified-physician / non-sole-reliance limits in Section IV risk-benefit prose. |
| R12 | CQZ2400633 | Manual only | 产品主要风险为假阳性和假阴性对医生的误导。该产品仅供培训合格的医师使用，超声科医生需结合临床经验给予最终影像学诊断，临床医生不能仅凭本产品结果进行临床决策。已在产品适用范围和说明书中对相应风险进行了提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('corresponding risks have been prompted in the manual'). |
| R13 | CQZ2401566 | Manual only | 以上风险通过设计、防护等措施进行控制，相关警示、注意事项均已在说明书中进行提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('relevant warnings and precautions are prompted in the manual'). |
| R14 | CQZ2401376 | Manual only | 该产品临床主要风险为：假阳性结果导致不必要后续检查风险；假阴性结果导致患者出现漏诊。以上风险通过设计、保护和标签等措施进行控制，相关警示、注意事项均已在说明书中进行提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('relevant warnings and precautions are prompted in the manual'). |
| R15 | CQZ2401223 | Manual only | 本产品检测结果经临床医生复核后，与其他检测指标联合使用，用于临床医生对于患者做出医疗处置结论，其假阳性和假阴性检测结果可能会给临床医生带来错误的提示。以上风险通过设计、相关警示、注意事项均已在说明书中进行提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('relevant warnings and precautions are prompted in the manual'). |
| H06 | CQZ2101339 | Manual only | 以上风险通过设计、防护措施进行控制，相关警示、注意事项均已在说明书中进行提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('relevant warnings and precautions are prompted in the manual'). |
| H09 | CQZ2301114 | Manual only | 以上风险通过设计、防护等措施进行控制，相关警示、注意事项均已在说明书中进行提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('relevant warnings and precautions are prompted in the manual'). |
| H11 | CQZ2301701 | Manual only | 以上风险通过设计、防护等措施进行控制，相关警示、注意事项均已在说明书中进行提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('relevant warnings and precautions are prompted in the manual'). |
| H12 | CQZ2302223 | Manual only | 以上风险通过设计、防护等措施进行控制，相关警示、注意事项均已在说明书中进行提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('relevant warnings and precautions are prompted in the manual'). |
| P01 | CQZ2000143 | Enumerated | （三）禁忌症 该产品不适用于以下人群：1、急性冠脉综合征（ACS）等急性胸痛患者。2、冠状动脉弥漫性钙化患者。3、有经皮冠状动脉介入治疗（PCI）、冠状动脉旁路移植术（CABG）史的患者。4、不适宜进行CTA检查的患者…… | Enumerates specific contraindications, image-quality thresholds, or clinical exclusions directly in the CMDE report (other precautions cross-referenced to the approved Chinese manual). |
| P02 | CQZ2000273 | Risk prose | 该产品主要风险为：临床试验入组人群在0.5-6岁和13-18岁数量偏少，上述两个年龄段的人群骨龄计算准确性可能偏差较大；算法研究主要基于汉族人群，少数民族人群骨龄计算准确性可能偏差较大。 | Summarizes bone-age deviation risks in sparse age bands (0.5 to 6 and 13 to 18 years) and ethnic-minority populations alongside qualified-physician and non-sole-reliance limits in Section IV prose. |
| P04 | CQZ2201543 | Manual only | 该产品仅供经培训合格的医师使用，不能单独作为临床诊疗决策的依据，已在说明书中对相应风险进行了提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('corresponding risks have been prompted in the manual'). |
| P05 | CQZ2201476 | Manual only | 该产品仅供经培训合格医师使用，不能单独作为临床诊疗决策的依据，已在说明书中对相应风险进行了提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('corresponding risks have been prompted in the manual'). |
| P06 | CQZ2302385 | Manual only | 以上风险通过设计、防护等措施进行控制，相关警示、注意事项均已在说明书中进行提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('relevant warnings and precautions are prompted in the manual'). |
| P07 | CQZ2400084 | Manual only | 以上风险通过设计、防护等措施进行控制，相关警示、注意事项均已在说明书中进行提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('relevant warnings and precautions are prompted in the manual'). |
| P08 | CQZ2400640 | Manual only | 该产品仅供经培训合格医师使用，不能单独作为临床诊疗决策的依据，已在说明书中对相应风险进行了提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('corresponding risks have been prompted in the manual'). |
| P09 | CQZ2400448 | Manual only | （2）假阴性结果导致患者龋病病灶漏诊及延误治疗的风险。该产品仅供经培训合格医师使用，不能单独作为临床诊疗决策的依据，已在说明书中对相应风险进行了提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('corresponding risks have been prompted in the manual'). |
| P10 | CQZ2400926 | Manual only | 以上风险通过设计、防护等措施进行控制，相关警示、注意事项均已在说明书中进行提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('relevant warnings and precautions are prompted in the manual'). |
| P11 | CQZ2400392 | Risk prose | 该信息仅供参考，医师应根据超声图像结合患者病情综合评估，不得仅凭该信息进行临床决策。该产品不适用于曾进行过乳腺切除手术、消融、放疗、化疗以及假体植入的患者。产品的主要风险为存在误报或漏报的风险，漏报可能导致无临床效果的增益，误报可能会给超声科医师造成干扰从而延长检查时间。 | Summarizes exclusions after mastectomy, ablation, radiotherapy, chemotherapy, or breast implantation alongside false-positive and false-negative ultrasound risks, clinical-synthesis duties, and non-sole-reliance limits in Section IV prose. |
| P12 | CQZ2401663 | Manual only | （二）产品风险 该产品临床主要风险为：梗死区或缺血半暗带体积测量结果不准确影响后续诊疗。以上风险通过设计、防护等措施进行控制，相关警示、注意事项均已在说明书中进行提示。 | Incorporates specific warnings and precautions solely by reference to the unpublicized approved Chinese manual ('relevant warnings and precautions are prompted in the manual'). |
| P13 | CQZ2400999 | Risk prose | 不能仅凭本产品结果进行临床决策。……风险：软件算法可能存在一定的漏诊和误诊风险，以及可能在图像范围、质量不佳时导致分析结果进一步受到影响。同时也存在医生过度依赖本产品，导致判断失误的情形。 | Summarizes missed-diagnosis and misdiagnosis risks, degraded-image sensitivity, and physician over-reliance hazards alongside manual image-quality gating and non-sole-reliance limits in Section IV prose. |

---

## Online Supplementary Table 7. Clinical Workflow Roles by Reported Evidence Kind (31 CMDE-Reviewed Approvals, 157 Pure-CMDE Comparisons)

| Clinical role (E) | Assisted vs unassisted reader | Prospective workflow trial | Standalone clinical study | Subgroup / gray-zone | Preclinical / perturbation | Usability / training | Equivalence / literature | Risk / post-market prose | Not applicable / none |
| :------------ | :------ | :------ | :------ | :----- | :------ | :----- | :----- | :------ | :------ |
| Input preparation (34) | 7 (20.6%) | — | 2 (5.9%) | — | 21 (61.8%) | 4 (11.8%) | — | — | — |
| Clinical assistance (42) | 19 (45.2%) | 4 (9.5%) | 11 (26.2%) | — | 6 (14.3%) | — | 2 (4.8%) | — | — |
| Output verification (15) | 5 (33.3%) | — | 2 (13.3%) | — | — | — | — | 8 (53.3%) | — |
| Final decision (32) | 3 (9.4%) | 4 (12.5%) | — | — | — | — | — | 5 (15.6%) | 20 (62.5%) |
| User competence (34) | 7 (20.6%) | — | — | — | — | 9 (26.5%) | 1 (2.9%) | 10 (29.4%) | 7 (20.6%) |
| **Total (157)** | **41 (26.1%)** | **8 (5.1%)** | **15 (9.6%)** | **0 (0.0%)** | **27 (17.2%)** | **13 (8.3%)** | **3 (1.9%)** | **23 (14.6%)** | **27 (17.2%)** |

*Note:* Cell entries report count and row share across the 157 pure-CMDE comparisons (reproduced directly from `outputs/tables/supp-table7-evidence-kind-matrix.csv`). Zero comparisons across the entire CMDE-reviewed cohort (0/157) report dedicated subgroup or gray-zone clinical validation. Eleven of the 31 CMDE reviews report or list secondary operational-convenience, interface-friendliness, or stability ratings in Section III clinical-evaluation summaries (eight matched to assessable competence clauses as *different proposition*), whereas zero of 31 invoke comfort ratings in Section IV risk-benefit conclusions (which instead invoke trained-physician restrictions).

## Online Supplementary Figure 1. Chronological Approval-Condition Profile, Evidentiary Alignment, and Post-2021 Disclosure Shift (2020–25)

![*Online Supplementary Figure 1.* Chronological approval conditions, evidentiary alignment, and post-2021 disclosure shift across all 31 official CMDE Class III reviews (January 2020 to November 2025, covering 142 pure-CMDE clauses and 130 substantive comparisons). Role cells report the highest condition-level correspondence within each workflow role, paired with comparison-level aligned shares, warning disclosure mode, and stated post-market study status across the 2020–21 (n = 6) and 2022–25 (n = 25) eras.](../outputs/figures/fig-s1-cohort-micro-macro-matrix.svg)

Alt text: Chronological matrix of 31 official CMDE Class III imaging-AI reviews from January 2020 to November 2025 showing best condition-level correspondence across five workflow roles, aligned comparison bars (41 of 130 overall, 31.5%), warning disclosure mode (0 of 6 manual-only in 2020–21 versus 18 of 25 in 2022–25), and bespoke post-market study statements (5 of 6 versus 0 of 25).
