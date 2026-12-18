
import pandas as pd
import os
import glob

# Get project folder location
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Set dataset folder path
data_folder = os.path.join(project_folder, "data", "raw")

# Load Fund Master
fund_files = glob.glob(
    os.path.join(data_folder, "*01_fund_master.csv")
)

# Load NAV History
nav_files = glob.glob(
    os.path.join(data_folder, "*02_nav_history.csv")
)

# Check whether files exist
if not fund_files:
    print("Error: Fund Master dataset not found!")

elif not nav_files:
    print("Error: NAV History dataset not found!")

else:
    fund_master = pd.read_csv(fund_files[0])
    nav_history = pd.read_csv(nav_files[0])

    print("AMFI CODE VALIDATION")
    print("=" * 50)

    # Convert codes to same data type
    fund_codes = set(
        fund_master["amfi_code"].dropna().astype(str)
    )

    nav_codes = set(
        nav_history["amfi_code"].dropna().astype(str)
    )

    # Compare codes
    matching_codes = fund_codes.intersection(nav_codes)
    missing_codes = fund_codes - nav_codes

    print("\nTotal Fund Master Codes:", len(fund_codes))
    print("Total NAV History Codes:", len(nav_codes))
    print("Matching AMFI Codes:", len(matching_codes))
    print("Missing AMFI Codes:", len(missing_codes))

    print("\nMatching Codes:")
    print(sorted(matching_codes))

    print("\nMissing Codes:")
    print(sorted(missing_codes))

    if len(missing_codes) == 0:
        print("\nAll AMFI Codes Validated Successfully!")
    else:
        print("\nSome AMFI Codes Not Found in NAV History!")

    print("\nValidation Completed!")

