# Student Performance Analysis

Exploratory data analysis of student performance in mathematics, reading, and writing.

## Dataset

The executed notebook records 1,000 rows and 8 original columns.

**Categorical features:** `gender`, `race_ethnicity`, `parental_level_of_education`, `lunch`, `test_preparation_course`.

**Numerical features:** `math_score`, `reading_score`, `writing_score`.

The notebook derives:
- `total_score`: sum of the three subject scores.
- `average_score`: mean of the three subject scores, rounded to two decimal places.

## Repository structure

```text
Student-Performance-Analysis/
├── src/
│   ├── Data/data.csv
│   └── notebook/EDA_Ananlysis.ipynb
├── README.md
├── REPORT.md
├── requirements.txt
└── pyproject.toml
```

## Analysis workflow

1. Load and inspect the dataset.
2. Check shape, data types, missing values, and duplicates.
3. Calculate descriptive statistics for subject scores.
4. Engineer total and average scores.
5. Count perfect and very low reading scores.
6. Visualize average-score distributions overall and by gender, lunch category, and parental education.

## Findings in saved notebook outputs

- 1,000 rows and 8 original columns.
- 0 missing values and 0 duplicate rows reported.
- Mean mathematics score: **66.089**.
- Mean reading score: **69.169**.
- Mean writing score: **68.054**.
- 17 students recorded a reading score of 100; 1 student scored 20 or below.
- The notebook describes broadly similar average-score distributions by gender.
- It observes higher average-score distributions in the standard-lunch group and a positive association with parental education. These are descriptive associations, not causal findings.

See [REPORT.md](REPORT.md) for the detailed report and repository verification.

## Setup

Python 3.10 or later is recommended.

```bash
git clone https://github.com/varnikaaa119-bit/Student-Performance-Analysis.git
cd Student-Performance-Analysis
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.\.venv\Scripts\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies:

```bash
pip install -r requirements.txt
```

Open `src/notebook/EDA_Ananlysis.ipynb` in VS Code or Jupyter Notebook.

## Important data and reproducibility note

The committed `src/Data/data.csv` is currently **empty (0 bytes)**. The numeric results above are taken from saved notebook outputs produced from a prior local dataset; they cannot currently be reproduced from the committed CSV. Restore the original dataset before rerunning the notebook.

The notebook's data-loading cell also uses a machine-specific Windows path. Replace it with a repository-relative path, for example:

```python
from pathlib import Path
import pandas as pd

data_path = Path("src") / "Data" / "data.csv"
df = pd.read_csv(data_path)
```

The three-panel lunch and parental-education visualizations should initialize a 1×3 layout rather than a 1×2 layout. See the report's verification section.

## Dependencies

pandas, NumPy, Matplotlib, Seaborn, and IPykernel (listed in `requirements.txt`).

## License

No license is currently specified.
