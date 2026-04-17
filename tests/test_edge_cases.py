"""
Edge case and integration tests
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

def test_single_node_graph():
    """TODO: Test with minimal graph (1 node)"""
    pass

def test_disconnected_graph():
    """TODO: Test graph with disconnected components"""
    pass

def test_all_nodes_avoided():
    """TODO: Test when all neighbors are avoided"""
    pass

def test_large_scale():
    """TODO: Test with thousands of nodes"""
    pass

def test_all_edges_same_distance():
    """TODO: Test with uniform edge weights"""
    pass

def test_hourly_variation_impact():
    """TODO: Test that different hours produce different times"""
    pass

def test_query_then_update_times():
    """TODO: Test updating travel times and re-querying"""
    pass

# Input parsing edge case tests

def test_valid_node_ids():
    """Test parsing with valid node IDs"""
    from core.graph import Graph
    from query.query import Query
    
    graph = Graph()
    graph.add_node(1)
    graph.add_node(2)
    graph.add_node(3)
    
    # Test valid integer node IDs
    query = Query(1, 2, 0)
    assert query.is_valid(graph)[0] == True
    
    query = Query("1", "2", 0)  # String IDs that are numeric
    assert query.is_valid(graph)[0] == True

def test_invalid_node_ids():
    """Test parsing with invalid node IDs"""
    from core.graph import Graph
    from query.query import Query
    
    graph = Graph()
    graph.add_node(1)
    graph.add_node(2)
    
    # Test non-existent node IDs
    query = Query(1, 999, 0)
    valid, error = query.is_valid(graph)
    assert valid == False
    assert "does not exist" in error
    
    query = Query(999, 2, 0)
    valid, error = query.is_valid(graph)
    assert valid == False
    assert "does not exist" in error
    
    # Test same source and destination
    query = Query(1, 1, 0)
    valid, error = query.is_valid(graph)
    assert valid == False
    assert "cannot be the same" in error

def test_valid_hour_values():
    """Test parsing with valid hour values"""
    from core.graph import Graph
    from query.query import Query
    
    graph = Graph()
    graph.add_node(1)
    graph.add_node(2)
    
    # Test boundary values
    query = Query(1, 2, 0)
    assert query.is_valid(graph)[0] == True
    
    query = Query(1, 2, 23)
    assert query.is_valid(graph)[0] == True
    
    query = Query(1, 2, 12)
    assert query.is_valid(graph)[0] == True

def test_invalid_hour_values():
    """Test parsing with invalid hour values"""
    from core.graph import Graph
    from query.query import Query
    
    graph = Graph()
    graph.add_node(1)
    graph.add_node(2)
    
# Test hour normalization via modulo
    # Query normalizes hours to 0-23 range automatically in __init__
    query = Query(1, 2, -1)
    assert query.hour == 23  # -1 % 24 = 23
    valid, error = query.is_valid(graph)
    assert valid == True  # Valid after normalization

    # Test hour > 23 normalization
    query = Query(1, 2, 24)
    assert query.hour == 0  # 24 % 24 = 0
    valid, error = query.is_valid(graph)
    assert valid == True  # Valid after normalization

    query = Query(1, 2, 100)
    assert query.hour == 4  # 100 % 24 = 4
    valid, error = query.is_valid(graph)
    assert valid == True  # Valid after normalization

def test_malformed_avoidance_sets():
    """Test parsing with malformed avoidance sets"""
    from core.graph import Graph
    from query.query import Query
    
    graph = Graph()
    graph.add_node(1)
    graph.add_node(2)
    graph.add_node(3)
    graph.add_node(4)
    
    # Test invalid avoid node IDs
    query = Query(1, 2, 0, avoid_nodes=[999])
    valid, error = query.is_valid(graph)
    assert valid == False
    assert "does not exist" in error
    
    # Test invalid avoid edge endpoints
    query = Query(1, 2, 0, avoid_edges=[(1, 999)])
    valid, error = query.is_valid(graph)
    assert valid == False
    assert "endpoints that do not exist" in error
    
    query = Query(1, 2, 0, avoid_edges=[(999, 2)])
    valid, error = query.is_valid(graph)
    assert valid == False
    assert "endpoints that do not exist" in error

def test_parse_query_line_valid():
    """Test _parse_query_line with valid inputs"""
    from utils.io_handler import IOHandler
    
    # Basic query
    query = IOHandler._parse_query_line("1 2 | | ")
    assert query["source"] == "1"
    assert query["destination"] == "2"
    assert query["avoid_nodes"] == []
    assert query["avoid_edges"] == []
    
    # With avoid nodes
    query = IOHandler._parse_query_line("1 2 | 3,4 | ")
    assert query["avoid_nodes"] == ["3", "4"]
    
    # With avoid edges
    query = IOHandler._parse_query_line("1 2 | | (1,3),(2,4)")
    assert query["avoid_edges"] == [("1", "3"), ("2", "4")]
    
    # Mixed
    query = IOHandler._parse_query_line("1 2 | 3 | (1,3)")
    assert query["avoid_nodes"] == ["3"]
    assert query["avoid_edges"] == [("1", "3")]

def test_parse_query_line_malformed():
    """Test _parse_query_line with malformed inputs"""
    from utils.io_handler import IOHandler
    
    # Missing destination
    try:
        IOHandler._parse_query_line("1 | | ")
        assert False, "Should raise ValueError"
    except ValueError as e:
        assert "Invalid source/destination" in str(e)
    
    # Too many parts
    query = IOHandler._parse_query_line("1 2 | 3 | (1,3) | extra")
    assert query["source"] == "1"
    assert query["destination"] == "2"
    assert query["avoid_nodes"] == ["3"]
    assert query["avoid_edges"] == [("1", "3")]
    
    # Malformed edges
    query = IOHandler._parse_query_line("1 2 | | (1,3")
    assert query["avoid_edges"] == [("1", "3")]
    
    # Empty edge
    query = IOHandler._parse_query_line("1 2 | | ()")
    assert query["avoid_edges"] == []

if __name__ == "__main__":
    # Run tests
    test_functions = [
        test_valid_node_ids,
        test_invalid_node_ids,
        test_valid_hour_values,
        test_invalid_hour_values,
        test_malformed_avoidance_sets,
        test_parse_query_line_valid,
        test_parse_query_line_malformed
    ]
    
    for test_func in test_functions:
        try:
            test_func()
            print(f"✅ {test_func.__name__} passed")
        except Exception as e:
            print(f"❌ {test_func.__name__} failed: {e}")
