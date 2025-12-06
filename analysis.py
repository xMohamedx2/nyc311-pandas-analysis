print(">>> RUNNING ANALYSIS.PY <<<")

from pathlib import Path
import pandas as pd

# ---------- Paths ----------
DATA_PATH = Path("data/nyc_311.csv")  # change if your file has a different name
OUTPUTS_DIR = Path("outputs")
OUTPUTS_DIR.mkdir(exist_ok=True)

# ---------- Load data ----------
print("Loading data...")
df = pd.read_csv(
    DATA_PATH,
    low_memory=False,
    parse_dates=["Created Date", "Closed Date"],
    # Your dates look like "2015-12-31 23:59:45"
    date_format="%Y-%m-%d %H:%M:%S",
)

print("Rows:", len(df))
print("Columns:", df.columns.tolist()[:20], "...")  # preview some column names

# ---------- Inspect date range ----------
if "Created Date" in df.columns:
    print("\nCreated Date sample:", df["Created Date"].head())
    if pd.api.types.is_datetime64_any_dtype(df["Created Date"]):
        print("Min Created Date:", df["Created Date"].min())
        print("Max Created Date:", df["Created Date"].max())
        print("Year counts:")
        print(df["Created Date"].dt.year.value_counts().sort_index())

# ---------- Keep only useful columns ----------
cols_we_want = [
    "Unique Key",
    "Created Date",
    "Closed Date",
    "Complaint Type",
    "Descriptor",
    "Agency",
    "Borough",
    "Incident Zip",
    "Latitude",
    "Longitude",
]
available_cols = [c for c in cols_we_want if c in df.columns]
df = df[available_cols].copy()

# Drop rows without a complaint type
df = df.dropna(subset=["Complaint Type"], how="any")

# ---------- Year handling & 'recent' slice ----------
if "Created Date" in df.columns and pd.api.types.is_datetime64_any_dtype(df["Created Date"]):
    df["year"] = df["Created Date"].dt.year
else:
    df["year"] = pd.NA

period_label = "all_years"

if df["year"].notna().any():
    min_year = int(df["year"].min())
    max_year = int(df["year"].max())

    # Use last 5 years if there are that many years, otherwise use full range
    if max_year - min_year >= 4:
        recent_threshold = max_year - 4
    else:
        recent_threshold = min_year

    recent = df[df["year"].ge(recent_threshold)].copy()
    period_label = f"{recent_threshold}_{max_year}"
    print(f"\nUsing data from {recent_threshold} to {max_year}")
else:
    recent = df.copy()
    print("\nCould not determine years – using all data")

print("Recent rows:", len(recent))

# ---------- Analysis 1: Top 10 complaint types ----------
top_complaints = (
    recent["Complaint Type"]
    .value_counts()
    .head(10)
)

print(f"\nTop 10 complaint types ({period_label}):")
print(top_complaints)

top_complaints.to_csv(
    OUTPUTS_DIR / f"top_complaints_{period_label}.csv",
    header=["count"]
)

# ---------- Analysis 2: Complaints by borough ----------
if "Borough" in recent.columns:
    complaints_by_borough = (
        recent.groupby("Borough")["Complaint Type"]
        .count()
        .sort_values(ascending=False)
    )

    print(f"\nComplaints by borough ({period_label}):")
    print(complaints_by_borough)

    complaints_by_borough.to_csv(
        OUTPUTS_DIR / f"complaints_by_borough_{period_label}.csv",
        header=["count"]
    )
else:
    print("\nColumn 'Borough' not found, skipping borough analysis.")

print("\nDone. Results saved in 'outputs/'")
