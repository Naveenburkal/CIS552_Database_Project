import pandas as pd
import matplotlib.pyplot as plt
import os

# Load result files
raw_df = pd.read_csv("../results/raw_query_results.csv")
norm_df = pd.read_csv("../results/normalized_query_results.csv")

# Convert execution times to float
raw_df["median_seconds"] = raw_df["median_seconds"].astype(float)
norm_df["median_seconds"] = norm_df["median_seconds"].astype(float)

# Ensure size is numeric
raw_df["size_mb"] = raw_df["size_mb"].astype(int)

# Queries
queries = ["Q1", "Q2", "Q3", "Q4", "Q5"]

# Create plots folder if not exists
os.makedirs("../plots", exist_ok=True)

for q in queries:
    # Raw data for this query
    raw_q = raw_df[raw_df["query"] == q].sort_values("size_mb")

    # Normalized data (only one point: 100MB)
    norm_q = norm_df[norm_df["query"] == q]

    plt.figure(figsize=(6, 4))

    # Plot raw data
    plt.plot(
        raw_q["size_mb"],
        raw_q["median_seconds"],
        marker="o",
        label="Raw (Non-Normalized)"
    )

    # Plot normalized point
    plt.scatter(
        [100],
        norm_q["median_seconds"],
        marker="X",
        s=100,
        label="Normalized (100MB)"
    )

    plt.xlabel("Dataset Size (MB)")
    plt.ylabel("Median Execution Time (seconds)")
    plt.title(f"Query {q}: Raw vs Normalized Performance")
    plt.legend()
    plt.grid(True)

    # Save plot
    out_path = f"../plots/{q}_comparison.png"
    plt.savefig(out_path)
    plt.close()

    print(f"Saved: {out_path}")
