"""Visibility graph construction and graph metrics."""

from __future__ import annotations

from collections import deque
from typing import Iterable

import numpy as np


def build_natural_visibility_graph(signal: Iterable[float]) -> list[list[int]]:
    """Build an undirected natural visibility graph for a 1D signal.

    For a fixed source point i, a later point j is visible when its slope from i
    exceeds the maximum slope to every point between them.
    """

    values = np.asarray(list(signal), dtype=float)
    n = len(values)
    adjacency = [[] for _ in range(n)]

    for i in range(n - 1):
        source_value = values[i]
        max_slope = float("-inf")
        for j in range(i + 1, n):
            slope = (values[j] - source_value) / (j - i)
            if slope > max_slope:
                adjacency[i].append(j)
                adjacency[j].append(i)
                max_slope = slope
    return adjacency


def build_horizontal_visibility_graph(signal: Iterable[float]) -> list[list[int]]:
    """Build an undirected horizontal visibility graph for a 1D signal."""

    values = np.asarray(list(signal), dtype=float)
    n = len(values)
    adjacency = [[] for _ in range(n)]

    for i in range(n - 1):
        source_value = values[i]
        max_between = float("-inf")
        for j in range(i + 1, n):
            if max_between < min(source_value, values[j]):
                adjacency[i].append(j)
                adjacency[j].append(i)
            max_between = max(max_between, values[j])
    return adjacency


def graph_metrics(adjacency: list[list[int]]) -> dict[str, float]:
    """Compute average degree, diameter, and average path length."""

    n = len(adjacency)
    if n == 0:
        return {
            "average_degree": 0.0,
            "network_diameter": 0.0,
            "average_path_length": 0.0,
        }

    total_pair_distance = 0
    pair_count = 0
    diameter = 0

    for start in range(n):
        distances = _bfs_distances(adjacency, start)
        diameter = max(diameter, max(distances))
        for distance in distances[start + 1 :]:
            total_pair_distance += distance
            pair_count += 1

    average_degree = float(sum(len(neighbors) for neighbors in adjacency) / n)
    average_path_length = float(total_pair_distance / pair_count) if pair_count else 0.0
    return {
        "average_degree": average_degree,
        "network_diameter": float(diameter),
        "average_path_length": average_path_length,
    }


def _bfs_distances(adjacency: list[list[int]], start: int) -> list[int]:
    distances = [-1] * len(adjacency)
    distances[start] = 0
    queue: deque[int] = deque([start])

    while queue:
        node = queue.popleft()
        next_distance = distances[node] + 1
        for neighbor in adjacency[node]:
            if distances[neighbor] == -1:
                distances[neighbor] = next_distance
                queue.append(neighbor)

    if any(distance < 0 for distance in distances):
        raise ValueError("Visibility graph is disconnected.")
    return distances
