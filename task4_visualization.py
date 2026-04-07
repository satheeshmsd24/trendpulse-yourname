task4_visualization.py
# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import os

INPUT_FILE = "data/analyzed_trends.csv"


def main():
    print("Loading analyzed data...")

    # Check file exists
    if not os.path.exists(INPUT_FILE):
        print("File not found. Run Task 3 first.")
        return

    df = pd.read_csv(INPUT_FILE)

    # -------------------------------
    #  1. Category Distribution
    # -------------------------------
    category_counts = df["category"].value_counts()

    plt.figure()
    category_counts.plot(kind="bar")
    plt.title("Number of Stories per Category")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("data/category_distribution.png")
    plt.show()

    # -------------------------------
    #  2. Average Score by Category
    # -------------------------------
    avg_score = df.groupby("category")["score"].mean()

    plt.figure()
    avg_score.plot(kind="bar")
    plt.title("Average Score by Category")
    plt.xlabel("Category")
    plt.ylabel("Average Score")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("data/avg_score.png")
    plt.show()

    # -------------------------------
    #  3. Score vs Comments (Scatter)
    # -------------------------------
    plt.figure()
    plt.scatter(df["score"], df["num_comments"])
    plt.title("Score vs Number of Comments")
    plt.xlabel("Score")
    plt.ylabel("Comments")
    plt.tight_layout()
    plt.savefig("data/score_vs_comments.png")
    plt.show()

    # -------------------------------
    # 4. Score Level Distribution
    # -------------------------------
    score_level_counts = df["score_level"].value_counts()

    plt.figure()
    score_level_counts.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Score Level Distribution")
    plt.ylabel("")  # cleaner look
    plt.tight_layout()
    plt.savefig("data/score_level_distribution.png")
    plt.show()

    print("\nAll visualizations saved in 'data/' folder.")


if __name__ == "__main__":
    main()