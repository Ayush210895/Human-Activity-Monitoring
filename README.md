# Human Activity Monitoring

Production-style refactor of the original `IE5374_Project3_Group16.ipynb`
notebook. The notebook and raw CSV files are preserved, while the reusable
analysis now lives in a Python package, tests, and CI.

## Project Goal

This project extracts nonlinear time-series features from chest-mounted
accelerometer signals for 15 subjects across four activities:

- walking
- running
- climbing up
- climbing down

The refactor covers both original tasks from the notebook:

1. Visibility-graph features:
   - natural visibility graph
   - horizontal visibility graph
   - average degree
   - network diameter
   - average path length
2. Permutation-entropy features:
   - permutation entropy
   - statistical complexity

## Dataset

The data matches the UCI dataset
[Activity Recognition from Single Chest-Mounted Accelerometer](https://archive.ics.uci.edu/dataset/287/activity+recognition+from+single+chest+mounted+accelerometer).
UCI describes it as chest-mounted, uncalibrated accelerometer data sampled at
52 Hz from 15 participants.

This repository already includes the CSV files used for the project under
`Data/`, so you can run the analysis without fetching anything else.

## What Changed

- Kept the original notebook unchanged.
- Rebuilt the visibility-graph pipeline as reusable Python code.
- Kept permutation entropy and complexity as explicit algorithmic
  implementations instead of notebook-only cells.
- Added a command-line script to regenerate the analysis outputs.
- Added tests and GitHub Actions CI.

## Project Structure

```text
.
|-- Data/                              # original CSV files
|-- IE5374_Project3_Group16.ipynb      # original notebook, preserved
|-- scripts/
|   `-- run_analysis.py                # generate Task 1/Task 2 outputs
|-- src/human_activity_monitoring/
|   |-- analysis.py                    # end-to-end feature tables
|   |-- data.py                        # dataset loaders
|   |-- entropy.py                     # permutation entropy + complexity
|   |-- plotting.py                    # scatter plots
|   `-- visibility.py                  # custom NVG/HVG + graph metrics
|-- tests/                             # unit tests
`-- .github/workflows/tests.yml        # CI
```

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .
```

Run the full analysis:

```bash
python scripts/run_analysis.py
```

This writes:

- `reports/visibility_metrics.csv`
- `reports/permutation_entropy_metrics.csv`
- `reports/visibility_walking_running.png`
- `reports/visibility_climbing.png`
- `reports/entropy_walking_running.png`
- `reports/entropy_climbing.png`

Run the tests:

```bash
python -m pytest
```

## Current Outputs

Running `python scripts/run_analysis.py` on the included dataset produces:

- 360 visibility-graph rows
- 6480 permutation-entropy rows
- 4 scatter-plot PNGs

The complete generated feature tables are committed under
[`production_evidence/`](production_evidence/) so the reported results can be
reviewed without rerunning the computationally heavier graph analysis.

Mean Task 1 visibility metrics by method and activity:

| Method | Activity | Avg degree | Avg diameter | Avg path length |
| --- | --- | ---: | ---: | ---: |
| Horizontal Visibility Graph | walking | 3.954 | 26.978 | 11.490 |
| Horizontal Visibility Graph | running | 3.866 | 70.644 | 25.288 |
| Horizontal Visibility Graph | climbingup | 3.948 | 31.578 | 13.017 |
| Horizontal Visibility Graph | climbingdown | 3.947 | 32.800 | 13.395 |
| Natural Visibility Graph | walking | 11.344 | 10.556 | 4.704 |
| Natural Visibility Graph | running | 8.870 | 60.622 | 21.491 |
| Natural Visibility Graph | climbingup | 12.174 | 10.822 | 4.656 |
| Natural Visibility Graph | climbingdown | 11.112 | 13.733 | 5.802 |

For Task 2, the generated tables show the same broad trend across activities:
as embedding dimension increases from 3 to 6, normalized permutation entropy
decreases while statistical complexity increases.

## Notes

- The raw dataset stays in the repository because your original project already
  depends on those CSV files directly.
- Generated reports are ignored by git.
- The visibility-graph implementation is written directly in Python rather than
  staying locked inside notebook-only helper libraries.
