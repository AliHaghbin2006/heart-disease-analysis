# Author: Ali Haghbin (AH)
# Date: 2026-05-22
# Description: Plots and saves boxplots to visualize the spread and outliers
# of five heart disease variables.

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "heart.csv"
OUTPUT_PATH = BASE_DIR / "outputs" / "figures" / "boxplots.png"

df = pd.read_csv(DATA_PATH)

cols = ["age", "chol", "trestbps", "thalach", "target"]
data = df[cols]

fig, axes = plt.subplots(2, 3, figsize=(15, 10))
axes = axes.flatten()

colors = ["steelblue", "tomato", "mediumseagreen", "mediumpurple", "orange"]

for i, col in enumerate(cols):
    axes[i].boxplot(
        data[col],
        patch_artist=True,
        boxprops=dict(facecolor=colors[i], alpha=0.8),
        medianprops=dict(color="black", linewidth=2),
        whiskerprops=dict(linewidth=1.5),
        capprops=dict(linewidth=1.5),
        flierprops=dict(marker="o", markerfacecolor=colors[i], markersize=5),
    )
    axes[i].set_title(f"Boxplot of {col}", fontsize=13, fontweight="bold")
    axes[i].set_ylabel(col, fontsize=11)
    axes[i].grid(axis="y", linestyle="--", alpha=0.5)

axes[5].set_visible(False)

plt.suptitle(
    "Descriptive Statistics – Boxplots", fontsize=15, fontweight="bold", y=1.02
)
plt.tight_layout()
plt.savefig(OUTPUT_PATH, dpi=150, bbox_inches="tight")
plt.show()
print(f"Saved to {OUTPUT_PATH}")
