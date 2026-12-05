# Student Performance Analysis Report

## 1. Executive summary

This project explores mathematics, reading, and writing scores for students and examines score distributions across gender, lunch category, and parental education. The executed notebook records 1,000 observations and 8 original columns.

Saved notebook outputs report mean scores of 66.089 in mathematics, 69.169 in reading, and 68.054 in writing. They also report no missing values and no duplicate rows. Visual notes describe broadly similar distributions by gender, higher average-score distributions for the standard-lunch group, and a positive association between parental education and average scores.

**Reproducibility status:** the source dataset has been restored at `src/Data/data.csv` (1,000 rows × 8 columns). Its math, reading, and writing means match the saved notebook statistics. The notebook has been updated to load this file with repository-relative paths; rerun all cells to regenerate fresh outputs.

## 2. Objectives

- Inspect dataset structure and quality.
- Summarize performance in three subjects.
- Calculate total and average scores.
- Explore average-score distributions across selected categories.
- Review the existing project documentation and analysis for accuracy and reproducibility.

## 3. Dataset

The executed notebook records **1,000 rows and 8 columns**.

| Column | Type | Meaning |
|---|---|---|
| gender | Categorical | Student gender category |
| race_ethnicity | Categorical | Group category |
| parental_level_of_education | Categorical | Parent/guardian education category |
| lunch | Categorical | Standard or free/reduced |
| test_preparation_course | Categorical | Completed or none |
| math_score | Numeric | Mathematics score |
| reading_score | Numeric | Reading score |
| writing_score | Numeric | Writing score |

There are five categorical columns and three numerical columns.

## 4. Data quality

| Check | Saved notebook result |
|---|---:|
| Rows | 1,000 |
| Original columns | 8 |
| Missing values | 0 |
| Duplicate rows | 0 |

These values were cross-checked against the restored 1,000-row CSV.

## 5. Feature engineering

The notebook creates:

- `total_score = math_score + reading_score + writing_score`
- `average_score = total_score / 3`, rounded to two decimal places.

For example, scores of 72, 72, and 74 produce a total of 218 and an average of 72.67. The average remains on the original 0–100 scale.

## 6. Subject-score descriptive statistics

Saved output from `df.describe()`:

| Statistic | Mathematics | Reading | Writing |
|---|---:|---:|---:|
| Count | 1,000 | 1,000 | 1,000 |
| Mean | 66.089 | 69.169 | 68.054 |
| Standard deviation | 15.163 | 14.600 | 15.196 |
| Minimum | 0 | 17 | 10 |
| 25th percentile | 57 | 59 | 57.75 |
| Median | 66 | 70 | 69 |
| 75th percentile | 77 | 79 | 79 |
| Maximum | 100 | 100 | 100 |

Reading has the highest mean, followed by writing and mathematics. The minimum mathematics score of zero is present in the restored source dataset.

## 7. Specific score observations

The notebook's saved outputs report:
- **17 students** with a reading score of 100.
- **1 student** with a reading score less than or equal to 20.

## 8. Exploratory findings

### Average score and gender

The notebook describes average scores as approximately bell-shaped, with many students around the 60–80 range. It describes male and female distributions as broadly similar, with a somewhat greater female concentration in the 70–80 range. No numerical group means or significance tests are included, so this remains a visual interpretation.

### Lunch category

The notebook observes that students in the standard-lunch category generally have higher average-score distributions than students in the free/reduced-lunch category. It notes a similar pattern within both gender subsets. This is an association only; it does not demonstrate that lunch category causes differences in academic performance.

### Parental education

The notebook describes a positive association between parental education level and average academic scores. This is observational and should not be interpreted as causation. Grouped numerical summaries would strengthen the comparison.

### Test preparation

The dataset includes `test_preparation_course`, but the saved notebook does not show a score comparison for completed versus non-completed preparation. This is a recommended next analysis.

## 9. Existing project review and verification

The GitHub repository was inspected. The existing README contained only a project title and a one-line prediction description, which did not adequately describe the EDA notebook. The notebook is present and contains saved outputs for data shape, types, null checks, duplicate checks, descriptive statistics, feature engineering, score counts, and visual interpretations.

| Review item | Result |
|---|---|
| README | Incomplete and not aligned with the EDA work; replacement documentation prepared |
| Notebook | Present with executed analysis outputs |
| CSV | Restored; 1,000 rows × 8 columns |
| Data path | Repository-relative path detection; portable across common notebook working directories |
| Three-panel visualizations | Figure initialized as 1×2, while code adds 1×3 subplot positions |

### Consistency checks

- The notebook's 1,000×8 description agrees with its saved `df.shape` output.
- Five categorical and three numerical columns agree with its saved `df.info()` output.
- The zero-missing and zero-duplicate statements agree with their saved outputs.
- The subject means and quartiles in this report match the saved `df.describe()` output.
- The two reading-score counts match the saved printed outputs.
- Lunch and parental-education findings are retained as qualitative observations, not invented as precise group differences.
- The README's previous machine-learning prediction description overstated what is present in the committed notebook; the revised README describes the current EDA work.

## 10. Recommendations

1. Run all notebook cells to regenerate outputs from the restored CSV.
2. Replace the absolute local path with a repository-relative path.
3. Restart the notebook kernel, run all cells, and save fresh outputs.
4. Correct the three-panel plots to initialize a 1×3 figure.
5. Add grouped mean, median, and sample-size tables for gender, lunch, parental education, and test preparation.
6. Use box plots or violin plots alongside histograms for clearer group comparisons.
7. Avoid causal claims unless supported by an appropriate study design.

## 11. Conclusion

The saved analysis shows the highest mean in reading and the lowest in mathematics. It also records descriptive patterns associated with lunch category and parental education, while gender distributions appear broadly similar. These findings provide a useful starting point for further analysis.

The dataset is now committed and the notebook path is portable. The notebook outputs were cleared during the fix; rerun all cells to regenerate the charts and saved outputs.
