"""CSC 195 Milestone 2: limited feasibility screen for BLS QCEW annual averages.

Run from the project folder after placing the official QCEW annual "By Area"
CSV files for Virginia localities in data/raw/<year>/ (one folder per year).

    python screen.py

The script only checks structure, size and suppression. It prints counts and
shares, never row-level values, and it does not clean or analyze the data.
Output is also written to screen_output.txt for the repository.
"""
from pathlib import Path
import sys
import pandas as pd

RAW = Path("data/raw")
YEARS = range(2019, 2026)
EXPECTED_COLS = [
    "area_fips", "own_code", "industry_code", "agglvl_code", "size_code",
    "year", "qtr", "disclosure_code", "annual_avg_estabs_count",
    "annual_avg_emplvl", "total_annual_wages", "avg_annual_pay",
]
NOVA = {"51013", "51059", "51107", "51153", "51510",
        "51600", "51610", "51683", "51685"}  # GO Virginia Region 7

lines = []
def out(s=""):
    print(s)
    lines.append(str(s))

frames = []
for y in YEARS:
    files = sorted((RAW / str(y)).glob("*.csv"))
    out(f"{y}: {len(files)} CSV files found")
    for f in files:
        df = pd.read_csv(f, dtype=str)
        df["source_file"] = f.name
        frames.append(df)

if not frames:
    sys.exit("No CSV files found under data/raw/<year>/")

raw = pd.concat(frames, ignore_index=True)
out(f"\nAll files combined: {len(raw):,} rows, {raw.shape[1]} columns")
missing = [c for c in EXPECTED_COLS if c not in raw.columns]
out(f"Expected fields missing: {missing or 'none'}")

va = raw[raw["area_fips"].str.startswith("51")
         & ~raw["area_fips"].isin(["51000", "51999"])].copy()
sub = va[(va["own_code"] == "5") & (va["agglvl_code"] == "74")]
out(f"Virginia locality rows: {len(va):,}")
out(f"Private, NAICS-sector rows (own_code 5, agglvl 74): {len(sub):,}")
nova_n = sub.loc[sub["area_fips"].isin(NOVA), "area_fips"].nunique()
out(f"Distinct localities: {sub['area_fips'].nunique()} (Northern Virginia: {nova_n} of 9)")
out(f"Distinct sectors: {sub['industry_code'].nunique()}")

dup = sub.duplicated(["area_fips", "industry_code", "year"]).sum()
out(f"Duplicate locality-sector-year keys: {dup}")

out("\nShare of locality-sector cells marked not disclosed (N), by year:")
supp = (sub.assign(n=sub["disclosure_code"].fillna("").str.strip() == "N")
           .groupby("year")["n"].mean())
for yr, share in supp.items():
    out(f"  {yr}: {share:.1%}")

sub = sub.assign(N=sub["disclosure_code"].fillna("").str.strip() == "N",
                 region=sub["area_fips"].isin(NOVA).map({True: "NoVA", False: "Rest"}))
out("\nSuppressed share by region and year:")
out(sub.groupby(["year", "region"])["N"].mean().unstack().round(3).to_string())

for col in ["annual_avg_emplvl", "avg_annual_pay"]:
    vals = pd.to_numeric(sub[col], errors="coerce")
    out(f"{col}: non-numeric {vals.isna().sum()}, zero {int((vals == 0).sum())}, "
        f"zero and suppressed {int(((vals == 0) & sub['N']).sum())}")

# Share of each region's private employment that sits in published sector cells
tot = va[(va["own_code"] == "5") & (va["agglvl_code"] == "71")].copy()
tot["region"] = tot["area_fips"].isin(NOVA).map({True: "NoVA", False: "Rest"})
tot["e"] = pd.to_numeric(tot["annual_avg_emplvl"])
pub = sub[~sub["N"]].assign(e=pd.to_numeric(sub["annual_avg_emplvl"]))
cov = pub.groupby(["year", "region"])["e"].sum() / tot.groupby(["year", "region"])["e"].sum()
out("\nShare of private employment covered by published sector cells:")
out(cov.unstack().round(3).to_string())

Path("screen_output.txt").write_text("\n".join(lines) + "\n")
out("\nSaved summary to screen_output.txt")
