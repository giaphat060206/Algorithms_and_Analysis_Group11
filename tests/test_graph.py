"""
Unit tests for Graph data structure
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from core.graph import Graph

def test_node_count_validation():
    """Test that node count is correctly maintained"""
    graph = Graph()
    
    # Empty graph should have 0 nodes
    assert graph.get_node_count() == 0
    
    # Add nodes and verify count
    graph.add_node(1)
    assert graph.get_node_count() == 1
    
    graph.add_node(2)
    graph.add_node(3)
    assert graph.get_node_count() == 3
    
    # Adding duplicate node should not increase count
    graph.add_node(2)
    assert graph.get_node_count() == 3


def test_edge_count_density():
    """Test edge count matches expected density"""
    graph = Graph()
    
    # Create a small graph with known density
    nodes = [1, 2, 3, 4, 5]
    for node in nodes:
        graph.add_node(node)
    
    # Add some edges for sparse graph (density ~0.2 for directed graph)
    # Max possible edges = n*(n-1) = 5*4 = 20
    graph.add_edge(1, 2, 10.0, [5]*24)
    graph.add_edge(1, 3, 15.0, [6]*24)
    graph.add_edge(2, 4, 12.0, [7]*24)
    graph.add_edge(3, 5, 8.0, [4]*24)
    # 4 edges out of 20 possible = density 0.2
    
    expected_edges = 4
    actual_edges = graph.get_edge_count()
    assert actual_edges == expected_edges
    
    # Check density calculation (approximate)
    n = graph.get_node_count()
    max_edges = n * (n - 1)
    density = actual_edges / max_edges
    assert 0.15 < density < 0.25  # Approximately 0.2


def test_edge_weight_range_validation():
    """Test that edge weights are in valid ranges"""
    graph = Graph()
    graph.add_node(1)
    graph.add_node(2)
    
    # Valid edge
    valid_times = [5.0, 6.0, 7.0] + [8.0]*21  # 24 positive times
    graph.add_edge(1, 2, 10.5, valid_times)
    
    # Check the edge was added and weights are valid
    neighbors = graph.get_neighbors(1)
    assert len(neighbors) == 1
    neighbor, distance, times = neighbors[0]
    assert neighbor == 2
    assert distance > 0  # Distance should be positive
    assert len(times) == 24  # Should have 24 times
    assert all(t > 0 for t in times)  # All times should be positive
    
    # Test invalid distance (should be rejected or raise error)
    try:
        graph.add_edge(1, 2, -5.0, valid_times)  # Negative distance
        # If it doesn't raise error, check that it wasn't added
        neighbors_after = graph.get_neighbors(1)
        assert len(neighbors_after) == 1  # Should still be 1
    except ValueError:
        pass  # Expected
    
    # Test invalid times (wrong length)
    try:
        graph.add_edge(1, 2, 10.0, [5.0]*23)  # Only 23 times
        neighbors_after = graph.get_neighbors(1)
        assert len(neighbors_after) == 1  # Should still be 1
    except ValueError:
        pass  # Expected
    
    # Test negative times
    try:
        invalid_times = [5.0]*23 + [-1.0]  # Negative time
        graph.add_edge(1, 2, 10.0, invalid_times)
        neighbors_after = graph.get_neighbors(1)
        assert len(neighbors_after) == 1  # Should still be 1
    except ValueError:
        pass  # Expected


def test_adjacency_list_structure_validation():
    """Test that adjacency list maintains correct structure"""
    graph = Graph()
    
    # Initially should be empty dict
    assert isinstance(graph.adjacency_list, dict)
    assert len(graph.adjacency_list) == 0
    
    # Add nodes
    graph.add_node(1)
    graph.add_node(2)
    assert 1 in graph.adjacency_list
    assert 2 in graph.adjacency_list
    assert isinstance(graph.adjacency_list[1], list)
    assert isinstance(graph.adjacency_list[2], list)
    assert len(graph.adjacency_list[1]) == 0
    assert len(graph.adjacency_list[2]) == 0
    
    # Add edge
    times = [5.0]*24
    graph.add_edge(1, 2, 10.0, times)
    
    # Check structure
    assert len(graph.adjacency_list[1]) == 1
    edge = graph.adjacency_list[1][0]
    assert isinstance(edge, tuple)
    assert len(edge) == 3
    neighbor, distance, edge_times = edge
    assert neighbor == 2
    assert isinstance(distance, (int, float))
    assert distance > 0
    assert isinstance(edge_times, list)
    assert len(edge_times) == 24
    assert all(isinstance(t, (int, float)) for t in edge_times)
    assert all(t > 0 for t in edge_times)

if __name__ == "__main__":
    # Run tests
    test_functions = [
        test_node_count_validation,
        test_edge_count_density,
        test_edge_weight_range_validation,
        test_adjacency_list_structure_validation
    ]
    
    passed = 0
    failed = 0
    
    for test_func in test_functions:
        try:
            test_func()
            print(f"✓ {test_func.__name__}")
            passed += 1
        except Exception as e:
            print(f"✗ {test_func.__name__}: {e}")
            failed += 1
    
    print(f"\nResults: {passed} passed, {failed} failed")
