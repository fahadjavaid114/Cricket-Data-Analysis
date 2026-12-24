"""Execute the real notebook code against clearly fictional CSV fixtures."""
import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest

os.environ.setdefault("MPLBACKEND", "Agg")
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]


class NotebookTests(unittest.TestCase):
    def test_all_code_cells_with_synthetic_inputs(self):
        notebook = json.loads((ROOT / "cricket_analysis.ipynb").read_text())
        globals_ = {}
        fixtures = {
            "Most sixes in an innings.csv": pd.DataFrame({
                "Player": ["Example A", "Example B", "Example A"],
                "Runs": [40, 30, 20], "6s": [2, 1, 3],
                "Team": ["Example XI", "Example XII", "Example XI"],
            }),
            "matches.csv": pd.DataFrame({
                "Team 1": ["Example XI", "Example XI"], 
                "Team 2": ["Example XII", "Example XIII"],
                "Winner": ["Example XI", "Example XIII"], 
                "Ground": ["Lahore", "Example Ground"],
                "Match Date": ["2020-01-01", "2020-01-02"],
            }),
            "PSL-2016-2022.csv": pd.DataFrame({
                "psl_year": [2020, 2020, 2021],
                "match_number": [1, 1, 1],
                "runs": [2, 4, 3],
            }),
        }
        old_cwd = Path.cwd()
        try:
            with tempfile.TemporaryDirectory() as temp:
                os.chdir(temp)
                Path("data").mkdir()
                for filename, frame in fixtures.items():
                    frame.to_csv(Path("data") / filename, index=False)
                with contextlib.redirect_stdout(io.StringIO()):
                    for cell in notebook["cells"]:
                        if cell["cell_type"] == "code":
                            self.assertEqual(cell["outputs"], [])
                            self.assertIsNone(cell["execution_count"])
                            with self.subTest(cell=cell["id"]):
                                exec(compile("".join(cell["source"]), cell["id"], "exec"), globals_)
                self.assertEqual(globals_["six"].loc["Example A", "6s"], 5)
                self.assertEqual(globals_["team1"].size().loc["Example XI"], 2)
                self.assertEqual(int(globals_["mask21"].sum()), 1)
        finally:
            plt.close("all")
            os.chdir(old_cwd)


if __name__ == "__main__":
    unittest.main()
