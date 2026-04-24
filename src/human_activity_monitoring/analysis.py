"""Project pipelines for visibility-graph and entropy feature tables."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from human_activity_monitoring.constants import ACTIVITIES, AXES, SUBJECTS
from human_activity_monitoring.data import load_activity_frame
from human_activity_monitoring.entropy import (
    ordinal_pattern_counts,
    permutation_entropy,
    statistical_complexity,
)
from human_activity_monitoring.visibility import (
    build_horizontal_visibility_graph,
    build_natural_visibility_graph,
    graph_metrics,
)


def compute_visibility_metrics_table(
    data_dir: str | Path,
    signal_start: int = 1000,
    signal_length: int = 1024,
    subjects: list[int] | None = None,
) -> pd.DataFrame:
    """Reproduce Task 1 as a tidy dataframe."""

    selected_subjects = subjects or SUBJECTS
    rows: list[dict[str, object]] = []
    builders = {
        "Natural Visibility Graph": build_natural_visibility_graph,
        "Horizontal Visibility Graph": build_horizontal_visibility_graph,
    }

    for subject in selected_subjects:
        for activity in ACTIVITIES:
            frame = load_activity_frame(data_dir, activity, subject)
            sample = frame.iloc[signal_start : signal_start + signal_length]
            for axis in AXES:
                signal = sample[axis].to_numpy()
                for method_name, builder in builders.items():
                    adjacency = builder(signal)
                    metrics = graph_metrics(adjacency)
                    rows.append(
                        {
                            "method": method_name,
                            "subject": subject,
                            "axis": axis,
                            "average_degree": metrics["average_degree"],
                            "network_diameter": metrics["network_diameter"],
                            "average_path_length": metrics["average_path_length"],
                            "activity": activity,
                        }
                    )

    return pd.DataFrame(rows)


def compute_permutation_entropy_table(
    data_dir: str | Path,
    signal_lengths: list[int] | None = None,
    dimensions: list[int] | None = None,
    delays: list[int] | None = None,
    subjects: list[int] | None = None,
) -> pd.DataFrame:
    """Reproduce Task 2 as a tidy dataframe."""

    selected_signal_lengths = signal_lengths or [1024, 2048, 4096]
    selected_dimensions = dimensions or [3, 4, 5, 6]
    selected_delays = delays or [1, 2, 3]
    selected_subjects = subjects or SUBJECTS

    rows: list[dict[str, object]] = []
    for subject in selected_subjects:
        for activity in ACTIVITIES:
            frame = load_activity_frame(data_dir, activity, subject)
            for signal_length in selected_signal_lengths:
                sample = frame.iloc[:signal_length]
                for dimension in selected_dimensions:
                    for delay in selected_delays:
                        for axis in AXES:
                            counts = ordinal_pattern_counts(
                                sample[axis].to_numpy(),
                                embedding_dimension=dimension,
                                embedding_delay=delay,
                            )
                            rows.append(
                                {
                                    "subject": subject,
                                    "axis": axis,
                                    "signal_length": signal_length,
                                    "dimension": dimension,
                                    "delay": delay,
                                    "permutation_entropy": permutation_entropy(counts),
                                    "complexity": statistical_complexity(counts),
                                    "activity": activity,
                                }
                            )

    return pd.DataFrame(rows)
