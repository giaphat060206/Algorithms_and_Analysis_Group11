"""
Unit tests for query processing and validation logic.
Uses unittest for dependency-free execution.
"""

import unittest
import sys
import os

# Add the project root to sys.path
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(__file__), '..')))

from core.graph import Graph
from query.query import Query
from query.query_processor import QueryProcessor
from data.graph_generator import GraphGenerator
import time

class TestQueryProcessing(unittest.TestCase):
    
    def setUp(self):
        """Create a sample graph for testing."""
        self.graph = Graph()
        for i in range(1, 11):
            self.graph.add_node(i)
        
        # Add some edges: 1 -> 2 -> 3
        times = [5.0] * 24
        self.graph.add_edge(1, 2, 10.0, times)
        self.graph.add_edge(2, 3, 10.0, times)
        
        self.processor = QueryProcessor(self.graph)

    def test_valid_query_structure(self):
        """Test that a valid query is accepted and processed."""
        query = Query(source=1, destination=3, hour=14)
        result = self.processor.process_query(query)
        
        self.assertTrue(result['valid'])
        self.assertEqual(result['error'], "")

    def test_invalid_source_node(self):
        """Test query with a source node that doesn't exist."""
        query = Query(source=99, destination=3)
        result = self.processor.process_query(query)
        
        self.assertFalse(result['valid'])
        self.assertIn("Source node 99 does not exist", result['error'])

    def test_invalid_destination_node(self):
        """Test query with a destination node that doesn't exist."""
        query = Query(source=1, destination=99)
        result = self.processor.process_query(query)
        
        self.assertFalse(result['valid'])
        self.assertIn("Destination node 99 does not exist", result['error'])

    def test_source_equals_destination(self):
        """Test query where source and destination are the same."""
        query = Query(source=1, destination=1)
        result = self.processor.process_query(query)
        
        self.assertFalse(result['valid'])
        self.assertIn("Source and destination nodes cannot be the same", result['error'])

    def test_avoid_source_conflict(self):
        """Test error when the source node is also in the avoid list."""
        query = Query(source=1, destination=3, avoid_nodes={1})
        result = self.processor.process_query(query)
        
        self.assertFalse(result['valid'])
        self.assertIn("Conflict - Source node 1 is in avoid_nodes list", result['error'])

    def test_avoid_destination_conflict(self):
        """Test error when the destination node is also in the avoid list."""
        query = Query(source=1, destination=3, avoid_nodes={3})
        result = self.processor.process_query(query)
        
        self.assertFalse(result['valid'])
        self.assertIn("Conflict - Destination node 3 is in avoid_nodes list", result['error'])

    def test_invalid_avoid_node(self):
        """Test query with a non-existent node in the avoid list."""
        query = Query(source=1, destination=3, avoid_nodes={99})
        result = self.processor.process_query(query)
        
        self.assertFalse(result['valid'])
        self.assertIn("Avoid node 99 does not exist", result['error'])

    def test_batch_processing(self):
        """Test processing multiple queries at once."""
        queries = [
            Query(1, 3),
            Query(1, 99), # Invalid
            Query(2, 3)
        ]
        results = self.processor.process_batch_queries(queries)
        
        self.assertEqual(len(results), 3)
        self.assertTrue(results[0]['valid'])
        self.assertFalse(results[1]['valid'])
        self.assertTrue(results[2]['valid'])

class TestQueryFullIntegration(unittest.TestCase):
    """
    Comprehensive integration tests on a large-scale 10,000-node graph.
    Tests spatial constraints, temporal variations, and performance.
    """
    
    @classmethod
    def setUpClass(cls):
        """Generate a 10,000-node graph once for all tests in this class."""
        print("\n[Setup] Generating 10,000-node graph for integration tests...")
        start_time = time.time()
        cls.graph = GraphGenerator.generate_graph(10000)
        cls.processor = QueryProcessor(cls.graph)
        duration = time.time() - start_time
        print(f"[Setup] Graph generated in {duration:.2f} seconds.")
        
        # Source at top-left (0,0), Destination at bottom-right (99,99)
        cls.source = 0
        cls.destination = 9999

    def test_large_scale_no_constraints(self):
        """Test basic pathfinding on a 10,000-node graph without any constraints."""
        query = Query(source=self.source, destination=self.destination, hour=0)
        result = self.processor.process_query(query)
        
        self.assertTrue(result['valid'])
        self.assertIsNotNone(result['time_path'])
        
        path_obj = result['time_path']
        self.assertGreater(len(path_obj.nodes), 0)
        self.assertEqual(path_obj.nodes[0], self.source)
        self.assertEqual(path_obj.nodes[-1], self.destination)
        self.assertGreater(path_obj.total_distance, 0)
        self.assertGreater(path_obj.total_travel_time, 0)

    def test_rush_hour_variations(self):
        """Test how travel time changes during different hours (rush hour vs off-peak)."""
        hours_to_test = [0, 7, 14, 19, 23]
        results = {}
        
        for h in hours_to_test:
            query = Query(source=self.source, destination=self.destination, hour=h)
            res = self.processor.process_query(query)
            self.assertTrue(res['valid'])
            self.assertIsNotNone(res['time_path'])
            results[h] = res['time_path'].total_travel_time
        
        # Rush hours (7, 19) should generally be slower (higher time) than off-peak (0, 23)
        print(f"\n[Temporal Test] Travel times: {results}")
        
        self.assertGreater(results[7], results[0], "Morning rush hour should be slower than midnight")
        self.assertGreater(results[19], results[0], "Evening rush hour should be slower than midnight")
        self.assertGreater(results[7], results[23], "Morning rush hour should be slower than late night")

    def test_avoid_nodes_constraints(self):
        """Test pathfinding while avoiding specific nodes that would normally be on the path."""
        # 1. Get baseline path
        baseline_query = Query(source=self.source, destination=self.destination, hour=12)
        baseline_res = self.processor.process_query(baseline_query)
        self.assertIsNotNone(baseline_res['time_path'])
        baseline_path = baseline_res['time_path'].nodes
        
        # 2. Pick some nodes from the middle of the path to avoid
        # Ensure we don't avoid source or destination
        start_idx = max(1, len(baseline_path)//3)
        end_idx = min(len(baseline_path)-1, len(baseline_path)//2)
        nodes_to_avoid = set(baseline_path[start_idx : end_idx])
        
        if not nodes_to_avoid:
            # Fallback if path is very short
            nodes_to_avoid = {baseline_path[1]} if len(baseline_path) > 2 else set()

        if nodes_to_avoid:
            # 3. Query with avoid_nodes
            avoid_query = Query(source=self.source, destination=self.destination, hour=12, avoid_nodes=nodes_to_avoid)
            avoid_res = self.processor.process_query(avoid_query)
            
            self.assertTrue(avoid_res['valid'])
            self.assertIsNotNone(avoid_res['time_path'])
            
            # Check that none of the avoided nodes are in the new path
            new_path_set = set(avoid_res['time_path'].nodes)
            intersection = new_path_set.intersection(nodes_to_avoid)
            self.assertEqual(len(intersection), 0, f"Path contains avoided nodes: {intersection}")
            
            # The new path should be different
            self.assertNotEqual(baseline_path, avoid_res['time_path'].nodes)

    def test_avoid_edges_constraints(self):
        """Test pathfinding while avoiding specific edges."""
        # 1. Get baseline path
        baseline_query = Query(source=self.source, destination=self.destination, hour=12)
        baseline_res = self.processor.process_query(baseline_query)
        self.assertIsNotNone(baseline_res['time_path'])
        baseline_path = baseline_res['time_path'].nodes
        
        # 2. Pick an edge from the path to avoid: (u, v)
        if len(baseline_path) >= 2:
            idx = len(baseline_path)//2
            u = baseline_path[idx]
            v = baseline_path[idx+1]
            edges_to_avoid = {(u, v)}
            
            # 3. Query with avoid_edges
            avoid_query = Query(source=self.source, destination=self.destination, hour=12, avoid_edges=edges_to_avoid)
            avoid_res = self.processor.process_query(avoid_query)
            
            self.assertTrue(avoid_res['valid'])
            self.assertIsNotNone(avoid_res['time_path'])
            
            # Verify edge (u, v) is not in path
            path = avoid_res['time_path'].nodes
            path_edges = set(zip(path[:-1], path[1:]))
            self.assertNotIn((u, v), path_edges)
            self.assertNotIn((v, u), path_edges) # Should be bidirectional

    def test_combined_constraints(self):
        """Test combining avoided nodes, avoided edges, and rush hour variations."""
        # 1. Get baseline path
        baseline_query = Query(source=self.source, destination=self.destination, hour=12)
        baseline_res = self.processor.process_query(baseline_query)
        self.assertIsNotNone(baseline_res['time_path'])
        baseline_path = baseline_res['time_path'].nodes
        
        if len(baseline_path) < 5:
            # Fallback if path is too short
            return

        # 2. Pick constraints from the path (avoiding source/dest)
        # Avoid a node
        node_idx = max(1, len(baseline_path)//4)
        avoid_nodes = {baseline_path[node_idx]}
        
        # Avoid an edge
        edge_idx = max(1, len(baseline_path)//2)
        u = baseline_path[edge_idx]
        v = baseline_path[edge_idx + 1]
        avoid_edges = {(u, v)}
        
        query = Query(
            source=self.source, 
            destination=self.destination, 
            hour=19, # Evening rush hour
            avoid_nodes=avoid_nodes,
            avoid_edges=avoid_edges
        )
        
        result = self.processor.process_query(query)
        
        self.assertTrue(result['valid'])
        self.assertIsNotNone(result['time_path'], f"No path found avoiding node {avoid_nodes} and edge {avoid_edges}")
        
        # Verify constraints
        path_set = set(result['time_path'].nodes)
        self.assertTrue(path_set.isdisjoint(avoid_nodes))
        
        path_edges = set(zip(result['time_path'].nodes[:-1], result['time_path'].nodes[1:]))
        for edge in avoid_edges:
            self.assertNotIn(edge, path_edges)
            self.assertNotIn((edge[1], edge[0]), path_edges)

if __name__ == "__main__":
    unittest.main()
