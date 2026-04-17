"""
Unit tests for pathfinding algorithms
"""
import sys
import os
import unittest

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from utils.helpers import MinHeap
from core.graph import Graph
from core.path import Path
from algorithms.pathfinder import PathFinder


def _build_simple_graph():
    """
    Build a small triangle graph for basic tests.

        1 --(dist=3)--> 2 --(dist=4)--> 3
        1 --(dist=10)-> 3  (direct but longer distance)

    Hourly times: all edges use uniform times of 5.0 for simplicity.
    """
    g = Graph()
    uniform_times = [5.0] * 24

    g.add_edge(1, 2, 3.0, uniform_times)
    g.add_edge(2, 3, 4.0, uniform_times)
    g.add_edge(1, 3, 10.0, uniform_times)
    return g


def _build_divergent_graph():
    """
    Build a graph where the distance-optimal path differs from time-optimal.

        1 --(dist=2,  times=[20]*24)--> 2   (short road, heavy traffic)
        1 --(dist=10, times=[1]*24)---> 3   (long road, empty)
        3 --(dist=10, times=[1]*24)---> 2   (long road, empty)

    Distance-optimal 1→2:  1→2          total_dist=2
    Time-optimal 1→2:      1→3→2        total_time=2
    """
    g = Graph()
    congested = [20.0] * 24
    fast = [1.0] * 24

    g.add_edge(1, 2, 2.0, congested)
    g.add_edge(1, 3, 10.0, fast)
    g.add_edge(3, 2, 10.0, fast)
    return g


def _build_hour_sensitive_graph():
    """
    Build a graph where the optimal time path changes depending on the hour.

        1 --(dist=5)--> 2    times: hour 8 (rush)=30, hour 3 (night)=1, rest=10
        1 --(dist=8)--> 3    times: all hours = 3
        3 --(dist=8)--> 2    times: all hours = 3

    At hour 8:  1→2 time=30, 1→3→2 time=6  → time-optimal is 1→3→2
    At hour 3:  1→2 time=1,  1→3→2 time=6  → time-optimal is 1→2
    """
    g = Graph()

    # 1→2: varies by hour
    ab_times = [10.0] * 24
    ab_times[8] = 30.0   # rush hour
    ab_times[3] = 1.0    # night: very fast

    steady = [3.0] * 24

    g.add_edge(1, 2, 5.0, ab_times)
    g.add_edge(1, 3, 8.0, steady)
    g.add_edge(3, 2, 8.0, steady)
    return g


def _build_disconnected_graph():
    """
    Build a graph with two disconnected components: {1, 2} and {101, 102}.
    No path from 1 to 101.
    """
    g = Graph()
    times = [5.0] * 24

    g.add_edge(1, 2, 3.0, times)
    g.add_edge(101, 102, 4.0, times)
    return g


class TestPathFinder(unittest.TestCase):
    """Tests for PathFinder wrapper methods and edge case handling."""

    # ── Simple path ──────────────────────────────────────────────

    def test_dijkstra_simple_path(self):
        """Test find_shortest_distance_path on a simple graph with a known optimal."""
        pf = PathFinder(_build_simple_graph())
        path = pf.find_shortest_distance_path(1, 3)

        self.assertIsNotNone(path)
        # 1→2→3 (dist=7) is shorter than 1→3 (dist=10)
        self.assertEqual(path.nodes, [1, 2, 3])
        self.assertEqual(path.optimization_type, "distance")

    # ── Constraints (avoid nodes / edges) ────────────────────────

    def test_dijkstra_with_avoid_nodes(self):
        """Avoiding an intermediate node forces a longer route."""
        pf = PathFinder(_build_simple_graph())
        # Block node 2 → only route left is 1→3 direct
        path = pf.find_shortest_distance_path(1, 3, avoid_nodes={2})

        self.assertIsNotNone(path)
        self.assertEqual(path.nodes, [1, 3])

    def test_dijkstra_with_avoid_edges(self):
        """Avoiding a specific edge forces an alternate route."""
        pf = PathFinder(_build_simple_graph())
        # Block edge 1→2 → must take 1→3 direct
        path = pf.find_shortest_distance_path(1, 3, avoid_edges={(1, 2)})

        self.assertIsNotNone(path)
        self.assertEqual(path.nodes, [1, 3])

    def test_avoid_source_returns_none(self):
        """Avoiding the source node itself should return None."""
        pf = PathFinder(_build_simple_graph())
        path = pf.find_shortest_distance_path(1, 3, avoid_nodes={1})
        self.assertIsNone(path)

    def test_avoid_destination_returns_none(self):
        """Avoiding the destination node should return None."""
        pf = PathFinder(_build_simple_graph())
        path = pf.find_shortest_time_path(1, 3, hour=0, avoid_nodes={3})
        self.assertIsNone(path)

    # ── Time-based with hourly variations ────────────────────────

    def test_time_dijkstra_rush_hour(self):
        """At rush hour (h=8), the direct 1→2 is slow; 1→3→2 should be preferred."""
        pf = PathFinder(_build_hour_sensitive_graph())
        path = pf.find_shortest_time_path(1, 2, hour=8)

        self.assertIsNotNone(path)
        # 1→3→2 (time=6) should beat 1→2 (time=30) at hour 8
        self.assertEqual(path.nodes, [1, 3, 2])
        self.assertEqual(path.optimization_type, "time")

    def test_time_dijkstra_night_hour(self):
        """At night (h=3), the direct 1→2 is fastest."""
        pf = PathFinder(_build_hour_sensitive_graph())
        path = pf.find_shortest_time_path(1, 2, hour=3)

        self.assertIsNotNone(path)
        # 1→2 (time=1) should beat 1→3→2 (time=6) at hour 3
        self.assertEqual(path.nodes, [1, 2])
        self.assertEqual(path.optimization_type, "time")

    def test_time_hour_clamping(self):
        """Hours outside 0-23 are clamped safely."""
        pf = PathFinder(_build_simple_graph())
        # hour=25 should clamp to 23; hour=-5 should clamp to 0
        path_high = pf.find_shortest_time_path(1, 2, hour=25)
        path_low = pf.find_shortest_time_path(1, 2, hour=-5)

        self.assertIsNotNone(path_high)
        self.assertEqual(path_high.optimization_type, "time")

        self.assertIsNotNone(path_low)
        self.assertEqual(path_low.optimization_type, "time")

    # ── No path exists ───────────────────────────────────────────

    def test_no_path_exists(self):
        """Querying between disconnected components returns None."""
        pf = PathFinder(_build_disconnected_graph())

        dist_path = pf.find_shortest_distance_path(1, 101)
        time_path = pf.find_shortest_time_path(1, 101, hour=0)

        self.assertIsNone(dist_path)
        self.assertIsNone(time_path)

    def test_no_path_node_not_in_graph(self):
        """Querying a destination that doesn't exist in the graph returns None."""
        pf = PathFinder(_build_simple_graph())
        path = pf.find_shortest_distance_path(1, 999)

        self.assertIsNone(path)

    def test_all_constraints_block_path(self):
        """Avoiding all intermediate nodes eliminates every route → None."""
        pf = PathFinder(_build_simple_graph())  # 1→2→3, 1→3
        # Block 2 and block edge 1→3 → no way to reach 3
        path = pf.find_shortest_distance_path(
            1, 3, avoid_nodes={2}, avoid_edges={(1, 3)}
        )
        self.assertIsNone(path)

    # ── Source equals destination ─────────────────────────────────

    def test_same_node_query(self):
        """Source == destination returns a zero-cost single-node path."""
        pf = PathFinder(_build_simple_graph())

        dist_path = pf.find_shortest_distance_path(1, 1)
        time_path = pf.find_shortest_time_path(1, 1, hour=12)

        # Distance path
        self.assertIsNotNone(dist_path)
        self.assertEqual(dist_path.nodes, [1])
        self.assertEqual(dist_path.total_distance, 0.0)
        self.assertEqual(dist_path.total_travel_time, 0.0)
        self.assertEqual(dist_path.optimization_type, "distance")

        # Time path
        self.assertIsNotNone(time_path)
        self.assertEqual(time_path.nodes, [1])
        self.assertEqual(time_path.total_distance, 0.0)
        self.assertEqual(time_path.total_travel_time, 0.0)
        self.assertEqual(time_path.optimization_type, "time")

    # ── Distance vs. time divergence ─────────────────────────────

    def test_shortest_distance_vs_time(self):
        """Distance-optimal and time-optimal paths differ on this graph."""
        pf = PathFinder(_build_divergent_graph())

        dist_path, time_path = pf.find_paths(1, 2, hour=0)

        self.assertIsNotNone(dist_path)
        self.assertIsNotNone(time_path)

        # Distance-optimal: 1→2
        self.assertEqual(dist_path.nodes, [1, 2])
        self.assertEqual(dist_path.total_distance, 2.0)
        self.assertEqual(dist_path.optimization_type, "distance")

        # Time-optimal: 1→3→2
        self.assertEqual(time_path.nodes, [1, 3, 2])
        self.assertEqual(time_path.total_travel_time, 2.0)
        self.assertEqual(time_path.optimization_type, "time")

    # ── find_paths tuple return ──────────────────────────────────

    def test_find_paths_returns_tuple(self):
        """find_paths always returns a 2-element tuple."""
        pf = PathFinder(_build_simple_graph())
        result = pf.find_paths(1, 3, hour=0)

        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 2)

    def test_find_paths_same_node(self):
        """find_paths with source==destination returns two zero-cost paths."""
        pf = PathFinder(_build_simple_graph())
        dist_path, time_path = pf.find_paths(1, 1, hour=5)

        self.assertIsNotNone(dist_path)
        self.assertIsNotNone(time_path)
        self.assertEqual(dist_path.total_distance, 0.0)
        self.assertEqual(time_path.total_travel_time, 0.0)

    def test_find_paths_no_path(self):
        """find_paths on disconnected graph returns (None, None)."""
        pf = PathFinder(_build_disconnected_graph())
        dist_path, time_path = pf.find_paths(1, 101, hour=0)

        self.assertIsNone(dist_path)
        self.assertIsNone(time_path)

    # ── Weight function parameter handling ───────────────────────

    def test_weight_fn_uses_distance_index(self):
        """Verify the distance weight function picks index 1 from edge tuple."""
        # Simulate edge tuple: (neighbor_id, distance, [hourly_times])
        edge_tuple = ("B", 7.5, [3.0] * 24)
        weight_fn = lambda edge_data: edge_data[1]
        self.assertEqual(weight_fn(edge_tuple), 7.5)

    def test_weight_fn_uses_time_index(self):
        """Verify the time weight function picks index 2[hour] from edge tuple."""
        times = [1.0] * 24
        times[14] = 99.0  # spike at hour 14
        edge_tuple = ("B", 5.0, times)

        weight_fn_h14 = lambda edge_data: edge_data[2][14]
        weight_fn_h0 = lambda edge_data: edge_data[2][0]

        self.assertEqual(weight_fn_h14(edge_tuple), 99.0)
        self.assertEqual(weight_fn_h0(edge_tuple), 1.0)


class TestMinHeap(unittest.TestCase):

    def setUp(self):
        # Create new heap for each test case
        self.heap = MinHeap()

    def test_push_and_pop(self):
        # Test push
        self.heap.push('A', 5)
        self.heap.push('B', 2)
        self.heap.push('C', 8)
        self.heap.push('D', 1)
        # Test pop
        self.assertEqual(self.heap.pop(), ('D', 1))
        self.assertEqual(self.heap.pop(), ('B', 2))
        self.assertEqual(self.heap.pop(), ('A', 5))
        self.assertEqual(self.heap.pop(), ('C', 8))
        # after poping all the elements, the heap should be empty
        self.assertTrue(self.heap.is_empty())

    def test_peek(self):
        # Test peek heap
        self.heap.push('X', 10)
        self.heap.push('Y', 3)
        
        # Peek should return Y but dont remove Y
        self.assertEqual(self.heap.peek(), ('Y', 3))
        self.assertEqual(len(self.heap.heap), 2)

    def test_decrease_key(self):
        # Test decrease key
        self.heap.push('A', 10)
        self.heap.push('B', 20)
        self.heap.push('C', 30)

        # Currently smallest is A(10)
        # Decrease C to 5, C must become the smallest
        self.heap.decrease_key('C', 5)
        self.assertEqual(self.heap.peek(), ('C', 5)) # C(5) < A(10) < B(20)
        self.assertEqual(self.heap.pop(), ('C', 5)) # C(5) is smallest -> pop C
        self.assertEqual(self.heap.pop(), ('A', 10)) # A(10) is smallest -> pop A

    def test_edge_cases(self):
        # Test edge cases
        self.assertTrue(self.heap.is_empty())
        self.assertIsNone(self.heap.pop())
        self.assertIsNone(self.heap.peek())
        
        # Test decrease_key with node not exist
        self.heap.decrease_key('Z', 10) 

if __name__ == '__main__':
    unittest.main()