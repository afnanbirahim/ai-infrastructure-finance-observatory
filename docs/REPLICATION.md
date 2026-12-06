# Replication scope and acquisition

## Level A — public curated calculations (fully included)
Run `python src/replicate.py` and the unit tests. No additional downloads. This reproduces 15 approved buckets and the complete R12 deterministic sensitivity grid from the 33 selected observations. It does not reconstruct confidence ratings from source documents, resolve the unresolved eligibility cases, or demonstrate the validity of the original coding judgments.

## Level B — authenticated private workflow (not distributed here)
An authorised holder of the R14 private recovery ZIP can unpack its nested R13 archive, verify `SHA256SUMS.txt`, then run R13 `src/audit.py` and `src/claim_audit.py`. Extract its R12 archive and follow `START_HERE_FIRST.md`; `python src/robustness.py --output /tmp/r12.sqlite --results /tmp/r12-results` regenerates the R12 database from R11 and the curated case inputs. Use the supplied R11 instructions to regenerate the seven figures. Each checkpoint contains source provenance and methodological decisions. Do not upload the private archive.

## Level C — original extraction and documentary research
Obtain the original files directly from the providers under their applicable terms. Match the SHA-256 values in `original_input_sha256.txt` if the exact snapshot is still available; updated releases are not interchangeable. Original snapshots are not necessarily still downloadable. The research's manual documentary work cannot be reconstructed automatically merely by downloading files.

| Input | Acquisition |
|---|---|
| OECD CRS annual 2015–2025 files and DAC–CRS codebook | Dataset related files at the OECD Data Explorer link in SOURCES_AND_RIGHTS.md. Read pipe-delimited UTF-8, double-quoted text. Do not treat limited 2025 coverage as an investment collapse. |
| AidData GCDF v3.0 ZIP | GCDF official page linked in SOURCES_AND_RIGHTS.md; obtain the 3.0 workbook with its terms and codebook. |
| RAND CAIED | RAND TLA2696-1 official page; obtain workbook directly, respecting use restrictions. |
| World Bank Projects & Operations | Catalogue linked in SOURCES_AND_RIGHTS.md; XLSX export `all.xlsx`; snapshot 5 December 2026 used. |
| ADB sovereign projects | Official catalogue, 27 January 2026 CSV used. |

The newest AidData CLG dataset was not used. Any later incorporation must be a separately versioned extension rather than replacing the authenticated baseline. The supplied original input hashes are provenance metadata only, not files or permission to redistribute them.

## Figure regeneration (R16)
The authenticated R11 figures are bundled. Install optional dependencies from `requirements-figures.txt` and run `python src/figures.py`. The script consumes the six minimal plotted-data CSVs, not the private database. See `figures/README.md` for sources and measurement qualifications. Chart inputs are curated, not a new source extraction.
