# Author: Ali Haghbin (AH)
# Date: 2026-05-24
# Description: Performs independent samples t-test to compare heart disease
# variables between disease and no-disease groups.

from pathlib import Path
import pandas as pd
from scipy import stats

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "heart.csv"
OUTPUT_PATH = BASE_DIR / "outputs" / "ttest_results.csv"

df = pd.read_csv(DATA_PATH)

cols = ["age", "chol", "trestbps", "thalach"]

group0 = df[df["target"] == 0]
group1 = df[df["target"] == 1]

results = []

for col in cols:
    t_stat, p_value = stats.ttest_ind(group0[col], group1[col])
    results.append(
        {
            "Variable": col,
            "T-Statistic": round(t_stat, 4),
            "P-Value": round(p_value, 4),
            "Significant (p<0.05)": "Yes" if p_value < 0.05 else "No",
        }
    )

results_df = pd.DataFrame(results)
results_df.set_index("Variable", inplace=True)

print("=" * 60)
print("         INDEPENDENT SAMPLES T-TEST RESULTS")
print("         (Group 0: No Disease | Group 1: Disease)")
print("=" * 60)
print(results_df.to_string())
print("=" * 60)

results_df.to_csv(OUTPUT_PATH)
print(f"\nSaved to {OUTPUT_PATH}")
