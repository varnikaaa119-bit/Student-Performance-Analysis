# Student Performance Analysis — Repository Report

## 1. Executive summary

This project explores student demographic and academic information, analyzes mathematics, reading, and writing assessment scores, and compares two regression models for predicting mathematics scores.

The source dataset contains **1,000 records and 8 original columns**. The EDA records no missing values and no duplicate rows. Mean scores are 66.089 in mathematics, 69.169 in reading, and 68.054 in writing.

The recorded model comparison favors **Linear Regression** over Random Forest on MAE, MSE, RMSE, and R² for the current 80/20 train-test split (`random_state=42`).

## 2. Dataset

The dataset is stored at `src/Data/data.csv`.

| Column | Type | Description |
|---|---|---|
| `gender` | Categorical | Student gender category |
| `race_ethnicity` | Categorical | Student group category |
| `parental_level_of_education` | Categorical | Parent/guardian education category |
| `lunch` | Categorical | Standard or free/reduced |
| `test_preparation_course` | Categorical | Completed or none |
| `math_score` | Numerical | Mathematics score |
| `reading_score` | Numerical | Reading score |
| `writing_score` | Numerical | Writing score |

The EDA creates `total_score` and `average_score` from the three subject scores.

## 3. Data quality and descriptive statistics

| Check | Recorded result |
|---|---:|
| Records | 1,000 |
| Original columns | 8 |
| Missing values | 0 |
| Duplicate rows | 0 |

| Statistic | Mathematics | Reading | Writing |
|---|---:|---:|---:|
| Mean | 66.089 | 69.169 | 68.054 |
| Standard deviation | 15.163 | 14.600 | 15.196 |
| Minimum | 0 | 17 | 10 |
| Median | 66 | 70 | 69 |
| Maximum | 100 | 100 | 100 |

Reading has the highest mean score, followed by writing and mathematics. The math-score skewness recorded in EDA is approximately **-0.2789**, indicating a slight negative (left) skew.

## 4. Exploratory findings

- Female students represent approximately 51.8% of the dataset and male students 48.2%; the gender distribution is nearly balanced.
- The EDA visual comparison shows higher average-score distributions in the standard-lunch group than in the free/reduced-lunch group.
- The EDA describes a positive association between parental education category and average score.
- Gender-based average-score distributions are described as broadly similar.

These are descriptive observations from this dataset. They do not establish causal relationships and should not be generalized to all students.

## 5. Machine learning methodology

**Target:** `math_score`

**Predictors:** `gender`, `race_ethnicity`, `parental_level_of_education`, `lunch`, `test_preparation_course`, `reading_score`, and `writing_score`.

The modelling pipeline uses:
- Median imputation for numerical features.
- Most-frequent imputation for categorical features.
- One-hot encoding for categorical features.
- An 80/20 train-test split with `random_state=42`.
- Scikit-learn pipelines to keep preprocessing within the model workflow.

The derived `total_score` and `average_score` columns are not used as predictors because they include the target `math_score`, which would cause target leakage.

## 6. Recorded model comparison

| Model | MAE | MSE | RMSE | R² |
|---|---:|---:|---:|---:|
| Linear Regression | 4.2148 | 29.0952 | 5.3940 | 0.8804 |
| Random Forest | 4.6390 | 35.6402 | 5.9699 | 0.8535 |

Linear Regression has lower MAE, MSE, and RMSE, and a higher R² score in the recorded run. Its R² of 0.8804 indicates that it explains approximately 88.04% of the variation in math scores on this test split. It does not mean that each prediction is 88.04% accurate.

The Model notebook's actual-versus-predicted chart now selects the estimator with the highest test R² rather than always plotting Random Forest.

## 7. Repository audit and fixes

| Item | Current status |
|---|---|
| Dataset CSV | Present at `src/Data/data.csv` |
| EDA notebook | Present as `src/notebook/EDA_Analysis.ipynb` |
| Model notebook | Present as `src/notebook/Model.ipynb` |
| Consolidated report notebook | Added as `src/notebook/Student_Performance_Report.ipynb` |
| Legacy text report | Removed because it described a different prediction task and duplicated outdated project details |
| README | Rewritten to document EDA and machine learning |
| Dataset paths | Updated to repository-relative lookup in all three notebooks |
| Model visualization | Updated to plot predictions from the best-scoring model |
| Project dependencies | `pyproject.toml` aligned with notebook dependencies |
| Git ignore rules | Expanded for Python and Jupyter-generated files |

The notebook files were checked for valid Jupyter JSON structure after upload. The consolidated report notebook contains 31 cells (18 Markdown and 13 code cells).

## 8. Remaining maintenance items

- The empty, invalid `uv.lock` placeholder was removed. If you choose to use uv, generate a real lockfile locally with `uv lock` after confirming the project environment.
- `.python-version` now specifies Python `3.14`, matching the current development environment; confirm that this is the version you want to standardize on for future contributors.
- GitHub Actions now validates notebook JSON structure, required project files, dataset schema, and the 1,000-row record count. These integrity checks do not execute notebook cells.
- No `LICENSE` file is present. Add one only after choosing the license terms you want.
- The local `src/StudentPerformanceProject` folder shown in the VS Code screenshot was not found as a tracked repository path. Its contents cannot be verified from GitHub.

## 9. Recommendations

1. Open each notebook and run all cells from top to bottom using the project environment.
2. Confirm the displayed model metrics after the fresh run and update any presentation material if the values change.
3. Add cross-validation and residual analysis to evaluate model stability.
4. Include group sample sizes when comparing average scores by category.
5. Keep all conclusions descriptive unless a suitable causal study design is used.

## 10. Conclusion

The repository now contains separate EDA, modelling, and consolidated reporting notebooks, the source CSV, and updated project documentation. The current recorded results favor Linear Regression for predicting mathematics scores. The next priority is to run all notebooks locally and verify the final outputs in the selected Python environment.
