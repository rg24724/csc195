# Revision and Decision Log

| Date | Change or decision | Why | Where |
|---|---|---|---|
| Dec 14, 2026 | Time period extended from 2019-2024 to 2019-2025 | BLS published 2025 annual averages; Milestone 1 allowed adding 2025 if available | Milestone 2, Sections 1-2 |
| Dec 14, 2026 | Northern Virginia defined as GO Virginia Region 7 (9 localities) | Milestone 1 left the region open; GO Virginia matches the workforce and economic development stakeholders | Milestone 2, Section 1 |
| Dec 14, 2026 | Unit fixed as own_code 5, agglvl_code 74 | Makes "major industry sector" exact | Milestone 2, Sections 1-2 |
| Dec 14, 2026 | Raw data kept out of the repository (.gitignore) | Assignment allows data only with instructor direction | Milestone 2, Section 4 |
| Dec 14, 2026 | Suppressed cells (stored as 0) will become missing values | Screen found 5,294 of 5,297 zeros are suppressed cells | Milestone 2, Section 5 |
| Dec 14, 2026 | Code 99 (unclassified) will be excluded | Not a real sector | Milestone 2, Section 5 |
| Dec 14, 2026 | Open: why 2025 suppression rose to 38.7% | Unknown; investigate in Milestone 3 | Milestone 2, Sections 5 and 8 |
| Pending | Milestone 1 feedback | Not received yet | To be logged when received |
| Dec 14, 2026 | Milestone 3: suppressed values (stored as 0) will be recoded to missing | Notebook section 9: 100% of suppressed cells hold 0 | Milestone 3, Sections 3, 8 |
| Dec 14, 2026 | Use 51999 (unknown location) and county/state totals (agglvl 71, 54) for reconciliation | Unassigned jobs rose from 4.1% to 6.6% of state private jobs; finance 5.6% to 19.2% | Milestone 3, Sections 6-8 |
| Dec 14, 2026 | Report 2024 as a second end year beside 2025 | 2025 suppression jump (249 newly suppressed cells) | Milestone 3, Section 8 |
| Dec 14, 2026 | Flag sectors 51, 55 across the 2022 NAICS change | 2021-22 change more than 2 SD from other years | Milestone 3, Section 6 |
| Dec 14, 2026 | New non-use item: no "job loss" claims for sectors 51, 52, 54 at locality level without showing unassigned jobs | Jobs moving into the unknown bucket can look like local decline | Milestone 3, Section 7 |
| Dec 14, 2026 | Exclude 31 fields from the analytical copy (constants, LQ, OTY, taxable wages, contributions, weekly wage) | Not needed or not reproducible | Appendix A |
| Dec 14, 2026 | Milestone 4: built ADS-v1.0 (A1 panel, A2 change, A3 region-sector, A4 reconciliation) | Implements the Milestone 3 treatment table | Milestone 4, Sections 2-4 |
| Dec 14, 2026 | Changes computed only for cells published in both years (matched_E) | Stops suppression from looking like decline | Milestone 4, Section 7 |
| Dec 14, 2026 | New rule: hide region-sector totals built from fewer than 3 localities | Two Northern Virginia totals came from 2 localities each | Milestone 4, Section 2 |
| Dec 14, 2026 | Candidate Milestone 5 baseline: statewide sector recovery as the benchmark | Statewide totals include unassigned jobs | Milestone 4, Section 8 |
| Dec 14, 2026 | Milestone 5 task: estimate ln(jobs 2025 / jobs 2019) for 1,133 rankable locality-sectors | Matches the M4 recovery ratio; log treats gains and losses symmetrically | Milestone 5, Section 2 |
| Dec 14, 2026 | Partition: 20% of localities held out (seed 195, region-stratified), 5 grouped folds | Rows from one locality are related | Milestone 5, Section 4 |
| Dec 14, 2026 | Baselines B0 no change (MAE 0.197), B1 median (0.197), B2 sector benchmark (0.199) | B2 does not beat no change; most variation is local | Milestone 5, Section 6 |
| Dec 14, 2026 | M6 plan fixed: ridge M1 (sector+region), M2 (+size, flags); success = 0.010 lower MAE with CI below 0 | Set before development | Milestone 5, Sections 3, 7 |
| Dec 14, 2026 | Limitation: only 7 development and 2 holdout Northern Virginia localities | Low power for a regional claim | Milestone 5, Section 8 |
| Dec 14, 2026 | Milestone 6: ridge M1 (sector+region) and M2 (+size, flags) tested under the frozen M5 contract | Pre-specified plan | Milestone 6, Sections 2-3 |
| Dec 14, 2026 | Neither model met the boundary (gain about 0.002 vs 0.010 required); provisional selection B0, M1 kept for interpretation | Practically equivalent to no change | Milestone 6, Sections 4, 7 |
| Dec 14, 2026 | Holdout evaluated once (E5) after selection saved; all methods 0.212-0.216 MAE | Protects final evidence | Milestone 6, Section 4 |
| Dec 14, 2026 | Finding: no detectable Northern Virginia vs rest-of-state difference after sector; interval about +/-0.07 | Thin NoVA sample | Milestone 6, Section 6 |
| Dec 14, 2026 | Milestone 7: five pre-set analyses (comparison matrix, unassigned-jobs, threshold 50/200, pay SQ2, bias review) | Test whether the M6 null result holds | Milestone 7, Section 2 |
| Dec 14, 2026 | Region interval includes 0 in all runs; M1 never meets boundary; M6 selection stands | Decision rule set before running | Milestone 7, Section 4 |
| Dec 14, 2026 | Office-sector locality declines mostly reporting shifts (finance: state +2.7%, localities -12.2%, unassigned +253%) | A4 reconciliation | Milestone 7, Section 5 |
| Dec 14, 2026 | Smallest localities (all outside NoVA) have negative bias; region and place size cannot be separated | Bias review | Milestone 7, Section 6 |
| Dec 14, 2026 | Final anchor: B0 reference with M1 region effect for interpretation; descriptive conclusion | Complete evidence | Milestone 7, Section 7 |
| Dec 14, 2026 | Milestone 8: one integrated notebook from raw files to final figures; 24 reported numbers asserted | Final integration and reproducibility | Milestone 8, Sections 3-4 |
| Dec 14, 2026 | Clean-environment test passed (fresh venv, newer pandas/numpy) | Reproducibility audit | Milestone 8, Section 4 |
| Dec 14, 2026 | Requirements changed to minimum versions | Exact pins failed to install locally | correction_matrix.md C1 |
| Dec 14, 2026 | Final conclusion frozen: descriptive; no detectable regional gap after sector; office-sector declines mostly reporting; nominal pay ~30% | Complete evidence | Milestone 8, Section 3 |
