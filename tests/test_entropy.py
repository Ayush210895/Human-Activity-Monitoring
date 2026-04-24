import math

from human_activity_monitoring.entropy import (
    ordinal_pattern_counts,
    permutation_entropy,
    statistical_complexity,
)


def test_monotonic_signal_has_single_ordinal_pattern() -> None:
    counts = ordinal_pattern_counts([1, 2, 3, 4, 5], embedding_dimension=3, embedding_delay=1)

    assert counts.sum() == 3
    assert counts.max() == 3
    assert (counts > 0).sum() == 1


def test_permutation_entropy_and_complexity_are_bounded() -> None:
    counts = ordinal_pattern_counts([4, 1, 3, 2, 5, 0, 6], embedding_dimension=3, embedding_delay=1)
    entropy = permutation_entropy(counts)
    complexity = statistical_complexity(counts)

    assert 0.0 <= entropy <= 1.0
    assert math.isfinite(complexity)
