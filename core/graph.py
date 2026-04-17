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

from utils.constants import HOURS_PER_DAY

class Graph:
    """
    Represents a map as a graph with nodes (locations) and edges (roads).
    Uses adjacency list representation for memory efficiency with thousands of nodes.
    """
    
    def __init__(self):
        """Initialize an empty graph."""
        self.adjacency_list = {}  # {node_id: [(neighbor, distance, [times])]}
    
    def add_node(self, node_id):
        """Add a node to the graph.
        
        Args:
            node_id: Unique identifier for the node
        """
        if node_id not in self.adjacency_list:
            self.adjacency_list[node_id] = []
    
    def add_edge(self, from_node, to_node, distance, hourly_times):
        """Add an edge to the graph.
        
        Args:
            from_node: Source node ID
            to_node: Destination node ID
            distance: Fixed distance between nodes
            hourly_times: List of hourly travel times (count per HOURS_PER_DAY from constants)
        """
        if len(hourly_times) != HOURS_PER_DAY:
            raise ValueError(f"hourly_times must have exactly {HOURS_PER_DAY} values, got {len(hourly_times)}")
        if distance <= 0:
            raise ValueError("distance must be positive")
        if any(t <= 0 for t in hourly_times):
            raise ValueError("all hourly times must be positive")
        
        # Ensure nodes exist
        self.add_node(from_node)
        self.add_node(to_node)
        
        # Add edge
        self.adjacency_list[from_node].append((to_node, distance, hourly_times.copy()))
        pass
    
    def get_neighbors(self, node_id):
        """Get all outgoing edges from a node.
        
        Args:
            node_id: Node ID
        
        Returns:
            List of tuples: [(neighbor_id, distance, [times]), ...]
        """
        if node_id not in self.adjacency_list:
            return []
        return self.adjacency_list[node_id].copy()
    
    def get_all_nodes(self):
        """Get all node IDs in the graph.
        
        Returns:
            List of node IDs
        """
        return list(self.adjacency_list.keys())
    
    def get_node_count(self):
        """Get total number of nodes.
        
        Returns:
            Number of nodes
        """
        return len(self.adjacency_list)
    
    def get_edge_count(self):
        """Get total number of edges.
        
        Returns:
            Number of edges
        """
        return sum(len(neighbors) for neighbors in self.adjacency_list.values())
    
    def get_edge_data(self, from_node, to_node):
        """Get edge data between two nodes.
        
        Args:
            from_node: Source node ID
            to_node: Destination node ID
        
        Returns:
            Tuple (distance, [times]) or None if no edge
        """
        if from_node not in self.adjacency_list:
            return None
        for neighbor, distance, times in self.adjacency_list[from_node]:
            if neighbor == to_node:
                return (distance, times.copy())
        return None
