<div align="center">

# ❤️ Heart Disease Statistical Analysis

### From Raw Data → Insights: Distributions, Outliers & Hypothesis Testing

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![pandas](https://img.shields.io/badge/pandas-2.0-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org)
[![matplotlib](https://img.shields.io/badge/matplotlib-charts-FF6F00?style=for-the-badge&logoColor=white)](https://matplotlib.org)
[![scipy](https://img.shields.io/badge/scipy-t--test-8CAAE6?style=for-the-badge&logoColor=white)](https://scipy.org)
[![Complete](https://img.shields.io/badge/Project-Complete-22c55e?style=for-the-badge)](https://github.com)

*1026 patients · 5 key variables · 6 scripts · 4 figures · 1 report*

[📊 Results](#-key-findings) · [🖼️ Figures](#️-visual-gallery) · [🚀 Quickstart](#-quickstart) · [📁 Structure](#️-project-structure)

</div>

---

## 📌 About

This project explores the classic **Heart Disease dataset** (`data/heart.csv`) to answer one question:

> *Do heart-related measurements really differ between healthy people and patients?*

What I did:
1. 📐 Computed descriptive statistics (min / max / mean / median / SD)
2. 📊 Visualized every variable with histograms & boxplots
3. 🧪 Ran **independent t-tests** (healthy vs disease)
4. 🔍 Compared groups side-by-side (bivariate analysis)

Variables: `age` · `chol` · `trestbps` · `thalach` · `target (0/1)`

---

## 📂 Dataset

| Column | Meaning | Unit / Values |
|--------|---------|---------------|
| `age` | Age | years (29–77) |
| `chol` | Serum cholesterol | mg/dl |
| `trestbps` | Resting blood pressure | mm Hg |
| `thalach` | Max heart rate achieved | bpm |
| `target` | Diagnosis | `0` = healthy · `1` = disease |

📄 Source file: [`data/heart.csv`](data/heart.csv) — 1026 rows, no missing values in studied columns.

---

## 🔬 Key findings

### 1. Descriptive statistics

| Variable | Min | Max | Mean | Median | SD |
|:---------|----:|----:|-----:|-------:|---:|
| age | 29 | 77 | **54.43** | 56.0 | 9.07 |
| chol | 126 | 564 | **246.0** | 240.0 | 51.59 |
| trestbps | 94 | 200 | **131.61** | 130.0 | 17.52 |
| thalach | 71 | 202 | **149.11** | 152.0 | 23.01 |

📁 Full table: [`outputs/summary_statistics.csv`](outputs/summary_statistics.csv)

### 2. Hypothesis testing — t-test (0 vs 1)

| Variable | T | p-value | Result |
|:---------|---:|:-------:|:------:|
| age | 7.54 | < 0.0001 | ✅ Significant |
| chol | 3.21 | 0.0014 | ✅ Significant |
| trestbps | 4.48 | < 0.0001 | ✅ Significant |
| thalach | **-14.93** | < 0.0001 | ✅ Significant |

> 💡 **Insight:** Every variable differs significantly. `thalach` has the largest gap — healthy people reach a much higher max heart rate, which makes clinical sense.

📁 Full table: [`outputs/ttest_results.csv`](outputs/ttest_results.csv)

---

## 🖼️ Visual gallery

<p align="center">
  <img src="outputs/figures/histograms.png" width="49%" alt="Histograms" />
  <img src="outputs/figures/boxplots.png" width="49%" alt="Boxplots" />
</p>
<p align="center"><i>Left: distributions · Right: spread & outliers</i></p>

<p align="center">
  <img src="outputs/figures/bivariate_boxplots.png" width="49%" alt="Bivariate boxplots" />
  <img src="outputs/figures/grouped_histograms_split.png" width="49%" alt="Grouped histograms" />
</p>
<p align="center"><i>Left: disease vs healthy boxplots · Right: grouped histograms (0 vs 1)</i></p>

📕 Full written report: [`report/report.pdf`](report/report.pdf)

---

## 🗂️ Project structure

```text
heart-disease-analysis/
├── 📁 data/              heart.csv — single source of truth
├── 📁 src/
│   ├── 01_summary_stats.py       → min, max, mean, median, SD
│   ├── 02_histograms.py          → univariate distributions
│   ├── 03_boxplots.py            → outliers & spread
│   ├── 04_ttest.py               → t-test 0 vs 1
│   ├── 05_bivariate_boxplot.py   → grouped boxplots
│   └── 06_bivariate_histogram.py → grouped histograms
├── 📁 outputs/
│   ├── summary_statistics.csv
│   ├── ttest_results.csv
│   └── figures/  4 PNGs
├── 📁 report/    report.pdf
├── requirements.txt
└── README.md
```

---

## 🚀 Quickstart

```bash
# clone
git clone https://github.com/<YOUR-USERNAME>/heart-disease-analysis.git
cd heart-disease-analysis

# env (recommended)
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate

# install
pip install -r requirements.txt

# run (from project root)
python src/01_summary_stats.py
python src/02_histograms.py
python src/03_boxplots.py
python src/04_ttest.py
python src/05_bivariate_boxplot.py
python src/06_bivariate_histogram.py
```

Requirements: `pandas >= 2.0` · `matplotlib >= 3.7` · `scipy >= 1.11` · `numpy >= 1.24`

---

## 🛠️ Built with

<p>
  <img src="https://img.shields.io/badge/pandas-data_wrangling-150458?logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/numpy-stats-013243?logo=numpy&logoColor=white" />
  <img src="https://img.shields.io/badge/matplotlib-plots-FF6F00" />
  <img src="https://img.shields.io/badge/scipy-ttest_ind-8CAAE6" />
</p>

---

## 👤 Author

<div align="center">

**Ali Haghbin (AH)** — 2026

⭐ If you like this project, give it a star — it helps a lot!

</div>
