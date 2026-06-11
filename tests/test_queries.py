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

    def test_hour_normalization(self):
        """Test that hours outside 0-23 are normalized via modulo."""
        query = Query(source=1, destination=3, hour=25) # 25 % 24 = 1
        self.assertEqual(query.hour, 1)
        
        query2 = Query(source=1, destination=3, hour=-1) # -1 % 24 = 23
        self.assertEqual(query2.hour, 23)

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

if __name__ == "__main__":
    unittest.main()
