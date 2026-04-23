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
        # Strictly validate hour range
        h = int(hour)
        if h < 0 or h > 23:
            raise ValueError(f"Hour must be between 0 and 23. Got {h}")
        self.hour = h
        
        # Use sets for O(1) membership lookup performance
        self.avoid_nodes = {int(n) for n in avoid_nodes} if avoid_nodes else set()
        self.avoid_edges = {(int(u), int(v)) for u, v in avoid_edges} if avoid_edges else set()
    
    def is_valid(self, graph):
        """
        Validate the query against a graph.
        
        Args:
            graph: Graph object to validate against
        
        Returns:
            A tuple ``(is_valid, error_message)`` where ``is_valid`` is ``True``
            when the query passes validation and ``error_message`` is an empty
            string. On failure, returns ``(False, <description of the problem>)``.
        
        Note:
            ``hour`` is strictly validated to the 0-23 range in ``__init__``, so this
            method does not perform a separate hour-range validation.
        
        Checks:
            - source node exists in graph
            - destination node exists in graph
            - source ≠ destination
            - source/destination do not conflict with avoid_nodes
            - all avoid_nodes exist in graph
            - all avoid_edges have valid endpoints
        """
        all_nodes = graph.get_all_nodes()

        # 1. Existence Checks
        if self.source not in all_nodes:
            return False, f"Error: Source node {self.source} does not exist in the graph"
        
        if self.destination not in all_nodes:
            return False, f"Error: Destination node {self.destination} does not exist in the graph"
            
        # 2. Logic Checks
        if self.source == self.destination:
            return False, "Error: Source and destination nodes cannot be the same"

        # 3. Constraint Conflicts (Edge Cases)
        if self.source in self.avoid_nodes:
            return False, f"Error: Conflict - Source node {self.source} is in avoid_nodes list"
            
        if self.destination in self.avoid_nodes:
            return False, f"Error: Conflict - Destination node {self.destination} is in avoid_nodes list"

        # 4. Avoidance Validity Checks
        for node in self.avoid_nodes:
            if node not in all_nodes:
                return False, f"Error: Avoid node {node} does not exist in the graph"

        for u, v in self.avoid_edges:
            if u not in all_nodes or v not in all_nodes:
                return False, f"Error: Avoid edge ({u}, {v}) has endpoints that do not exist in the graph"

        return True, ""
    
    def __repr__(self):
        """String representation for debugging."""
        avoid_n = f", avoid_nodes={self.avoid_nodes}" if self.avoid_nodes else ""
        avoid_e = f", avoid_edges={self.avoid_edges}" if self.avoid_edges else ""
        return f"Query(src={self.source}, dst={self.destination}, hour={self.hour}{avoid_n}{avoid_e})"
    
    def __str__(self):
        """Human-readable format."""
        avoid_n = f", avoiding nodes: {sorted(self.avoid_nodes)}" if self.avoid_nodes else ""
        avoid_e = f", avoiding edges: {sorted(self.avoid_edges)}" if self.avoid_edges else ""
        return f"Query: {self.source} → {self.destination} at hour {self.hour}{avoid_n}{avoid_e}"
 