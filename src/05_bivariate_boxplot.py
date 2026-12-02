# Author: Ali Haghbin (AH)
# Date: 2026-05-25
# Description: Plots grouped boxplots to compare age, chol, trestbps, and thalach
# between heart disease and no-disease groups.

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "heart.csv"
OUTPUT_PATH = BASE_DIR / "outputs" / "figures" / "bivariate_boxplots.png"

df = pd.read_csv(DATA_PATH)

cols = ["age", "chol", "trestbps", "thalach"]

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
axes = axes.flatten()

for i, col in enumerate(cols):
    group0 = df[df["target"] == 0][col]
    group1 = df[df["target"] == 1][col]

    bp = axes[i].boxplot(
        [group0, group1],
        patch_artist=True,
        medianprops=dict(color="black", linewidth=2),
        whiskerprops=dict(linewidth=1.5),
        capprops=dict(linewidth=1.5),
        flierprops=dict(marker="o", markersize=5),
    )

    bp["boxes"][0].set_facecolor("steelblue")
    bp["boxes"][0].set_alpha(0.8)
    bp["boxes"][1].set_facecolor("tomato")
    bp["boxes"][1].set_alpha(0.8)

    axes[i].set_title(f"{col} by Target", fontsize=13, fontweight="bold")
    axes[i].set_xticks([1, 2])
    axes[i].set_xticklabels(["No Disease (0)", "Disease (1)"], fontsize=11)
    axes[i].set_ylabel(col, fontsize=11)
    axes[i].grid(axis="y", linestyle="--", alpha=0.5)

plt.suptitle("Bivariate Analysis – Variables vs Target", fontsize=15, fontweight="bold")
plt.tight_layout()
plt.savefig(OUTPUT_PATH, dpi=150, bbox_inches="tight")
plt.show()
print(f"Saved to {OUTPUT_PATH}")
