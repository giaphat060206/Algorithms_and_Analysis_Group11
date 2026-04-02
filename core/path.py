"""
Path class representing a route between two nodes.
"""

class Path:
    """
    Represents a solution path from source to destination.
    Stores the sequence of nodes, total distance, and total travel time.
    """
    
    def __init__(self, nodes, total_distance, total_travel_time, optimization_type="unknown"):
        """
        Initialize a path.
        
        Args:
            nodes: List of node IDs in order from source to destination
            total_distance: Sum of edge distances along the path
            total_travel_time: Sum of edge travel times along the path
            optimization_type: "distance" or "time" (indicates optimization criterion)
        
        TODO: Store all parameters as instance attributes
        """
        pass
    
    def get_node_sequence(self):
        """
        Get the ordered sequence of node IDs in the path.
        
        Returns:
            List of node IDs from source to destination
        
        TODO: Return the nodes list
        """
        pass
    
    def __repr__(self):
        """Detailed representation.
        
        TODO: Return a string like:
              Path(nodes=[...], distance=X.XX, time=Y.YY, type=...)
        """
        pass
    
    def __str__(self):
        """Human-readable format for display.
        
        TODO: Return formatted string:
              Route: 1 → 5 → 9
              Distance: 42.50
              Travel Time: 65.00
        """
        pass
    
    def __bool__(self):
        """A path is truthy if it has nodes.
        
        TODO: Return True if path has nodes, False otherwise
        """
        pass
