"""Project-wide paths and constants.

All other modules import from here so that filesystem layout changes are made
in exactly one place.
"""

from __future__ import annotations

from pathlib import Path

# ---------------------------------------------------------------------------
# Filesystem layout
# ---------------------------------------------------------------------------
# This file lives at <project_root>/src/evtol_features/config.py, so the
# project root is three parents up.
PROJECT_ROOT: Path = Path(__file__).resolve().parents[2]

DATA_DIR: Path = PROJECT_ROOT / "data"
RAW_DIR: Path = DATA_DIR / "raw"
INTERIM_DIR: Path = DATA_DIR / "interim"
PROCESSED_DIR: Path = DATA_DIR / "processed"

RESULTS_DIR: Path = PROJECT_ROOT / "results"
FIGURES_DIR: Path = RESULTS_DIR / "figures"
REPORTS_DIR: Path = RESULTS_DIR / "reports"

# ---------------------------------------------------------------------------
# Dataset constants (Bills et al., 2023)
# ---------------------------------------------------------------------------
# The 22 cells released in the public KiltHub dataset. Numbering is sparse
# because internal CMU experiments used additional cells that were not
# released. Verified against `data/raw/` listing.
EXPECTED_CELLS: tuple[str, ...] = (
    "VAH01", "VAH02", "VAH05", "VAH06", "VAH07",
    "VAH09", "VAH10", "VAH11", "VAH12", "VAH13",
    "VAH15", "VAH16", "VAH17", "VAH20", "VAH22",
    "VAH23", "VAH24", "VAH25", "VAH26", "VAH27",
    "VAH28", "VAH30",
)

# Nominal LG INR21700-M50T cell parameters as reported by Bills et al.
NOMINAL_CAPACITY_AH: float = 4.85
NOMINAL_VOLTAGE_V: float = 3.63
VOLTAGE_UPPER_CUTOFF_V: float = 4.20
VOLTAGE_LOWER_CUTOFF_V: float = 2.50

# End-of-life threshold (fraction of nominal capacity).
EOL_SOH_THRESHOLD: float = 0.80

# ---------------------------------------------------------------------------
# Plot defaults (used by reporting.py — applied in Phase 6)
# ---------------------------------------------------------------------------
FIGURE_SIZE: tuple[float, float] = (8.0, 5.0)
FIGURE_DPI: int = 150
ROUND_DECIMALS: int = 3


def ensure_dirs() -> None:
    """Create writable output directories on demand.

    The raw data directory is *not* created automatically — the pipeline
    expects the user to populate it manually with the CMU CSVs.
    """
    for d in (INTERIM_DIR, PROCESSED_DIR, FIGURES_DIR, REPORTS_DIR):
        d.mkdir(parents=True, exist_ok=True)
