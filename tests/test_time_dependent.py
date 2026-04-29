"""
Tests for time-dependent Dijkstra behavior (small crafted graphs).
"""

from core.graph import Graph
from algorithms.pathfinder import PathFinder


def test_time_dependent_choice_prefers_offpeak_route():
    # Graph layout:
    # 1 -> 2 (direct) : time spikes at hour 0 to 50, otherwise 1
    # 1 -> 3 : time 10 at all hours
    # 3 -> 2 : time 10 at all hours
    graph = Graph()
    graph.add_node(1)
    graph.add_node(2)
    graph.add_node(3)

    times_direct = [1] * 24
    times_direct[0] = 50

    times_indirect = [10] * 24

    graph.add_edge(1, 2, 5, times_direct)
    graph.add_edge(1, 3, 6, times_indirect)
    graph.add_edge(3, 2, 6, times_indirect)

    pf = PathFinder(graph)

    # At hour 0, direct route is 50 vs indirect 20 -> indirect should be chosen
    p0 = pf.find_shortest_time_path(1, 2, hour=0)
    assert p0 is not None
    assert p0.total_travel_time == 20
    assert p0.nodes == [1, 3, 2]

    # At hour 1, direct route is 1 which is faster than indirect 20 -> direct chosen
    p1 = pf.find_shortest_time_path(1, 2, hour=1)
    assert p1 is not None
    assert p1.total_travel_time == 1
    assert p1.nodes == [1, 2]
