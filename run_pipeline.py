
"""Master execution script for Bluestock MF Analytics Platform."""

import sqlite3
import subprocess
import sys
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent
DB_PATH = PROJECT_DIR / "bluestock_mf.db"


def run_script(script_name):
    """Execute a project script from the project root."""
    script_path = PROJECT_DIR / script_name

    if not script_path.exists():
        raise FileNotFoundError(f"Script not found: {script_name}")

    print(f"\nRunning {script_name}...")
    subprocess.run(
        [sys.executable, str(script_path)],
        cwd=PROJECT_DIR,
        check=True
    )


def verify_database():
    """Check database integrity and important table records."""
    with sqlite3.connect(DB_PATH) as conn:
        result = conn.execute("PRAGMA integrity_check").fetchone()[0]

        if result != "ok":
            raise RuntimeError(f"Database integrity failed: {result}")

        print("\nDatabase Integrity:", result)

        tables = [
            "dim_fund",
            "fact_nav",
            "fact_transactions",
            "fact_aum",
            "fact_scheme_performance"
        ]

        print("\nDatabase Record Counts:")

        for table in tables:
            count = conn.execute(
                f"SELECT COUNT(*) FROM {table}"
            ).fetchone()[0]

            print(f"{table}: {count}")


def main():
    """Run the database pipeline safely."""
    print("=" * 55)
    print("BLUESTOCK MUTUAL FUND ANALYTICS PIPELINE")
    print("=" * 55)

    if not DB_PATH.exists():
        print("\nDatabase not found. Starting database creation...")
        run_script("create_database.py")
        run_script("load_data.py")

    else:
        print("\nExisting database detected.")
        print("Skipping data loading to prevent duplicate records.")

    run_script("verify_database.py")
    verify_database()

    print("\nPIPELINE COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"\nPIPELINE FAILED: {error}")
        sys.exit(1)
