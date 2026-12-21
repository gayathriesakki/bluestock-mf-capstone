import os
import glob
import pandas as pd

files = glob.glob("data/processed/*_cleaned.csv")

print("TOTAL CLEANED FILES:", len(files))
print("\nCLEANED DATASET DETAILS:\n")

for file in sorted(files):
    df = pd.read_csv(file)
    print("File:", os.path.basename(file))
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Missing Values:", df.isnull().sum().sum())
    print("-" * 40)

