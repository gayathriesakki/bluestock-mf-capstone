import pandas as pd
import glob
import os

files = glob.glob("data/processed/*_cleaned.csv")

for file in sorted(files):
    df = pd.read_csv(file, nrows=5)
    print("\nDATASET:", os.path.basename(file))
    print("COLUMNS:")
    for col in df.columns:
        print("-", col, "|", df[col].dtype)

