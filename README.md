# Uneven Recovery: Employment and Pay Change Across Industry Sectors in Virginia Localities, 2019-2025
**Reva Galagali | CSC 195 Applied Data Science Investigation | NOVA**

**Question:** How did private-sector employment and average annual pay change between 2019 and 2025 across major industry sectors in Virginia's localities, and how did those changes differ between Northern Virginia and the rest of the state?

**Finding (descriptive):** both regions are above their 2019 level (Northern Virginia +3.7%, rest of state +2.3%). After accounting for sector, no regional difference is detectable; most variation is local. Locality declines in finance and information mostly reflect jobs moving to BLS's "unassigned" category. Nominal pay rose about 30% in both regions.

**Data:** U.S. Bureau of Labor Statistics, Quarterly Census of Employment and Wages (QCEW), NAICS-based annual averages, "CSVs By Area", 2019-2025, Virginia files only. Public domain; cite BLS. The data is **not** in this repository.

## Repository layout
| Path | What it is |
|---|---|
| `Galagali_Reva_CSC195_Milestone3.ipynb` ... `Milestone8.ipynb` | Executed notebooks. **Milestone 8 runs the whole project end to end.** |
| `reports/` | Editable Word source of each milestone report (Milestones 1-8) |
| `outputs/final_figures/` | Final figures F1-F5 and their alt text |
| `outputs/` | Aggregate tables, figures and experiment records from each milestone |
| `data_dictionary.csv` | Every field: meaning, type, codes, decision |
| `source_record.md`, `raw_manifest.csv` | Where the data came from, file checksums |
| `decision_log.md`, `correction_matrix.md`, `ai_use_record.md` | Decisions, fixes, AI use |
| `requirements.txt` | Python packages |
| `screen.py`, `screen_output.txt` | Milestone 2 feasibility check |

## How to reproduce
1. Download the 7 annual "CSVs By Area" zips (2019-2025) listed in `source_record.md` from https://www.bls.gov/cew/downloadable-data-files.htm and check their SHA-256.
2. Extract only the files whose FIPS code starts with `51` into `data/raw/YYYY/` (one folder per year).
3. `python3 -m venv .venv`, activate it, then `pip install -r requirements.txt`.
4. Open `Galagali_Reva_CSC195_Milestone8.ipynb` and choose Restart Kernel and Run All (about 15 seconds). It verifies every raw file against `raw_manifest.csv`, rebuilds the analytical dataset (ADS-v1.0) and partition and checks their hashes, makes the final figures, and checks all 24 numbers used in the report.

To rerun a single milestone instead, run the notebooks in order: 4, then 5, then 6, then 7 (each uses files the previous one writes to `data/processed/`, which is not in Git).

## What is excluded (see `.gitignore`)
Raw data (`data/raw/`), the analytical dataset and partition (`data/processed/`), zips, virtual environments and notebook checkpoints.
