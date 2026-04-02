"""
Graph data structure using adjacency list representation.

Internal format:
    graph.adjacency_list = {
        node_id: [
            (neighbor_id, distance, [t0, t1, ..., t23]),  # Edge as tuple
            (neighbor_id, distance, [t0, t1, ..., t23]),
            ...
        ],
        ...
    }

This is memory-efficient and optimal for Dijkstra's algorithm.
"""

class Graph:
    """
    Represents a map as a graph with nodes (locations) and edges (roads).
    Uses adjacency list representation for memory efficiency with thousands of nodes.
    """
    
    def __init__(self):
        """Initialize an empty graph."""
        # TODO: Initialize adjacency_list as empty dictionary
        #       Structure: {node_id: [(neighbor, distance, [times])]}
        pass
    
    def add_node(self, node_id):
        """Add a node to the graph.
        
        Args:
            node_id: Unique identifier for the node
        """
        # TODO: Add node to adjacency_list if not already present
        pass
    
    def add_edge(self, from_node, to_node, distance, hourly_times):
        """Add an edge to the graph.
        
        Args:
            from_node: Source node ID
            to_node: Destination node ID
            distance: Fixed distance between nodes
            hourly_times: List of 24 travel times (one per hour)
        
        TODO: Validate hourly_times has exactly 24 values
        TODO: Ensure both nodes exist (call add_node if needed)
        TODO: Append edge as tuple (to_node, distance, hourly_times) to from_node's list
        """
        pass
    
    def get_neighbors(self, node_id):
        """Get all outgoing edges from a node.
        
        Args:
            node_id: Node ID
        
        Returns:
            List of tuples: [(neighbor_id, distance, [times]), ...]
        
        TODO: Return the list of edges from node_id
        TODO: Return empty list if node doesn't exist
        """
        pass
    
    def get_all_nodes(self):
        """Get all node IDs in the graph.
        
        Returns:
            List of node IDs
        
        TODO: Return list of all node IDs in adjacency_list
        """
        pass
    
    def get_node_count(self):
        """Get total number of nodes.
        
        Returns:
            Number of nodes
        
        TODO: Return count of nodes in adjacency_list
        """
        pass
    
    def get_edge_count(self):
        """Get total number of edges.
        
        Returns:
            Number of edges
        
        TODO: Sum the lengths of all neighbor lists in adjacency_list
        """
        pass
