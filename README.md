# Medical AI Approval Conditions

Replication code and derived datasets for:

> Aaron Ceross and Yu Han, *Testing Clinical Assistance, Mandating Human Oversight: Approval Conditions and Liability in High-Risk Medical AI* (2026).

This repository reproduces the empirical tables, sensitivity bounds, inter-reader agreement statistics, external crosswalk, and figures from China's 2020–2025 Class III medical-AI registration frame (13,497 initial certificates, 210 Category 21 software products, 35 corroborated approvals, 31 published CMDE technical reviews, 142 approval-condition clauses, and 130 substantive condition-to-evidence comparisons). Raw bulk UDI XML archives and downloaded third-party PDFs/DOCXs are not redistributed; see `data/source-manifest.csv` for canonical URLs.

## Quickstart

Requires **Python 3.10+** (standard library only; no `pip` installs needed). Optional: `rsvg-convert` (`librsvg`) or `inkscape` to export 300-DPI PNG copies alongside the vector SVGs.

```bash
git clone https://github.com/aceross/medical-ai-approval-conditions.git
cd medical-ai-approval-conditions

python3 scripts/validate_dataset.py       # Check schemas, enums, and keys
python3 scripts/reproduce_all.py          # Generate outputs/tables/ and outputs/figures/
python3 -m unittest discover -s tests     # Run unit, reproduction, and hygiene tests
```

Pass `--no-png` to `scripts/reproduce_all.py` to generate SVG figures only. Generated `outputs/` are ignored by Git and recreated deterministically on each run.

## Contents

- `data/derived/` — 11 sanitized analytical CSV/JSON files (see [data/README.md](data/README.md) for row counts, keys, and controlled vocabularies).
- `data/source-manifest.csv` — Bibliographic register of 241 primary regulatory, judicial, and documentary sources.
- `supplement/online-supplement.md` — UTF-8 Markdown online supplementary material accompanying the paper (Tables 1–7 and embedded vector Figure S1).
- `scripts/`
  - `reproduce_all.py` — Validates inputs, runs assertions, writes all CSV/JSON tables, and renders Figures 1 and S1.
  - `compute_metrics.py` — Computes frame counts, role distributions, sensitivity checks, era comparisons, and inter-reader κ / Gwet's AC1.
  - `build_figures.py` — Builds vector SVG (and optional 300-DPI PNG) figures.
  - `validate_dataset.py` — Checks controlled vocabularies and cross-table integrity.
  - `extract_registration_tables.py` & `audit_udi_sources.py` — Standalone parsers for researchers re-auditing raw NMPA monthly `.docx` rosters and bulk UDI XML releases independently.
- `tests/` — Unit tests for dataset validation, figure rendering, raw parsers, end-to-end reproduction, and repository hygiene.

## Generated Outputs (`outputs/`)

| Output file | Paper / Supplement exhibit |
| :--- | :--- |
| `tables/supp-table1-annual-reconciliation.csv` | Main Table 2 & Online Supp. Table 1C |
| `tables/supp-table3b-cat21-selection.csv` | Online Supp. Table 3B |
| `tables/supp-table3d-zhang-yan-crosswalk.csv` | Online Supp. Table 3D |
| `tables/table4-role-correspondence.csv` | Main Table 4 & Online Supp. Table 4D |
| `tables/supp-table5a-case-agreement.csv` | Online Supp. Table 5A |
| `tables/supp-table5b-proposition-agreement.csv` | Online Supp. Table 5B |
| `tables/supp-table5c-sensitivity-checks.csv` | Online Supp. Table 5C (16 rows) |
| `tables/supp-table6a-cohort35-register.csv` | Online Supp. Table 6A |
| `tables/supp-table6b-era-sensitivity.csv` | Online Supp. Table 6B |
| `tables/supp-table7-evidence-kind-matrix.csv` | Online Supp. Table 7 |
| `figures/fig1-role-substantiation.svg` | Main Figure 1 |
| `figures/fig-s1-cohort-micro-macro-matrix.svg` | Online Supp. Figure 1 |
| `reproduction-report.json`, `figure-data.json` | Complete structured metrics |

## Licence and Citation

Dual-licensed: **MIT** for code (`scripts/`, `tests/`) and **CC BY 4.0** for derived data and generated figures (`data/`, `supplement/`, `outputs/`). See [LICENSE](LICENSE) and [CITATION.cff](CITATION.cff). Verbatim Chinese regulatory excerpts in `cohort-35-conditions.csv` originate from public NMPA/CMDE documents and remain attributed to their issuing authorities.
