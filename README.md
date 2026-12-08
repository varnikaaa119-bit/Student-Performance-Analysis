# Student Performance Analysis

[![Notebook validation](https://github.com/varnikaaa119-bit/Student-Performance-Analysis/actions/workflows/notebook-validation.yml/badge.svg?branch=main)](https://github.com/varnikaaa119-bit/Student-Performance-Analysis/actions/workflows/notebook-validation.yml)\n[![Project integrity](https://github.com/varnikaaa119-bit/Student-Performance-Analysis/actions/workflows/quality.yml/badge.svg?branch=main)](https://github.com/varnikaaa119-bit/Student-Performance-Analysis/actions/workflows/quality.yml)

A data analysis and machine learning project that explores student assessment results and predicts mathematics scores using demographic, learning-related, reading, and writing features.

## Project overview

This repository contains an end-to-end workflow:
1. Dataset inspection and data-quality checks.
2. Exploratory data analysis (EDA) and visualizations.
3. Feature creation for total and average subject scores.
4. Regression modelling with Linear Regression and Random Forest.
5. Model evaluation using MAE, MSE, RMSE, and R².
6. A consolidated report notebook with reproducible analysis and findings.

## Dataset

The included CSV contains **1,000 records and 8 original columns**.

| Column | Type | Description |
|---|---|---|
| `gender` | Categorical | Student gender category |
| `race_ethnicity` | Categorical | Student group category |
| `parental_level_of_education` | Categorical | Parent/guardian education category |
| `lunch` | Categorical | Standard or free/reduced lunch category |
| `test_preparation_course` | Categorical | Completed or none |
| `math_score` | Numerical | Mathematics assessment score |
| `reading_score` | Numerical | Reading assessment score |
| `writing_score` | Numerical | Writing assessment score |

The EDA creates two derived columns:
- `total_score`: sum of the three subject scores.
- `average_score`: mean of the three subject scores, rounded to two decimal places.

## Repository structure

```text
Student-Performance-Analysis/
├── .github/
│   └── workflows/
│       ├── notebook-validation.yml
│       └── quality.yml
├── src/
│   ├── Data/
│   │   └── data.csv
│   └── notebook/
│       ├── EDA_Analysis.ipynb
│       ├── Model.ipynb
│       ├── Student_Performance_Report.ipynb
├── tests/
│   └── test_repository_integrity.py
├── README.md
├── REPORT.md
├── requirements.txt
├── pyproject.toml
├── .python-version
└── .gitignore
```

## Notebooks

| Notebook | Purpose |
|---|---|
| [EDA_Analysis.ipynb](src/notebook/EDA_Analysis.ipynb) | Data understanding, cleaning checks, feature engineering, distributions, and EDA visualizations |
| [Model.ipynb](src/notebook/Model.ipynb) | Preprocessing, train/test split, regression models, metrics, and actual-versus-predicted analysis |
| [Student_Performance_Report.ipynb](src/notebook/Student_Performance_Report.ipynb) | Consolidated, reproducible project report combining EDA and machine learning |

The detailed repository review is available in [REPORT.md](REPORT.md).

## Key findings recorded during EDA

- Female students represent approximately **51.8%** and male students **48.2%** of the dataset; the gender distribution is nearly balanced.
- The mean scores recorded in the dataset are **66.089** for mathematics, **69.169** for reading, and **68.054** for writing.
- Mathematics scores have a skewness of approximately **-0.2789**, indicating a slight negative (left) skew.
- The EDA visual comparison shows higher average-score distributions in the standard-lunch group than in the free/reduced-lunch group.
- The EDA notes a positive association between parental education category and average score.

These are descriptive observations from this dataset. They do not establish that demographic or socioeconomic categories cause differences in academic performance.

## Machine learning

**Prediction target:** `math_score`

**Input features:** `gender`, `race_ethnicity`, `parental_level_of_education`, `lunch`, `test_preparation_course`, `reading_score`, and `writing_score`.

The modelling workflow uses:
- Median imputation for numerical inputs.
- Most-frequent imputation and one-hot encoding for categorical inputs.
- Scikit-learn pipelines to keep preprocessing within the training workflow.
- An 80/20 train-test split with `random_state=42`.

### Recorded model comparison

The following values are from the currently recorded execution of `Model.ipynb`. Rerunning the notebook may produce updated values if the code or environment changes.

| Model | MAE ↓ | MSE ↓ | RMSE ↓ | R² ↑ |
|---|---:|---:|---:|---:|
| Linear Regression | 4.2148 | 29.0952 | 5.3940 | 0.8804 |
| Random Forest | 4.6390 | 35.6402 | 5.9699 | 0.8535 |

Linear Regression performed better on all four recorded metrics. The R² value of 0.8804 means the model explains about 88.04% of the variation in mathematics scores on this test split; it does **not** mean that every prediction is 88.04% accurate.

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/varnikaaa119-bit/Student-Performance-Analysis.git
cd Student-Performance-Analysis
```

### 2. Create and activate a virtual environment

**Windows PowerShell**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS/Linux**
```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The project also declares its dependencies in `pyproject.toml`. If you use `uv`, generate a fresh lockfile with `uv lock` and then install with `uv sync`.

### 4. Open the notebooks

Open the repository folder in VS Code, select the virtual environment as the Jupyter kernel, and open a notebook under `src/notebook/`.

Run the notebook cells from top to bottom. The notebooks use a repository-relative dataset lookup rather than depending on a particular user's computer path.

## Automated integrity checks

Run the standard-library test suite with:

```bash
python -m unittest discover -s tests -v
```

The checks validate the three Jupyter notebooks, required project files, and the dataset schema and record count. They do not replace running every notebook cell locally. GitHub Actions runs these checks on pushes to the audit branch and pull requests targeting `main`.

## Evaluation metrics

- **MAE:** average absolute prediction error; lower is better.
- **MSE:** average squared prediction error; lower is better.
- **RMSE:** square root of MSE, in the target score's units; lower is better.
- **R²:** proportion of target variance explained on the evaluation data; higher is generally better.

## Limitations and responsible interpretation

- The analysis uses one dataset containing 1,000 records.
- Observational patterns are associations, not causal conclusions.
- Model performance depends on the selected features, train/test split, and dataset.
- Reading and writing scores are used as predictors of mathematics score; this is a prediction exercise, not evidence that those scores cause mathematics performance.
- The model should not be used as the sole basis for decisions about individual students.

## Future improvements

- Add grouped statistical summaries and confidence intervals to support visual comparisons.
- Investigate test-preparation outcomes with explicit group comparisons.
- Add cross-validation and residual/error analysis.
- Track model versions and reproducibility settings.
- Add automated notebook or data-validation checks.

## Technologies

Python · Pandas · NumPy · Matplotlib · Seaborn · Scikit-learn · Jupyter Notebook

## License

No license has been selected for this repository yet. Unless a license is added, the repository remains subject to the default copyright rules.
