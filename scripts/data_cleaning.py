print("SCRIPT STARTED")
import pandas as pd
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(exist_ok=True)
print("Cleaning NAV History...")

nav = pd.read_csv(
    RAW_DIR / "02_nav_history.csv"
)

nav["date"] = pd.to_datetime(
    nav["date"]
)

nav = nav.sort_values(
    ["amfi_code", "date"]
)

before = len(nav)

nav = nav.drop_duplicates()

after = len(nav)

print(
    f"Duplicates Removed: {before-after}"
)

nav = nav[nav["nav"] > 0]

nav["nav"] = (
    nav.groupby("amfi_code")["nav"]
    .ffill()
)

nav.to_csv(
    PROCESSED_DIR / "02_nav_history_clean.csv",
    index=False
)

print("NAV History Cleaned")
print("\nCleaning Investor Transactions...")

txn = pd.read_csv(
    RAW_DIR / "08_investor_transactions.csv"
)

txn["transaction_date"] = pd.to_datetime(
    txn["transaction_date"]
)

txn["transaction_type"] = (
    txn["transaction_type"]
    .str.strip()
    .str.title()
)

txn = txn[
    txn["amount_inr"] > 0
]

print(
    "KYC Values:"
)

print(
    txn["kyc_status"].unique()
)

txn.to_csv(
    PROCESSED_DIR /
    "08_investor_transactions_clean.csv",
    index=False
)

print(
    "Investor Transactions Cleaned"
)
print("\nCleaning Scheme Performance...")

perf = pd.read_csv(
    RAW_DIR /
    "07_scheme_performance.csv"
)

return_cols = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]

for col in return_cols:
    perf[col] = pd.to_numeric(
        perf[col],
        errors="coerce"
    )

invalid_expense = perf[
    (perf["expense_ratio_pct"] < 0.1)
    |
    (perf["expense_ratio_pct"] > 2.5)
]

print(
    f"Invalid Expense Ratios: {len(invalid_expense)}"
)

perf.to_csv(
    PROCESSED_DIR /
    "07_scheme_performance_clean.csv",
    index=False
)

print(
    "Scheme Performance Cleaned"
)
print("\nCopying Remaining Files...")

remaining = [
    "01_fund_master.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]

for file in remaining:

    df = pd.read_csv(
        RAW_DIR / file
    )

    output_name = (
        file.replace(
            ".csv",
            "_clean.csv"
        )
    )

    df.to_csv(
        PROCESSED_DIR /
        output_name,
        index=False
    )

print(
    "Remaining Files Copied"
)
print("\n=================================")
print("ALL DATASETS CLEANED SUCCESSFULLY")
print("Files saved in data/processed/")
print("=================================")