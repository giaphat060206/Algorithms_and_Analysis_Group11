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
        # cast all parameters to the correct type
        self.source = int(source)
        self.destination = int(destination)
        self.hour = int(hour)
        self.avoid_nodes = {int(n) for n in avoid_nodes} if avoid_nodes else set()
        self.avoid_edges = {(int(u), int(v)) for u, v in avoid_edges} if avoid_edges else set()
    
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
        all_nodes = graph.get_all_nodes()

        # check the validity of the query with the graph
        if self.source not in all_nodes:
            return False, f"Error: Source node {self.source} does not exist in the graph"
        
        if self.destination not in all_nodes:
            return False, f"Error: Destination node {self.destination} does not exist in the graph"
            
        if self.source == self.destination:
            return False, "Error: Source and destination nodes cannot be the same"

        if self.hour < 0 or self.hour > 23:
            return False, f"Error: Hour must be between 0 and 23. Received {self.hour}"

        for node in self.avoid_nodes:
            if node not in all_nodes:
                return False, f"Error: Avoid node {node} does not exist in the graph"

        for u, v in self.avoid_edges:
            if u not in all_nodes or v not in all_nodes:
                return False, f"Error: Avoid edge ({u}, {v}) has endpoints that do not exist in the graph"

        return True, ""
    
    def __repr__(self):
        """String representation.
        
        TODO: Return a detailed string representation like:
              Query(src=1, dst=5, hour=14, avoid_nodes={2,3}, avoid_edges={(1,2)})
        """
        avoid_n_str = f", avoid_nodes={self.avoid_nodes}" if self.avoid_nodes else ""
        avoid_e_str = f", avoid_edges={self.avoid_edges}" if self.avoid_edges else ""
        return f"Query(src={self.source}, dst={self.destination}, hour={self.hour}{avoid_n_str}{avoid_e_str})"
    
    def __str__(self):
        """Human-readable format.
        
        TODO: Return a readable string like:
              Query: 1 → 5 at hour 14, avoiding nodes: {2,3}, avoiding edges: {(1,2)}
        """
        avoid_n_str = f", avoiding nodes: {self.avoid_nodes}" if self.avoid_nodes else ""
        avoid_e_str = f", avoiding edges: {self.avoid_edges}" if self.avoid_edges else ""
        return f"Query: {self.source} → {self.destination} at hour {self.hour}{avoid_n_str}{avoid_e_str}"
 