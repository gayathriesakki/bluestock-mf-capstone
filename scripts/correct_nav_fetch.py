
import requests
import pandas as pd
import os
import time

# Get project folder location
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Output folder
output_folder = os.path.join(project_folder, "data", "raw")

schemes = {
    "SBI_Large_Cap": "119598",
    "ICICI_Large_Cap": "120586",
    "Nippon_Large_Cap": "118632",
    "Axis_Large_Cap": "120465",
    "Kotak_Large_Cap": "120152"
}

os.makedirs(output_folder, exist_ok=True)

print("Fetching Correct Mutual Fund NAV Data...")

for fund_name, scheme_code in schemes.items():

    try:
        url = f"https://api.mfapi.in/mf/{scheme_code}"

        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()

        actual_name = data["meta"]["scheme_name"]

        print("\nFund:", actual_name)
        print("Scheme Code:", scheme_code)

        df = pd.DataFrame(data["data"])
        df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

        # Save using a new filename to protect existing CSV files
        output_file = os.path.join(
            output_folder,
            f"updated_{fund_name}_nav.csv"
        )

        df.to_csv(output_file, index=False)

        print("Total Records:", len(df))
        print("Saved:", output_file)

        time.sleep(2)

    except Exception as e:
        print("Error:", fund_name, e)

print("\nNAV Fetching Completed!")

