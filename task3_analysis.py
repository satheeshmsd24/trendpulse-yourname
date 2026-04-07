task3_analysis.py

# Import libraries
import pandas as pd
import numpy as np
import os

INPUT_FILE = "data/cleaned_trends.csv"


def main():
    print("Loading cleaned data...")

    # Check file exists
    if not os.path.exists(INPUT_FILE):
        print("CSV file not found. Run Task 2 first.")
        return

    # Load data
    df = pd.read_csv(INPUT_FILE)

    print(f"Total records: {len(df)}")

    # -------------------------------
    # 🔹 Basic Info
    # -------------------------------
    print("\nDataset Info:")
    print(df.info())

    # -------------------------------
    # 🔹 Category Distribution
    # -------------------------------
    print("\nStories per category:")
    category_counts = df["category"].value_counts()
    print(category_counts)

    # -------------------------------
    # 🔹 Average Score per Category
    # -------------------------------
    print("\nAverage score per category:")
    avg_score = df.groupby("category")["score"].mean()
    print(avg_score)

    # -------------------------------
    # 🔹 Top 5 Stories by Score
    # -------------------------------
    print("\nTop 5 stories by score:")
    top_stories = df.sort_values(by="score", ascending=False).head(5)
    print(top_stories[["title", "category", "score"]])

    # -------------------------------
    # 🔹 Most Commented Stories
    # -------------------------------
    print("\nTop 5 most commented stories:")
    top_comments = df.sort_values(by="num_comments", ascending=False).head(5)
    print(top_comments[["title", "num_comments"]])

    # -------------------------------
    # 🔹 NumPy Analysis
    # -------------------------------
    print("\nNumPy Insights:")

    scores = df["score"].values

    print(f"Mean score: {np.mean(scores):.2f}")
    print(f"Median score: {np.median(scores):.2f}")
    print(f"Max score: {np.max(scores)}")
    print(f"Min score: {np.min(scores)}")

    # -------------------------------
    # 🔹 Add New Column (Score Level)
    # -------------------------------
    def score_label(score):
        if score > 500:
            return "High"
        elif score > 200:
            return "Medium"
        else:
            return "Low"

    df["score_level"] = df["score"].apply(score_label)

    print("\nScore level distribution:")
    print(df["score_level"].value_counts())

    # -------------------------------
    #  Save analyzed data
    # -------------------------------
    output_file = "data/analyzed_trends.csv"
    df.to_csv(output_file, index=False)

    print(f"\nAnalysis complete. Saved to {output_file}")


if __name__ == "__main__":
    main()