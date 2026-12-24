# Input data

The original source references three CSV files. Their provenance and redistribution terms have not been verified, so no original rows, cached outputs, or datasets are included.

Supply appropriately licensed CSVs under these names in this folder:

| Filename | Required columns used by the notebook |
| --- | --- |
| `Most sixes in an innings.csv` | `Player`, `Runs`, `6s`, `Team` |
| `matches.csv` | `Team 1`, `Team 2`, `Winner`, `Ground`, `Match Date` |
| `PSL-2016-2022.csv` | `psl_year`, `match_number`, `runs` |

Additional columns are permitted. Match dates should be parseable by pandas. There are no network or API dependencies in the analysis.

The test suite creates entirely fictional temporary input rows solely to exercise the notebook. Those fixtures are not real cricket records and are not distributed as historical data.
