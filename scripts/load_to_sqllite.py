from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine

BASE_DIR = Path(__file__).resolve().parent.parent

processed_dir = BASE_DIR / "data" / "processed"
db_dir = BASE_DIR / "data" / "db"

db_dir.mkdir(exist_ok=True)

db_path = db_dir / "bluestock_mf.db"

engine = create_engine(f"sqlite:///{db_path}")

files = {
    "fund_master": "01_fund_master_clean.csv",
    "nav_history": "02_nav_history_clean.csv",
    "aum_by_fund_house": "03_aum_by_fund_house_clean.csv",
    "monthly_sip_inflows": "04_monthly_sip_inflows_clean.csv",
    "category_inflows": "05_category_inflows_clean.csv",
    "industry_folio_count": "06_industry_folio_count_clean.csv",
    "scheme_performance": "07_scheme_performance_clean.csv",
    "investor_transactions": "08_investor_transactions_clean.csv",
    "portfolio_holdings": "09_portfolio_holdings_clean.csv",
    "benchmark_indices": "10_benchmark_indices_clean.csv"
}

for table_name, file_name in files.items():
    file_path = processed_dir / file_name

    if file_path.exists():
        df = pd.read_csv(file_path)

        df.to_sql(
            table_name,
            engine,
            if_exists="replace",
            index=False
        )

        print(f"Loaded {table_name}: {len(df)} rows")

print("\nDatabase Created Successfully")
print("Location:", db_path)