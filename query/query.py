"""
Query class representing a user pathfinding query.
"""

class Query:
    """
    Represents a pathfinding query from a user.
    
    Attributes:
        source: Starting node ID
        destination: Destination node ID
        hour: Hour of day (0-23) for travel time lookup
        avoid_nodes: Set of node IDs to avoid (optional)
        avoid_edges: Set of edge tuples (from, to) to avoid (optional)
    """
    
    def __init__(self, source, destination, hour=0, avoid_nodes=None, avoid_edges=None):
        """
        Initialize a query.
        
        Args:
            source: Source node ID (mandatory)
            destination: Destination node ID (mandatory)
            hour: Hour of day (0-23) for travel time calculations (default: 0)
            avoid_nodes: Set of node IDs to avoid (optional)
            avoid_edges: Set of edge tuples (from, to) to avoid (optional)
        
        TODO: Store all parameters as instance attributes.
              Clamp hour to 0-23 range.
              Initialize avoid_nodes and avoid_edges to empty sets if None.
        """
        pass
    
    def is_valid(self, graph):
        """
        Validate the query against a graph.
        
        Args:
            graph: Graph object to validate against
        
        Returns:
            True if valid, False otherwise
        
        TODO: Check that:
              - source node exists in graph
              - destination node exists in graph
              - source ≠ destination
              - hour is in range 0-23
              - all avoid_nodes exist in graph
              - all avoid_edges have valid endpoints
        """
        pass
    
    def __repr__(self):
        """String representation.
        
        TODO: Return a detailed string representation like:
              Query(src=1, dst=5, hour=14, avoid_nodes={2,3}, avoid_edges={(1,2)})
        """
        pass
    
    def __str__(self):
        """Human-readable format.
        
        TODO: Return a readable string like:
              Query: 1 → 5 at hour 14, avoiding nodes: {2,3}, avoiding edges: {(1,2)}
        """
        pass
