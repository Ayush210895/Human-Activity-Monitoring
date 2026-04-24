"""Plotting helpers for the project scatter plots."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from human_activity_monitoring.constants import AXES


def plot_visibility_scatter(
    table: pd.DataFrame,
    activities: tuple[str, str],
    output_path: str | Path,
) -> None:
    """Create the Task 1 scatter grid."""

    methods = ["Horizontal Visibility Graph", "Natural Visibility Graph"]
    fig, axes = plt.subplots(3, 2, figsize=(15, 12), constrained_layout=True)

    for row_index, axis_name in enumerate(AXES):
        for column_index, method in enumerate(methods):
            subset = table[
                (table["axis"] == axis_name)
                & (table["method"] == method)
                & (table["activity"].isin(activities))
            ]
            ax = axes[row_index, column_index]
            for activity in activities:
                activity_frame = subset[subset["activity"] == activity]
                ax.scatter(
                    activity_frame["network_diameter"],
                    activity_frame["average_degree"],
                    label=activity,
                    alpha=0.8,
                )
            ax.set_title(f"Axis {axis_name}: {method}")
            ax.set_xlabel("Network diameter")
            ax.set_ylabel("Average degree")
            if row_index == 0 and column_index == 0:
                ax.legend()

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_entropy_complexity_scatter(
    table: pd.DataFrame,
    activities: tuple[str, str],
    output_path: str | Path,
) -> None:
    """Create the Task 2 scatter grid."""

    dimensions = [3, 4, 5, 6]
    fig, axes = plt.subplots(4, 3, figsize=(18, 16), constrained_layout=True)

    for row_index, dimension in enumerate(dimensions):
        for column_index, axis_name in enumerate(AXES):
            subset = table[
                (table["axis"] == axis_name)
                & (table["activity"].isin(activities))
                & (table["signal_length"] == 4096)
                & (table["delay"] == 1)
                & (table["dimension"] == dimension)
            ]
            ax = axes[row_index, column_index]
            for activity in activities:
                activity_frame = subset[subset["activity"] == activity]
                ax.scatter(
                    activity_frame["permutation_entropy"],
                    activity_frame["complexity"],
                    label=activity,
                    alpha=0.8,
                )
            ax.set_title(f"Axis {axis_name}: dim {dimension}")
            ax.set_xlabel("Permutation entropy")
            ax.set_ylabel("Complexity")
            if row_index == 0 and column_index == 0:
                ax.legend()

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=150, bbox_inches="tight")
    plt.close(fig)
