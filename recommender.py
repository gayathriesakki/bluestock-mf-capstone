
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "data" / "processed" / "fund_master_cleaned.csv"

def recommend_funds(risk_preference, category=None):
    funds = pd.read_csv(DATA_PATH)

    result = funds[
        funds["risk_category"].str.lower()
        == risk_preference.lower()
    ]

    if category:
        result = result[
            result["category"].str.lower()
            == category.lower()
        ]

    return result[
        ["scheme_name", "category", "sub_category", "risk_category"]
    ].head(5)


if __name__ == "__main__":
    print("LOW RISK FUNDS")
    print(recommend_funds("Low"))

    print("\nMODERATE RISK FUNDS")
    print(recommend_funds("Moderate"))

    print("\nHIGH RISK FUNDS")
    print(recommend_funds("High"))
