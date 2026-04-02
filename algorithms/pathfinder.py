"""
Main PathFinder coordinator class - implements Dijkstra's algorithm.
"""

from core import Path

class PathFinder:
    """
    Orchestrates pathfinding operations using Dijkstra's algorithm.
    
    Runs Dijkstra twice per query with different weight functions:
    1. Minimize distance
    2. Minimize travel time at a given hour
    """
    
    def __init__(self, graph):
        """
        Initialize PathFinder.
        
        Args:
            graph: Graph object to search on
        """
        self.graph = graph
    
    def dijkstra(self, source, destination, weight_fn, avoid_nodes=None, avoid_edges=None):
        """
        Dijkstra's shortest path algorithm.
        
        Universal implementation that accepts different weight functions,
        allowing flexibility in optimization criteria.
        
        Args:
            source: Source node ID
            destination: Destination node ID
            weight_fn: Function to extract weight from edge tuple
                      e.g., lambda edge: edge[1] for distance
                      or lambda edge: edge[2][hour] for time at hour
            avoid_nodes: Set of node IDs to avoid (optional)
            avoid_edges: Set of edge tuples (from, to) to avoid (optional)
        
        Returns:
            Path object with the shortest path, or None if no path exists
        
        TODO: Implement Dijkstra's algorithm:
              1. Initialize distances dict with source=0, others=inf
              2. Initialize previous dict tracking path reconstruction
              3. Create unvisited set with all nodes; visited set initially empty
              4. While unvisited nodes remain:
                 a. Find unvisited node with minimum distance
                 b. If unreachable (distance=inf), break
                 c. For each neighbor of current node:
                    - Skip if in avoid_nodes or avoid_edges
                    - Calculate edge weight using weight_fn
                    - Relax edge if new path is shorter
                 d. Mark current as visited
              5. If destination not reached, return None
              6. Reconstruct path from previous pointers
              7. Calculate total distance (sum edge[1]) and total_travel_time (sum times at hour)
              8. Return Path object
        """
        pass

    
    def find_shortest_distance_path(self, source, destination, avoid_nodes=None, avoid_edges=None):
        """
        Find shortest path by minimizing distance.
        
        Args:
            source: Source node ID
            destination: Destination node ID
            avoid_nodes: Set of node IDs to avoid (optional)
            avoid_edges: Set of edge tuples to avoid (optional)
        
        Returns:
            Path object with minimum distance
        
        TODO: Create a weight function that extracts distance (index 1) from edge tuple.
              Call dijkstra() with this weight function.
              Set the returned path's optimization_type to "distance".
              Return the path.
        """
        pass
    
    def find_shortest_time_path(self, source, destination, hour=0, avoid_nodes=None, avoid_edges=None):
        """
        Find shortest path by minimizing travel time at a given hour.
        
        Args:
            source: Source node ID
            destination: Destination node ID
            hour: Hour of day (0-23) for travel time lookup
            avoid_nodes: Set of node IDs to avoid (optional)
            avoid_edges: Set of edge tuples to avoid (optional)
        
        Returns:
            Path object with minimum travel time
        
        TODO: Clamp hour to 0-23 range.
              Create a weight function that extracts travel time at the given hour (index 2[hour]) from edge tuple.
              Call dijkstra() with this weight function.
              Set the returned path's optimization_type to "time_hour_{hour}".
              Return the path.
        """
        pass
    
    def find_paths(self, source, destination, hour=0, avoid_nodes=None, avoid_edges=None):
        """
        Find both shortest distance and shortest time paths for a query.
        
        Args:
            source: Source node ID
            destination: Destination node ID
            hour: Hour of day (0-23) for travel time calculations
            avoid_nodes: Set of node IDs to avoid (optional)
            avoid_edges: Set of edge tuples to avoid (optional)
        
        Returns:
            Tuple of (distance_path, time_path) - both Path objects (may be None if no path)
        
        TODO: Call find_shortest_distance_path() with the given parameters.
              Call find_shortest_time_path() with the given parameters.
              Return both results as a tuple.
        """
        pass
