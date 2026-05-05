# evtol-features

Diagnostic feature extraction from the **CMU eVTOL Battery Dataset**
(Bills, Sripad, Fredericks, Guttenberg, Charles, Frank, & Viswanathan, 2023;
*Scientific Data* **10**, 344) for a Master's-thesis predictive-maintenance
study.

The pipeline loads the 22 CMU cell files, applies a paper-derived
data-quality registry plus statistical cleaning, segments each cycle into
flight phases, extracts a 16-feature health-indicator set per cycle,
analyses degradation trajectories, and evaluates feature quality. Outputs
include parquet tables, figures, JSON reports, and a markdown summary
ready to fold into thesis Section 2.5–2.6.

## Project layout

```
evtol_features/
├── pyproject.toml             # UV-managed; pinned for Python 3.11
├── README.md
├── .gitignore                 # excludes data/, results/, caches
├── .pre-commit-config.yaml    # ruff + nbstripout
├── data/
│   ├── raw/                   # CMU CSVs go here (gitignored)
│   ├── interim/               # Cleaned per-cell parquet files
│   └── processed/             # Final features.parquet
├── src/evtol_features/
│   ├── config.py              # Paths and constants
│   ├── data_quality.py        # KNOWN_ISSUES registry (Phase 2.5)
│   ├── load.py                # Phase 2
│   ├── clean.py               # Phase 3
│   ├── segment.py             # Phase 3
│   ├── aggregate.py           # Phase 4
│   ├── features/              # Phase 4 – 6 feature families
│   ├── trajectories.py        # Phase 5
│   ├── selection.py           # Phase 6
│   └── reporting.py           # Phase 6
├── scripts/
│   ├── 00_inspect.py
│   ├── 01_clean.py
│   ├── 02_extract_features.py
│   ├── 03_analyze.py
│   └── 04_report.py
├── tests/                     # pytest test-suite, one module per feature family
└── results/
    ├── figures/               # PNGs (gitignored)
    └── reports/               # JSON & markdown (gitignored)
```

## Tooling

- **Python 3.11** (pinned via `pyproject.toml`).
- **UV** for dependency management. UV was chosen over Poetry because it
  resolves and installs the scientific-Python stack an order of magnitude
  faster, ships a single static binary, and has first-class support for
  pinned `requires-python` ranges – useful for reproducing the thesis
  pipeline on a different machine.
- **Ruff** for linting + formatting (configured with `D`, `B`, `I`, `UP`,
  `NPY`, `PD` rules; line length 100; pydocstyle = google).
- **Pytest** with branch coverage for tests (`tests/`).
- **Pre-commit** to keep the working tree tidy (`ruff`, `nbstripout`,
  whitespace hooks).

## Reproduce the results

> The CMU dataset is *not* committed to the repo. You must download it
> manually before running the pipeline.

1. **Install UV** (`pipx install uv`, or follow https://docs.astral.sh/uv/).
2. **Install the project**

   ```bash
   uv sync --extra dev
   ```

3. **Download the data** from
   <https://kilthub.cmu.edu/articles/dataset/eVTOL_Battery_Dataset/14226830>
   and place every `VAH##.csv` and `VAH##_impedance.csv` file under
   `data/raw/`.
4. **Run the pipeline** (will be filled in as phases land):

   ```bash
   uv run python scripts/00_inspect.py            # Phase 2 – sanity check
   uv run python scripts/01_clean.py              # Phase 3
   uv run python scripts/02_extract_features.py   # Phase 4
   uv run python scripts/03_analyze.py            # Phase 5
   uv run python scripts/04_report.py             # Phase 6
   ```

5. **Read the results**
   - `results/figures/*.png`
   - `results/reports/data_quality.json`
   - `results/reports/trajectories.json`
   - `results/reports/feature_selection.json`
   - `results/reports/section2_results.md`

6. **Cite the source**
   Bills, A., Sripad, S., Fredericks, W. L., Guttenberg, M., Charles, D.,
   Frank, E., & Viswanathan, V. (2023). *A battery dataset for
   electric vertical take-off and landing aircraft.*
   *Scientific Data* **10**, 344.
   <https://doi.org/10.1038/s41597-023-02180-5>
