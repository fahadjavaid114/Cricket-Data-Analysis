# Cricket Data Analysis

**Live demo:** [https://cricket-data-analysis-fahad.streamlit.app/](https://cricket-data-analysis-fahad.streamlit.app/)

A Python/Jupyter notebook recovered from Fahad Javaid's exploratory cricket data analysis practice. It explores cricket batting records, match results, and Pakistan Super League data through pandas operations and basic visualizations.

## What it covers

- Inspecting datasets using row counts, shapes, sample rows and column information.
- Filtering matches by ground and summarizing match winners.
- Comparing team appearances, plotting winner counts, and sorting match results.
- Grouping batting records by team and player, counting rows, and aggregating runs and sixes.
- Pivoting ball-level PSL runs by match number and season.

This is exploratory data analysis, not a prediction or recommendation system. It does not estimate competitive performance beyond the input records.

## Interactive browser dashboard

The separate Streamlit dashboard in `public_demo/app.py` makes the notebook's exploratory operations interactive: filter matches by playing team/ground, compare wins and appearances, group batting runs and sixes, pivot sample deliveries by season/match number, and inspect table shapes and rows.

**Fictional data only:** the public demonstration generates 36 invented batting rows, 18 match results and 216 sample delivery rows from fictional teams, grounds, players and future-season identifiers. These are never historical cricket or PSL records. It does not accept uploads, request outside data or train a predictive model. The original notebook still supports appropriately licensed CSV inputs locally.

Run the public dashboard with Python 3.12:

```shell
python -m venv .venv
python -m pip install -r public_demo/requirements.txt
python -m streamlit run public_demo/app.py
```

On Streamlit Community Cloud use the entry point `public_demo/app.py`, Python 3.12 and the pinned dependencies in `public_demo/requirements.txt`. The dashboard source and fictional generator are independent of the original notebook and input files.

## Local run setup

Clone the repository (or download its ZIP and open the extracted folder):

```sh
git clone https://github.com/fahadjavaid114/Cricket-Data-Analysis.git
cd Cricket-Data-Analysis
```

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

The tests execute every current notebook code cell in order against small synthetic fixtures, including the chart cells and final pivot. Dashboard tests check deterministic fictional data, grouped counts and sums, and execute all four interactive sections with Streamlit's AppTest, including empty selections and pivot filtering. Passing these tests verifies the code and illustrative operations, not real-world cricket statistics.

Install both dependency sets before running all tests (`python -m pip install -r requirements.txt -r public_demo/requirements.txt`).

## Publication notes

The original notebook's absolute Windows file paths, cached outputs and empty cells were removed. Subsequent maintenance fixed invalid Python syntax, column-name casing, the undefined pivot source, and duplicate team-count expressions. Dependencies are installed separately. The original analysis has not been replaced with generated historical results.

## Technologies

Python, Jupyter Notebook, pandas, NumPy, Matplotlib and Streamlit.

## Author

Fahad Javaid (original notebook).
