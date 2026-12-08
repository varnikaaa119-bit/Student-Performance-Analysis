import csv
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = [
    ROOT / "src" / "notebook" / "EDA_Analysis.ipynb",
    ROOT / "src" / "notebook" / "Model.ipynb",
    ROOT / "src" / "notebook" / "Student_Performance_Report.ipynb",
]


class RepositoryIntegrityTests(unittest.TestCase):
    def test_required_project_files_exist(self):
        self.assertTrue((ROOT / "src" / "Data" / "data.csv").is_file())
        self.assertTrue((ROOT / "README.md").is_file())
        self.assertTrue((ROOT / "REPORT.md").is_file())

    def test_notebooks_are_valid_jupyter_documents(self):
        for path in NOTEBOOKS:
            with self.subTest(notebook=path.name):
                self.assertTrue(path.is_file())
                notebook = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(notebook.get("nbformat"), 4)
                self.assertIsInstance(notebook.get("cells"), list)
                self.assertGreater(len(notebook["cells"]), 0)
                for cell in notebook["cells"]:
                    self.assertIn(cell.get("cell_type"), {"markdown", "code", "raw"})

    def test_dataset_has_expected_columns_and_rows(self):
        with (ROOT / "src" / "Data" / "data.csv").open(
            newline="", encoding="utf-8-sig"
        ) as csv_file:
            reader = csv.DictReader(csv_file)
            self.assertTrue(
                {
                    "gender",
                    "race_ethnicity",
                    "parental_level_of_education",
                    "lunch",
                    "test_preparation_course",
                    "math_score",
                    "reading_score",
                    "writing_score",
                }.issubset(set(reader.fieldnames or []))
            )
            self.assertEqual(sum(1 for _ in reader), 1000)


if __name__ == "__main__":
    unittest.main()
