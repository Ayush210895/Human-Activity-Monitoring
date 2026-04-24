#!/usr/bin/env python
"""Run the human activity monitoring analysis pipeline."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from human_activity_monitoring.analysis import (  # noqa: E402
    compute_permutation_entropy_table,
    compute_visibility_metrics_table,
)
from human_activity_monitoring.plotting import (  # noqa: E402
    plot_entropy_complexity_scatter,
    plot_visibility_scatter,
)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=Path("Data"))
    parser.add_argument("--output-dir", type=Path, default=Path("reports"))
    parser.add_argument("--skip-plots", action="store_true")
    args = parser.parse_args()

    visibility_table = compute_visibility_metrics_table(args.data_dir)
    entropy_table = compute_permutation_entropy_table(args.data_dir)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    visibility_path = args.output_dir / "visibility_metrics.csv"
    entropy_path = args.output_dir / "permutation_entropy_metrics.csv"
    visibility_table.to_csv(visibility_path, index=False)
    entropy_table.to_csv(entropy_path, index=False)

    print(f"Saved {visibility_path}")
    print(f"Saved {entropy_path}")
    print(f"Task 1 rows: {len(visibility_table)}")
    print(f"Task 2 rows: {len(entropy_table)}")

    if not args.skip_plots:
        plot_visibility_scatter(
            visibility_table,
            activities=("walking", "running"),
            output_path=args.output_dir / "visibility_walking_running.png",
        )
        plot_visibility_scatter(
            visibility_table,
            activities=("climbingup", "climbingdown"),
            output_path=args.output_dir / "visibility_climbing.png",
        )
        plot_entropy_complexity_scatter(
            entropy_table,
            activities=("walking", "running"),
            output_path=args.output_dir / "entropy_walking_running.png",
        )
        plot_entropy_complexity_scatter(
            entropy_table,
            activities=("climbingup", "climbingdown"),
            output_path=args.output_dir / "entropy_climbing.png",
        )
        print("Saved plot PNGs.")


if __name__ == "__main__":
    main()
