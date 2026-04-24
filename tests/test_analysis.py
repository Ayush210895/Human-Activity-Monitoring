from human_activity_monitoring.analysis import (
    compute_permutation_entropy_table,
    compute_visibility_metrics_table,
)


def test_visibility_pipeline_returns_expected_row_count() -> None:
    table = compute_visibility_metrics_table(
        "Data",
        signal_start=1000,
        signal_length=128,
        subjects=[1],
    )

    assert len(table) == 24
    assert set(table["activity"]) == {
        "walking",
        "running",
        "climbingup",
        "climbingdown",
    }


def test_entropy_pipeline_returns_expected_row_count() -> None:
    table = compute_permutation_entropy_table(
        "Data",
        signal_lengths=[128],
        dimensions=[3],
        delays=[1],
        subjects=[1],
    )

    assert len(table) == 12
    assert table["permutation_entropy"].between(0, 1).all()
