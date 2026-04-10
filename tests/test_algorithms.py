"""
Unit tests for pathfinding algorithms
"""
import unittest
import sys
import os
from utils.helpers import MinHeap 

def test_dijkstra_simple_path():
    """TODO: Test Dijkstra on simple graph"""
    pass

def test_dijkstra_with_constraints():
    """TODO: Test Dijkstra with avoided nodes/edges"""
    pass

def test_time_dijkstra():
    """TODO: Test time-based Dijkstra with hourly variations"""
    pass

def test_no_path_exists():
    """TODO: Test when no path exists"""
    pass

def test_same_node_query():
    """TODO: Test query where source equals destination"""
    pass

def test_shortest_distance_vs_time():
    """TODO: Test that distance and time paths can differ"""
    pass

def test_algorithm_correctness():
    """TODO: Verify algorithms produce correct results"""
    pass

if __name__ == "__main__":
    # Run tests
    pass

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