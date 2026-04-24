"""Permutation entropy and statistical complexity helpers."""

from __future__ import annotations

import math
from collections import Counter
from itertools import permutations

import numpy as np


def ordinal_pattern_counts(
    signal: np.ndarray | list[float],
    embedding_dimension: int,
    embedding_delay: int,
) -> np.ndarray:
    """Count ordinal patterns for a time series."""

    values = np.asarray(signal, dtype=float)
    window_size = 1 + (embedding_dimension - 1) * embedding_delay
    if len(values) < window_size:
        raise ValueError("Signal is too short for the requested embedding settings.")

    valid_starts = len(values) - window_size + 1
    patterns = Counter()
    for start in range(valid_starts):
        window = values[start : start + window_size : embedding_delay]
        order = tuple(np.argsort(window, kind="mergesort"))
        patterns[order] += 1

    all_patterns = list(permutations(range(embedding_dimension)))
    return np.asarray([patterns.get(pattern, 0) for pattern in all_patterns], dtype=float)


def shannon_entropy(probabilities: np.ndarray) -> float:
    """Compute Shannon entropy for a probability vector."""

    probabilities = np.asarray(probabilities, dtype=float)
    probabilities = probabilities[probabilities > 0]
    if probabilities.size == 0:
        return 0.0
    return float(-np.sum(probabilities * np.log(probabilities)))


def permutation_entropy(pattern_counts: np.ndarray) -> float:
    """Compute normalized permutation entropy."""

    counts = np.asarray(pattern_counts, dtype=float)
    total = counts.sum()
    if total == 0:
        return 0.0
    probabilities = counts / total
    max_entropy = math.log(len(counts))
    return float(shannon_entropy(probabilities) / max_entropy) if max_entropy else 0.0


def statistical_complexity(pattern_counts: np.ndarray) -> float:
    """Compute normalized Jensen-Shannon statistical complexity."""

    counts = np.asarray(pattern_counts, dtype=float)
    total = counts.sum()
    if total == 0:
        return 0.0

    probabilities = counts / total
    n = len(probabilities)
    uniform = np.full(n, 1.0 / n)
    mixture = 0.5 * (probabilities + uniform)
    entropy = permutation_entropy(counts)

    normalization = -1.0 / (
        (0.5 + 0.5 / n) * math.log(0.5 + 0.5 / n)
        + (n - 1) * (0.5 / n) * math.log(0.5 / n)
        + 0.5 * math.log(n)
    )
    divergence = (
        shannon_entropy(mixture)
        - 0.5 * shannon_entropy(probabilities)
        - 0.5 * math.log(n)
    )
    return float(normalization * divergence * entropy)
