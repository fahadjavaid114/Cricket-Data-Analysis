# Cricket Data Analysis

A Python/Jupyter notebook recovered from Fahad Javaid's exploratory cricket data analysis practice. It explores cricket batting records, match results, and Pakistan Super League data through pandas operations and basic visualizations.

## What it covers

- Inspecting datasets using row counts, shapes, sample rows and column information.
- Filtering matches by ground and summarizing match winners.
- Comparing team appearances, plotting winner counts, and sorting match results.
- Grouping batting records by team and player, counting rows, and aggregating runs and sixes.
- Pivoting ball-level PSL runs by match number and season.

This is exploratory data analysis, not a prediction or recommendation system. It does not estimate competitive performance beyond the input records.

## Getting started

Use Python 3.10 or newer. From the repository root:

```shell
python -m venv .venv
# Activate the virtual environment for your platform.
python -m pip install -r requirements.txt
python -m pip install jupyter
jupyter notebook cricket_analysis.ipynb
```

Place the three appropriately licensed CSV files in `data/` as described in [the input guide](data/README.md). Run all notebook cells in order. The original datasets are deliberately not distributed here because their redistribution terms have not been verified.

## Verification

```shell
python -m unittest discover -s tests -v
```

The tests execute every current code cell in order against small synthetic fixtures, including the chart cells and final pivot. Passing these tests verifies the notebook's executable structure and illustrative operations, not real-world cricket statistics.

## Publication notes

The original notebook's absolute Windows file paths, cached outputs and empty cells were removed. Subsequent maintenance fixed invalid Python syntax, column-name casing, the undefined pivot source, and duplicate team-count expressions. Dependencies are installed separately. The original analysis has not been replaced with generated historical results.

## Technologies

Python, Jupyter Notebook, pandas, NumPy and Matplotlib.

## Author

Fahad Javaid (original notebook).
