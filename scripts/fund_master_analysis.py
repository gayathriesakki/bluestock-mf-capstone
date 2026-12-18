
import pandas as pd
import glob

files = glob.glob("../data/raw/*01_fund_master.csv")
df = pd.read_csv(files[0])

print("FUND MASTER ANALYSIS")
print("=" * 50)

# Unique Fund Houses
print("\n1. UNIQUE FUND HOUSES")
print("Total Fund Houses:", df["fund_house"].nunique())
print(df["fund_house"].unique())

# Fund Categories
print("\n2. FUND CATEGORIES")
print(df["category"].value_counts())

# Fund Subcategories
print("\n3. FUND SUBCATEGORIES")
print(df["sub_category"].value_counts())

# Risk Categories
print("\n4. RISK CATEGORIES")
print(df["risk_category"].value_counts())

print("\nAnalysis Completed Successfully!")
