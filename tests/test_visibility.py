from human_activity_monitoring.visibility import (
    build_horizontal_visibility_graph,
    build_natural_visibility_graph,
    graph_metrics,
)


def test_visibility_graph_metrics_for_simple_path() -> None:
    signal = [1.0, 2.0, 3.0]

    natural = build_natural_visibility_graph(signal)
    horizontal = build_horizontal_visibility_graph(signal)

    assert natural == [[1], [0, 2], [1]]
    assert horizontal == [[1], [0, 2], [1]]

    metrics = graph_metrics(natural)
    assert abs(metrics["average_degree"] - (4.0 / 3.0)) < 1e-9
    assert metrics["network_diameter"] == 2.0
    assert abs(metrics["average_path_length"] - (4.0 / 3.0)) < 1e-9
