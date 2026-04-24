"""Dataset helpers for the chest-mounted accelerometer recordings."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from human_activity_monitoring.constants import ACTIVITIES


def data_file_name(activity: str, subject: int) -> str:
    return f"acc_{activity}_chest_S{subject}.csv"


def load_activity_frame(data_dir: str | Path, activity: str, subject: int) -> pd.DataFrame:
    """Load one activity/subject CSV file."""

    path = Path(data_dir) / data_file_name(activity, subject)
    return pd.read_csv(path)


def list_dataset_files(data_dir: str | Path) -> list[Path]:
    """Return all expected dataset files that are present locally."""

    root = Path(data_dir)
    return sorted(
        path
        for path in root.glob("acc_*_chest_S*.csv")
        if any(activity in path.name for activity in ACTIVITIES)
    )
