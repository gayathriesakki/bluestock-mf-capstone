import pandas as pd
import glob
import os

os.makedirs("data/processed", exist_ok=True)

files = {
    "01_fund_master.csv": "fund_master_cleaned.csv",
    "03_aum_by_fund_house.csv": "aum_by_fund_house_cleaned.csv",
    "04_monthly_sip_inflows.csv": "monthly_sip_inflows_cleaned.csv",
    "05_category_inflows.csv": "category_inflows_cleaned.csv",
    "06_industry_folio_count.csv": "industry_folio_count_cleaned.csv",
    "09_portfolio_holdings.csv": "portfolio_holdings_cleaned.csv",
    "10_benchmark_indices.csv": "benchmark_indices_cleaned.csv"
}

for source, output in files.items():
    matches = glob.glob("data/raw/*" + source)

    if not matches:
        print("FILE NOT FOUND:", source)
        continue

    df = pd.read_csv(matches[0])
    df = df.drop_duplicates()

    for col in df.columns:
        if col in ["date", "launch_date", "portfolio_date"]:
            df[col] = pd.to_datetime(df[col], errors="coerce").dt.strftime("%Y-%m-%d")

        elif col == "month":
            df[col] = pd.to_datetime(
                df[col], format="%Y-%m", errors="coerce"
            ).dt.strftime("%Y-%m")

    output_path = os.path.join("data/processed", output)
    df.to_csv(output_path, index=False)

    print("Cleaned:", output)
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Missing values:", df.isnull().sum().sum())
    print("-" * 40)

print("REMAINING 7 DATASETS CLEANING COMPLETED!")
