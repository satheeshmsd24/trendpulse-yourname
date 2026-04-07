task2_data_cleaning.py

# Import required libraries
import pandas as pd
import json
import os

# File path (adjust if needed)
INPUT_FILE = "data/trends_20260407.json"   # change date if required
OUTPUT_FILE = "data/cleaned_trends.csv"


def main():
    print("Loading JSON data...")

    # Load JSON file
    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error loading file: {e}")
        return

    # Convert to DataFrame
    df = pd.DataFrame(data)

    print(f"Original records: {len(df)}")

    # -------------------------------
    #  Data Cleaning Steps
    # -------------------------------

    # 1. Remove duplicates (based on post_id)
    df = df.drop_duplicates(subset=["post_id"])

    # 2. Handle missing values
    df["title"] = df["title"].fillna("No Title")
    df["author"] = df["author"].fillna("unknown")
    df["score"] = df["score"].fillna(0)
    df["num_comments"] = df["num_comments"].fillna(0)

    # 3. Convert data types
    df["score"] = df["score"].astype(int)
    df["num_comments"] = df["num_comments"].astype(int)

    # Convert date column to datetime
    df["collected_at"] = pd.to_datetime(df["collected_at"], errors="coerce")

    # 4. Remove invalid rows (if any)
    df = df.dropna(subset=["post_id", "category"])

    # 5. Standardize text (optional but good practice)
    df["category"] = df["category"].str.lower()

    print(f"Cleaned records: {len(df)}")

    # -------------------------------
    # Save to CSV
    # -------------------------------

    # Ensure data folder exists
    os.makedirs("data", exist_ok=True)

    try:
        df.to_csv(OUTPUT_FILE, index=False)
        print(f"Cleaned data saved to {OUTPUT_FILE}")
    except Exception as e:
        print(f"Error saving CSV: {e}")


if __name__ == "__main__":
    main()