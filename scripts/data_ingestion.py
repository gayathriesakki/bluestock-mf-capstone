
import pandas as pd
import os

# Get the project folder location
project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Project data folder location
data_folder = os.path.join(project_folder, "data", "raw")

# Check whether folder exists
if not os.path.exists(data_folder):
    print("Error: Data folder not found!")
else:
    print("Starting Data Ingestion...")
    print("=" * 60)

    # Read all CSV files
    csv_files = [
        file for file in os.listdir(data_folder)
        if file.lower().endswith(".csv")
    ]

    print("Total CSV files found:", len(csv_files))

    for file in sorted(csv_files):
        file_path = os.path.join(data_folder, file)

        try:
            df = pd.read_csv(file_path)

            print("\nDataset Name:", file)
            print("Number of Rows and Columns:", df.shape)

            print("\nColumn Data Types:")
            print(df.dtypes)

            print("\nFirst 5 Rows:")
            print(df.head())

            print("\nMissing Values:")
            print(df.isnull().sum())

            print("=" * 60)

        except Exception as e:
            print("Error reading", file, ":", e)

    print("\nData Ingestion Completed!")

