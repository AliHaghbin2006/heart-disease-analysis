# Author: Ali Haghbin (AH)
# Date: 2026-05-26
# Description: Plots grouped histograms in separate subplots for each group
# to compare distributions of four heart disease variables.

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "heart.csv"
OUTPUT_PATH = BASE_DIR / "outputs" / "figures" / "grouped_histograms_split.png"

df = pd.read_csv(DATA_PATH)

cols = ["age", "chol", "trestbps", "thalach"]

fig, axes = plt.subplots(4, 2, figsize=(14, 18))

for i, col in enumerate(cols):
    group0 = df[df["target"] == 0][col]
    group1 = df[df["target"] == 1][col]

    axes[i, 0].hist(group0, bins=20, color="steelblue", edgecolor="black", alpha=0.8)
    axes[i, 0].set_title(f"{col} – No Disease (0)", fontsize=12, fontweight="bold")
    axes[i, 0].set_xlabel(col, fontsize=10)
    axes[i, 0].set_ylabel("Frequency", fontsize=10)
    axes[i, 0].grid(axis="y", linestyle="--", alpha=0.5)

    axes[i, 1].hist(group1, bins=20, color="tomato", edgecolor="black", alpha=0.8)
    axes[i, 1].set_title(f"{col} – Disease (1)", fontsize=12, fontweight="bold")
    axes[i, 1].set_xlabel(col, fontsize=10)
    axes[i, 1].set_ylabel("Frequency", fontsize=10)
    axes[i, 1].grid(axis="y", linestyle="--", alpha=0.5)

plt.suptitle("Grouped Histograms by Target (0 vs 1)", fontsize=15, fontweight="bold")
plt.tight_layout()
plt.savefig(OUTPUT_PATH, dpi=150, bbox_inches="tight")
plt.show()
print(f"Saved to {OUTPUT_PATH}")
