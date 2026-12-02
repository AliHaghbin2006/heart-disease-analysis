# Author: Ali Haghbin (AH)
# Date: 2026-05-21
# Description: Computes and saves descriptive statistics (min, max, mean, median, SD)
# for five heart disease variables.

from pathlib import Path
import pandas as pd
import numpy as np

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "heart.csv"
OUTPUT_PATH = BASE_DIR / "outputs" / "summary_statistics.csv"

df = pd.read_csv(DATA_PATH)

cols = ["age", "chol", "trestbps", "thalach", "target"]
data = df[cols]

stats = pd.DataFrame(
    {
        "Min": data.min(),
        "Max": data.max(),
        "Mean": data.mean().round(2),
        "Median": data.median(),
        "SD": data.std().round(2),
    }
)

stats.index.name = "Variable"

print("=" * 55)
print("        DESCRIPTIVE STATISTICS SUMMARY TABLE")
print("=" * 55)
print(stats.to_string())
print("=" * 55)

stats.to_csv(OUTPUT_PATH)
print(f"\nResults saved to: {OUTPUT_PATH}")
