# Heart Disease Statistical Analysis

Statistical analysis and visualization of the classic Heart Disease dataset (`heart.csv`, 1026 records).

Variables studied: `age`, `chol` (cholesterol), `trestbps` (resting blood pressure),
`thalach` (max heart rate achieved), `target` (0 = no disease, 1 = disease).

## Project structure

```text
heart-disease-analysis/
├── data/
│   └── heart.csv              # main dataset
├── src/
│   ├── 01_summary_stats.py        # min, max, mean, median, SD
│   ├── 02_histograms.py           # univariate histograms
│   ├── 03_boxplots.py             # univariate boxplots
│   ├── 04_ttest.py                # independent samples t-test (0 vs 1)
│   ├── 05_bivariate_boxplot.py     # grouped boxplots by target
│   └── 06_bivariate_histogram.py   # grouped histograms by target
├── outputs/
│   ├── summary_statistics.csv
│   ├── ttest_results.csv
│   └── figures/
│       ├── histograms.png
│       ├── boxplots.png
│       ├── bivariate_boxplots.png
│       └── grouped_histograms_split.png
├── report/
│   └── report.pdf             # full report
├── requirements.txt
└── README.md
```

## Setup

```bash
# 1. clone the repo
git clone <your-repo-url>
cd heart-disease-analysis

# 2. (optional) create virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
# source .venv/bin/activate

# 3. install dependencies
pip install -r requirements.txt
```

## How to run

Run from the project root:

```bash
python src/01_summary_stats.py
python src/02_histograms.py
python src/03_boxplots.py
python src/04_ttest.py
python src/05_bivariate_boxplot.py
python src/06_bivariate_histogram.py
```

Results are saved automatically in `outputs/` and `outputs/figures/`.

## Results (summary)

Descriptive statistics and t-test results are in:

- `outputs/summary_statistics.csv`
- `outputs/ttest_results.csv`

All four tested variables (`age`, `chol`, `trestbps`, `thalach`) show a
statistically significant difference between the disease and no-disease groups (p < 0.05).

## Author

Ali Haghbin (AH) — 2026
