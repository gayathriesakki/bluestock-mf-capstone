import sqlite3

conn = sqlite3.connect("bluestock_mf.db")

descriptions = {
    "dim_fund": "Stores mutual fund scheme details.",
    "dim_investor": "Stores investor demographic and KYC details.",
    "dim_date": "Stores calendar date information.",
    "dim_month": "Stores year and month information.",
    "dim_fund_house": "Stores unique mutual fund house names.",
    "dim_stock": "Stores stock names, symbols and sectors.",
    "dim_benchmark": "Stores benchmark index names.",
    "fact_transactions": "Stores investor SIP, lumpsum and redemption transactions.",
    "fact_nav": "Stores daily Net Asset Value for mutual fund schemes.",
    "fact_aum": "Stores Assets Under Management by fund house.",
    "fact_monthly_sip_inflows": "Stores monthly SIP inflow statistics.",
    "fact_category_inflows": "Stores monthly inflows by fund category.",
    "fact_industry_folios": "Stores monthly mutual fund folio statistics.",
    "fact_portfolio_holdings": "Stores stocks held by mutual fund schemes.",
    "fact_scheme_performance": "Stores mutual fund scheme performance metrics.",
    "fact_benchmark_indices": "Stores daily benchmark index closing values."
}

lines = [
    "# Mutual Fund Analytics Platform",
    "",
    "## Data Dictionary",
    "",
    "Database: bluestock_mf.db",
    "",
    "This document describes the database tables and their columns.",
    ""
]

tables = conn.execute("""
SELECT name FROM sqlite_master
WHERE type = 'table' AND name NOT LIKE 'sqlite_%'
ORDER BY name
""").fetchall()

for (table,) in tables:
    lines.append("## " + table)
    lines.append("")
    lines.append(descriptions.get(table, "Database table."))
    lines.append("")
    lines.append("| Column | Data Type | Primary Key |")
    lines.append("|---|---|---|")

    columns = conn.execute(
        f"PRAGMA table_info({table})"
    ).fetchall()

    for col in columns:
        name = col[1]
        dtype = col[2]
        primary_key = "Yes" if col[5] else "No"
        lines.append(f"| {name} | {dtype} | {primary_key} |")

    lines.append("")

with open("data_dictionary.md", "w", encoding="utf-8") as file:
    file.write("\n".join(lines))

conn.close()

print("DATA DICTIONARY CREATED SUCCESSFULLY!")
print("Total tables documented:", len(tables))
print("File: data_dictionary.md")
