"""
Edge case and integration tests
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

# Core edge case tests
def test_single_node_graph():
    from core.graph import Graph
    from query.query import Query
    from query.query_processor import QueryProcessor

    graph = Graph()
    graph.add_node(0)

    qp = QueryProcessor(graph)
    query = Query(0, 0)

    result = qp.process_query(query)

    assert result["valid"] is False
    print("Single node graph handled")

def test_disconnected_graph():
    from core.graph import Graph
    from query.query import Query
    from query.query_processor import QueryProcessor

    graph = Graph()
    graph.add_node(0)
    graph.add_node(1)

    qp = QueryProcessor(graph)
    query = Query(0, 1)

    result = qp.process_query(query)

    assert result["distance_path"] is None
    print("Disconnected graph handled")

def test_all_nodes_avoided():
    from data.graph_generator import GraphGenerator
    from query.query import Query
    from query.query_processor import QueryProcessor

    graph = GraphGenerator.generate_graph(100)
    qp = QueryProcessor(graph)

    all_nodes = list(graph.get_all_nodes())

    query = Query(all_nodes[0], all_nodes[-1], avoid_nodes=all_nodes)

    result = qp.process_query(query)

    assert result["distance_path"] is None
    print("All nodes avoided handled")

def test_large_scale():
    from data.graph_generator import GraphGenerator
    from query.query import Query
    from query.query_processor import QueryProcessor

    graph = GraphGenerator.generate_graph(10000)
    qp = QueryProcessor(graph)

    query = Query(0, 9999)

    result = qp.process_query(query)

    assert result["valid"] is True
    print("Large scale test passed")


def test_all_edges_same_distance():
    from core.graph import Graph
    from query.query import Query
    from query.query_processor import QueryProcessor

    graph = Graph()
    graph.add_node(1)
    graph.add_node(2)

    graph.add_edge(1, 2, 10, [5]*24)
    graph.add_edge(2, 1, 10, [5]*24)

    qp = QueryProcessor(graph)
    query = Query(1, 2)

    result = qp.process_query(query)

    assert result["distance_path"] is not None
    print("Uniform edge weights handled")

def test_hourly_variation_impact():
    from core.graph import Graph
    from query.query import Query
    from query.query_processor import QueryProcessor

    graph = Graph()
    graph.add_node(1)
    graph.add_node(2)

    times = [1]*24
    times[5] = 50  # spike at hour 5

    graph.add_edge(1, 2, 10, times)
    graph.add_edge(2, 1, 10, times)

    qp = QueryProcessor(graph)

    q1 = Query(1, 2, hour=5)
    q2 = Query(1, 2, hour=0)

    r1 = qp.process_query(q1)
    r2 = qp.process_query(q2)

    assert r1["time_path"].total_travel_time != r2["time_path"].total_travel_time
    print("Hourly variation affects results")

def test_query_then_update_times():
    from core.graph import Graph
    from query.query import Query
    from query.query_processor import QueryProcessor

    graph = Graph()
    graph.add_node(1)
    graph.add_node(2)

    graph.add_edge(1, 2, 10, [5]*24)
    graph.add_edge(2, 1, 10, [5]*24)

    qp = QueryProcessor(graph)

    q = Query(1, 2)
    r1 = qp.process_query(q)

    # Update times
    graph.adjacency_list[1][0] = (2, 10, [50]*24)

    r2 = qp.process_query(q)

    assert r1["time_path"].total_travel_time != r2["time_path"].total_travel_time
    print("Dynamic update works")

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
    from utils.io_handler import IOHandler

    query = IOHandler._parse_query_line("1 2 | | ")

    assert query.source == 1
    assert query.destination == 2
    assert query.avoid_nodes == set()
    assert query.avoid_edges == set()

    query = IOHandler._parse_query_line("1 2 | 3,4 | ")
    assert query.avoid_nodes == {3, 4}

    query = IOHandler._parse_query_line("1 2 | | (1,3),(2,4)")
    assert query.avoid_edges == {(1,3), (2,4)}

    print("parse_query_line valid cases passed")

def test_parse_query_line_malformed():
    from utils.io_handler import IOHandler

    try:
        IOHandler._parse_query_line("1 | | ")
        assert False
    except ValueError:
        pass

    query = IOHandler._parse_query_line("1 2 | | (1,3")
    assert (1,3) in query.avoid_edges

    print("Malformed parsing handled")

if __name__ == "__main__":
    # Run tests
    test_functions = [
        test_single_node_graph,
        test_disconnected_graph,
        test_all_nodes_avoided,
        test_large_scale,
        test_all_edges_same_distance,
        test_hourly_variation_impact,
        test_query_then_update_times,
        test_parse_query_line_valid,
        test_parse_query_line_malformed
    ]
    
    for test in test_functions:
        try:
            test()
            print(f"✔ {test.__name__}")
        except Exception as e:
            print(f"❌ {test.__name__}: {e}")