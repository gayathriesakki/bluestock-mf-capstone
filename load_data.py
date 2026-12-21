import pandas as pd
import sqlite3
import os

DB = "bluestock_mf.db"
FOLDER = "data/processed"

def read_file(name):
    return pd.read_csv(os.path.join(FOLDER, name))

def clean_date(series):
    return pd.to_datetime(series, errors="coerce").dt.strftime("%Y-%m-%d")

conn = sqlite3.connect(DB)
conn.execute("PRAGMA foreign_keys = ON")

# Read all cleaned datasets
fund = read_file("fund_master_cleaned.csv")
invest = read_file("investor_transactions_cleaned.csv")
nav = read_file("nav_history_cleaned.csv")
aum = read_file("aum_by_fund_house_cleaned.csv")
sip = read_file("monthly_sip_inflows_cleaned.csv")
category = read_file("category_inflows_cleaned.csv")
folios = read_file("industry_folio_count_cleaned.csv")
holdings = read_file("portfolio_holdings_cleaned.csv")
performance = read_file("scheme_performance_cleaned.csv")
benchmark = read_file("benchmark_indices_cleaned.csv")

# Standardize date columns
invest["transaction_date"] = clean_date(invest["transaction_date"])
nav["date"] = clean_date(nav["date"])
aum["date"] = clean_date(aum["date"])
holdings["portfolio_date"] = clean_date(holdings["portfolio_date"])
benchmark["date"] = clean_date(benchmark["date"])

# Create date dimension
all_dates = pd.concat([
    invest["transaction_date"],
    nav["date"],
    aum["date"],
    holdings["portfolio_date"],
    benchmark["date"]
]).dropna().drop_duplicates()

dim_date = pd.DataFrame({"date_key": sorted(all_dates.unique())})
date_values = pd.to_datetime(dim_date["date_key"])
dim_date["year"] = date_values.dt.year
dim_date["month"] = date_values.dt.month
dim_date["day"] = date_values.dt.day

# Create month dimension
all_months = pd.concat([
    sip["month"],
    category["month"],
    folios["month"]
]).dropna().drop_duplicates()

dim_month = pd.DataFrame({"month_key": sorted(all_months.unique())})
month_values = pd.to_datetime(dim_month["month_key"], format="%Y-%m")
dim_month["year"] = month_values.dt.year
dim_month["month"] = month_values.dt.month

# Populate dimension tables
fund.to_sql("dim_fund", conn, if_exists="append", index=False)

investor_columns = [
    "investor_id", "state", "city", "city_tier",
    "age_group", "gender", "annual_income_lakh", "kyc_status"
]
dim_investor = invest[investor_columns].drop_duplicates(
    subset=["investor_id"], keep="first"
)
dim_investor.to_sql("dim_investor", conn, if_exists="append", index=False)

dim_date.to_sql("dim_date", conn, if_exists="append", index=False)
dim_month.to_sql("dim_month", conn, if_exists="append", index=False)

fund_houses = pd.concat([
    fund["fund_house"], aum["fund_house"]
]).dropna().drop_duplicates()

pd.DataFrame({"fund_house": sorted(fund_houses)}).to_sql(
    "dim_fund_house", conn, if_exists="append", index=False
)

dim_stock = holdings[["stock_symbol", "stock_name", "sector"]].drop_duplicates(
    subset=["stock_symbol"], keep="first"
)
dim_stock.to_sql("dim_stock", conn, if_exists="append", index=False)

dim_benchmark = benchmark[["index_name"]].drop_duplicates()
dim_benchmark.to_sql("dim_benchmark", conn, if_exists="append", index=False)

# Populate fact tables
invest[[
    "investor_id", "amfi_code", "transaction_date",
    "transaction_type", "amount_inr", "payment_mode"
]].to_sql("fact_transactions", conn, if_exists="append", index=False)

nav.to_sql("fact_nav", conn, if_exists="append", index=False)
aum.to_sql("fact_aum", conn, if_exists="append", index=False)
sip.to_sql("fact_monthly_sip_inflows", conn, if_exists="append", index=False)
category.to_sql("fact_category_inflows", conn, if_exists="append", index=False)
folios.to_sql("fact_industry_folios", conn, if_exists="append", index=False)

holdings.to_sql("fact_portfolio_holdings", conn, if_exists="append", index=False)

performance[[
    "amfi_code", "return_1yr_pct", "return_3yr_pct",
    "return_5yr_pct", "benchmark_3yr_pct", "alpha", "beta",
    "sharpe_ratio", "sortino_ratio", "std_dev_ann_pct",
    "max_drawdown_pct", "aum_crore", "expense_ratio_pct",
    "morningstar_rating", "risk_grade"
]].to_sql("fact_scheme_performance", conn, if_exists="append", index=False)

benchmark.to_sql("fact_benchmark_indices", conn, if_exists="append", index=False)

conn.commit()

print("ALL DATASETS LOADED SUCCESSFULLY!")
print("\nROW COUNTS:")

tables = [
    "dim_fund", "dim_investor", "dim_date", "dim_month",
    "dim_fund_house", "dim_stock", "dim_benchmark",
    "fact_transactions", "fact_nav", "fact_aum",
    "fact_monthly_sip_inflows", "fact_category_inflows",
    "fact_industry_folios", "fact_portfolio_holdings",
    "fact_scheme_performance", "fact_benchmark_indices"
]

for table in tables:
    count = conn.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]
    print(table, ":", count)

conn.close()
