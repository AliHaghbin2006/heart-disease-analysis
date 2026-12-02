# ❤️ Heart Disease — Statistical Analysis

> Descriptive statistics, visualization & hypothesis testing on the classic Heart dataset (1026 patients)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-2.0-150458?logo=pandas&logoColor=white)
![matplotlib](https://img.shields.io/badge/matplotlib-3.7-orange?logoColor=white)
![scipy](https://img.shields.io/badge/scipy-1.11-blue?logo=scipy&logoColor=white)
![Status](https://img.shields.io/badge/status-complete-success)

**Variables:** `age` · `chol` (cholesterol) · `trestbps` (resting BP) · `thalach` (max heart rate) · `target` (0 = healthy, 1 = disease)

---

## ✨ What this project does

| Step | Script | Output |
|------|--------|--------|
| 1️⃣ Descriptive stats | `src/01_summary_stats.py` | `outputs/summary_statistics.csv` — min, max, mean, median, SD |
| 2️⃣ Distributions | `src/02_histograms.py` | `outputs/figures/histograms.png` |
| 3️⃣ Outliers & spread | `src/03_boxplots.py` | `outputs/figures/boxplots.png` |
| 4️⃣ Hypothesis test | `src/04_ttest.py` | `outputs/ttest_results.csv` — independent t-test (0 vs 1) |
| 5️⃣ Group comparison | `src/05_bivariate_boxplot.py` | `outputs/figures/bivariate_boxplots.png` |
| 6️⃣ Group comparison | `src/06_bivariate_histogram.py` | `outputs/figures/grouped_histograms_split.png` |

---

## 📊 Results at a glance

### Descriptive statistics

| Variable | Min | Max | Mean | Median | SD |
|----------|-----|-----|------|--------|----|
| age | 29 | 77 | 54.43 | 56.0 | 9.07 |
| chol | 126 | 564 | 246.0 | 240.0 | 51.59 |
| trestbps | 94 | 200 | 131.61 | 130.0 | 17.52 |
| thalach | 71 | 202 | 149.11 | 152.0 | 23.01 |

### T-Test (No Disease vs Disease)

| Variable | T-statistic | P-value | Significant (p < 0.05) |
|----------|-------------|---------|------------------------|
| age | 7.54 | < 0.0001 | ✅ Yes |
| chol | 3.21 | 0.0014 | ✅ Yes |
| trestbps | 4.48 | < 0.0001 | ✅ Yes |
| thalach | -14.93 | < 0.0001 | ✅ Yes |

> **Finding:** all four variables differ significantly between the two groups. The biggest gap is in `thalach` — healthy people reach a much higher max heart rate.

---

## 🖼️ Visualizations

### Histograms — distribution of each variable
![Histograms](outputs/figures/histograms.png)

### Boxplots — spread & outliers
![Boxplots](outputs/figures/boxplots.png)

### Bivariate boxplots — Disease vs Healthy
![Bivariate boxplots](outputs/figures/bivariate_boxplots.png)

### Grouped histograms — 0 vs 1 side by side
![Grouped histograms](outputs/figures/grouped_histograms_split.png)

Full report (PDF): [`report/report.pdf`](report/report.pdf)

---

## 🗂️ Project structure

```text
heart-disease-analysis/
├── 📁 data/
│   └── heart.csv                  # 1026 rows, single source of truth
├── 📁 src/
│   ├── 01_summary_stats.py
│   ├── 02_histograms.py
│   ├── 03_boxplots.py
│   ├── 04_ttest.py
│   ├── 05_bivariate_boxplot.py
│   └── 06_bivariate_histogram.py
├── 📁 outputs/
│   ├── summary_statistics.csv
│   ├── ttest_results.csv
│   └── figures/                   # 4 PNG charts
├── 📁 report/
│   └── report.pdf
├── requirements.txt
└── README.md
```

---

## 🚀 Quickstart

```bash
# 1. clone
git clone https://github.com/<YOUR-USERNAME>/heart-disease-analysis.git
cd heart-disease-analysis

# 2. environment (optional but recommended)
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
# source .venv/bin/activate

# 3. install
pip install -r requirements.txt

# 4. run all analyses (from project root)
python src/01_summary_stats.py
python src/02_histograms.py
python src/03_boxplots.py
python src/04_ttest.py
python src/05_bivariate_boxplot.py
python src/06_bivariate_histogram.py
```

All results regenerate automatically into `outputs/`.

---

## 🛠️ Tech stack

- **Python** + **pandas** + **numpy** — data wrangling & stats
- **matplotlib** — visualization
- **scipy.stats** — `ttest_ind` for hypothesis testing

---

## 👤 Author

**Ali Haghbin (AH)** — 2026

If you found this useful, ⭐ star the repo!
