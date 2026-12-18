
import requests
import pandas as pd
import os

# Get project folder location
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Output folder
output_folder = os.path.join(project_folder, "data", "raw")

# Mutual Fund API
scheme_code = "125497"
url = f"https://api.mfapi.in/mf/{scheme_code}"

print("Fetching Mutual Fund NAV Data...")

try:
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()

    # Get scheme details
    scheme_name = data["meta"]["scheme_name"]

    print("\nScheme Code:", scheme_code)
    print("Actual Scheme Name:", scheme_name)

    # Convert NAV data into DataFrame
    df = pd.DataFrame(data["data"])

    # Convert NAV to numeric
    df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

    # Save with correct filename
    output_file = os.path.join(
        output_folder,
        f"mfapi_{scheme_code}_nav.csv"
    )

    df.to_csv(output_file, index=False)

    print("\nNAV Data Fetched Successfully!")
    print("Total Records:", len(df))
    print("\nFirst 5 Records:")
    print(df.head())

    print("\nSaved File:", output_file)

except requests.exceptions.RequestException as e:
    print("\nAPI Connection Error:", e)

except Exception as e:
    print("\nError:", e)

