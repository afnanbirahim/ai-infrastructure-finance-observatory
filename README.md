# AI infrastructure finance observatory — Bangladesh pilot

Research and reproducibility release candidate · R16 · 6 December 2026

This repository accompanies *Tracking Financial Flows into AI-Enabling Infrastructure: A Reproducible Investment Observatory and Measurement Framework for Bangladesh* (working paper, R13). It reproduces the selected, stage-specific financial measurements and deterministic sensitivity analysis. It is a research prototype, not a national investment database or a peer-reviewed validation exercise.

## Research outputs

| Document | Access |
|---|---|
| Working paper — empirical evidence and robustness analysis (14 pages) | [Read PDF](papers/AI_Infrastructure_Finance_Working_Paper.pdf) |
| Methodological note — operational coding and reconciliation protocol (6 pages) | [Read PDF](papers/AI_Infrastructure_Finance_Methodological_Note.pdf) |
| Policy brief — implications for infrastructure-finance governance (2 pages) | [Read PDF](papers/AI_Infrastructure_Finance_Policy_Brief.pdf) |

**Study at a glance:** 48,242 Bangladesh CRS source rows; 1,029 structured observations; 33 selected observations across eight project identities; 15 non-additive measurement groups; 1,500 deterministic sensitivity scenarios; 11 exploratory Vietnam/Kenya cases. Counts describe the research workflow, not a national investment census.

### Selected findings

| Evidence | Financial measure | Reported amount |
|---|---|---:|
| Tier IV National Data Center (T2) | Original-currency loan commitment | CNY 945.55m |
| Felicity IDC (T2) | Reported project cost | USD equivalent 15.71m |
| Felicity IDC (T2) | Government-funded facility disbursement | USD equivalent 3.45m |
| EDGE cloud procurement (T2) | Signed USD contract portions in 2025 | USD 20.68m |
| EDGE cloud procurement (T2) | Signed BDT contract portions in 2025 | BDT 130.01m |

These quantities are **not additive**. No dedicated T1 amount or comprehensive national investment total has been established. See the [working paper](papers/AI_Infrastructure_Finance_Working_Paper.pdf) for evidence and qualifications.

![Confidence sensitivity of complete measurement groups](figures/06_confidence_sensitivity.png)

[All seven figures and input definitions](figures/README.md) · [Source rights and attribution](docs/SOURCES_AND_RIGHTS.md) · [Replication protocol](docs/REPLICATION.md)

## Quick start

Requires Python 3.10+ (tested with 3.13.5). No package downloads, API keys, or network access are required.

```sh
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python src/replicate.py
python -m unittest discover -s tests -v
python src/replicate.py --bucket EDGE_2025_contract_USD
```

The full run writes three CSVs under `outputs/` and compares every field against the reference results. Expected scope: 33 observations, 15 measurement groups, 1,500 scenarios and 3,172 complete scenario-group results. Monetary amounts are calculated with Decimal, not binary floats. No total across groups or currencies is defined. Empty T1 coverage is not zero investment. A confidence score is an uncalibrated heuristic, not a probability.

To regenerate the seven charts (optional; requires separate plotting dependencies):

```sh
python -m pip install -r requirements-figures.txt
python src/figures.py
```

The plotting program reads only the minimal figure-input tables and writes PNG/SVG files into `outputs/figures/`. Original figure files are preserved under `figures/`. Pixel/byte identity can vary by renderer, fonts and operating system.

## Research data and limitations

- `data/selected_observations.csv`: disclosure-minimised projection of 33 researcher-selected financial observations; three original-currency GCDF values under ODC-BY attribution; all other amounts are factual primary-document transcriptions. Contains no RAND worksheet rows or values. The AidData/RAND family label preserves the R12 lineage convention, not evidence of independent corroboration.
- `data/crs_coverage.csv`: aggregate counts from the 2015–2025 uploaded CRS snapshots. 2025 is incomplete. `data/ledger_source_counts.csv`: aggregate ledger coverage, not investment counts.
- `expected/`: frozen numerical benchmarks for comparison. Derived data only; do not sum across measurement buckets.
- `docs/`: methodology, source attribution, field dictionary, acquisition instructions and original input hashes. The three author-prepared research PDFs are included under `papers/`; see the release conditions before publication.

The public package reproduces the **curated analytical stage**, not the original global extraction or the manual eligibility and document-transcription decisions. Full extraction, integrated SQLite reconstruction, original screening histories, original sources, and the R01–R15 research checkpoints remain in a separate private recovery archive. Access to exact historical snapshots and manual coding decisions is required for end-to-end replication. The public package includes the study’s own research documents, but no third-party source documents, restricted raw datasets or private checkpoint archives.

Selected records span eight project identities, three T2 and five T3. No monetary T1 observation is established. Procurement is not necessarily expenditure; project costs and loan contributions are not additive; public financing can support private ownership. Source-dependent evidence and missing information limit the claims. Vietnam and Kenya cases in the working paper are exploratory, purposively selected, and not independent validation. 148 OECD candidates remain unresolved; newer AidData CLG was not supplied. Corporate cable account values are inherited text transcriptions and were not freshly verified in R13/R14.

## Release and citation

Proposed citation: Shaikh Afnan Birahim (2026), *AI infrastructure finance observatory — Bangladesh pilot*, R16 curated replication release candidate. No DOI or remote repository has been assigned. See `docs/SOURCES_AND_RIGHTS.md` for mandatory data attribution and `NOTICE.md` for release conditions. Author verification and permission review precede publication. AI assistance was used for research, code and writing; author accountability and independent verification remain necessary.
