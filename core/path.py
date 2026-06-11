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
        """
        self.nodes = nodes
        self.total_distance = total_distance
        self.total_travel_time = total_travel_time
        self.optimization_type = optimization_type
    
    def get_node_sequence(self):
        """
        Get the ordered sequence of node IDs in the path.
        
        Returns:
            List of node IDs from source to destination
        """
        return self.nodes
    
    def __repr__(self):
        """
        Detailed representation.
        """
        return f"Path(nodes={self.nodes}, distance={self.total_distance:.2f}, time={self.total_travel_time:.2f}, type={self.optimization_type})"
    
    def __str__(self):
        """
        Human-readable format for display.
        """
        route_str = " → ".join(str(node) for node in self.nodes)
        return f"Route: {route_str}\nDistance: {self.total_distance:.2f}\nTravel Time: {self.total_travel_time:.2f}"
    
    def __bool__(self):
        """
        A path is truthy if it has nodes.
        """
        return len(self.nodes) > 0
