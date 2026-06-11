"""
Main PathFinder coordinator class - implements Dijkstra's algorithm.
"""

from core import Path
from utils.helpers import MinHeap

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
    
    def dijkstra(self, source, destination, weight_fn, avoid_nodes=None, avoid_edges=None, hour=0, use_fixed_hour=False):
        if avoid_nodes is None: 
            avoid_nodes = set()

        if avoid_edges is None: 
            avoid_edges = set()
        
        # Initialize
        distances = {source: 0} # Store the shortest distance from source to each node
        previous = {} # Store the previous node in the shortest path
        pq = MinHeap() # Priority queue to store nodes to visit
        pq.push(source, 0)
        
        visited = set() # Set of visited nodes

        # Loop until the priority queue is empty
        while not pq.is_empty():
            # Get the node with the smallest distance
            current_node, current_dist = pq.pop()
            
            # Avoid processing nodes that have already been visited
            if current_node in visited:
                continue
                
            visited.add(current_node)
            
            # check if the destination is reached, break the loop
            if current_node == destination:
                break
                
            # loop through neighbors to update distances 
            for neighbor, distance, times in self.graph.get_neighbors(current_node):
                # Skip if the neighbor is in the avoid_nodes set
                if neighbor in avoid_nodes:
                    continue
                # Skip if the edge is in the avoid_edges set
                if (current_node, neighbor) in avoid_edges or (neighbor, current_node) in avoid_edges:
                    continue
                    
                # weight_fn expects (distance, times) or similar based on how it's defined
                edge_data = (distance, times)
                weight = weight_fn(edge_data)
                
                # calculate the total cost from source to neighbor through current_node
                new_dist = current_dist + weight
                
                # Relax edge (update if a shorter path is found)
                if new_dist < distances.get(neighbor, float('inf')):
                    distances[neighbor] = new_dist
                    previous[neighbor] = current_node
                    
                    # add to heap (if node already exists in heap, it will work as decrease_key
                    # based on the MinHeap logic we wrote earlier)
                    pq.push(neighbor, new_dist)

        # 5. If destination is not reachable
        if destination not in distances:
            return None

        # 6. Reconstruct path
        path_sequence = []
        curr = destination
        while curr is not None:
            path_sequence.append(curr)
            curr = previous.get(curr)
        path_sequence.reverse() # reverse to get the path from source to destination

        # 7. Calculate total distance and total travel time independently
        total_dist = 0
        total_time = 0
        current_hour = hour  # Use the passed hour parameter as starting point
        fixed_hour = hour if use_fixed_hour else None  # Set for time-optimized searches
        
        for i in range(len(path_sequence) - 1):
            u = path_sequence[i]
            v = path_sequence[i+1]
            
            # Get edge data between u and v
            edge_data = self.graph.get_edge_data(u, v) 
            
            # Assume edge_data is a tuple (distance, time_array)
            dist = edge_data[0]
            time_array = edge_data[1]
            
            # Match the travel-time calculation to the optimization model.
            # For time-optimized searches, use the same fixed requested hour
            # for every leg. Otherwise preserve the existing accumulated-hour behavior.
            if fixed_hour is not None:
                travel_time = time_array[fixed_hour]
            else:
                travel_time = time_array[int(current_hour) % 24]
            
            total_dist += dist
            total_time += travel_time
            
            # Update current hour for next leg (accumulate travel time)
            # Only accumulate when using the accumulated-hour model
            if fixed_hour is None:
                current_hour += travel_time

        # 8. Return Path object
        return Path(
            nodes=path_sequence, 
            total_distance=total_dist, 
            total_travel_time=total_time
        )
    
    def find_shortest_distance_path(self, source, destination, hour=0, avoid_nodes=None, avoid_edges=None):
        """
        Find shortest path by minimizing distance.
        
        Args:
            source: Source node ID
            destination: Destination node ID
            hour: Hour of day (0-23) for travel time calculation (optional)
            avoid_nodes: Set of node IDs to avoid (optional)
            avoid_edges: Set of edge tuples to avoid (optional)
        
        Returns:
            Path object or None if no path exists
        """
        # 1. Defensive Edge Cases
        if avoid_nodes and (source in avoid_nodes or destination in avoid_nodes):
            return None

        if source == destination:
            return Path([source], 0.0, 0.0, optimization_type="distance")

        # 2. Clamp hour to valid range
        hour = max(0, min(23, hour))
        
        # 3. Algorithm Execution
        # Extracts distance (index 0) from edge tuple (distance, [hourly_times])
        weight_fn = lambda edge_data: edge_data[0]
        path = self.dijkstra(source, destination, weight_fn, avoid_nodes, avoid_edges, hour)

        # 4. Post-processing
        if path:
            path.optimization_type = "distance"
            
        return path
    
    def find_shortest_time_path(self, source, destination, hour=0, avoid_nodes=None, avoid_edges=None):
        """
        Find shortest path by minimizing travel time using accumulated hours.
        
        Optimizes for the fastest realistic route, starting from the given hour.
        As travel progresses, traffic conditions change with the time of day.
        
        Args:
            source: Source node ID
            destination: Destination node ID
            hour: Hour of day (0-23) when journey starts
            avoid_nodes: Set of node IDs to avoid (optional)
            avoid_edges: Set of edge tuples to avoid (optional)
        
        Returns:
            Path object or None if no path exists
        """
        # 1. Normalize hour immediately to ensure absolute consistency
        safe_hour = max(0, min(23, int(hour)))

        # 2. Defensive Edge Cases
        if avoid_nodes and (source in avoid_nodes or destination in avoid_nodes):
            return None

        if source == destination:
            return Path([source], 0.0, 0.0, optimization_type="time")

        # 3. Algorithm Execution
        # Use starting hour for initial weight estimation, but calculate accumulated time realistically
        # This optimizes for the fastest route considering traffic changes as time progresses
        weight_fn = lambda edge_data: edge_data[1][safe_hour]
        # use_fixed_hour=False: Enables accumulated hour calculation for realistic time estimates
        path = self.dijkstra(source, destination, weight_fn, avoid_nodes, avoid_edges, hour=safe_hour, use_fixed_hour=False)

        # 4. Post-processing
        if path:
            path.optimization_type = "time"
            
        return path
    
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
        """
        # Find paths separately. The edge cases (source==destination) 
        # are safely handled inside the respective wrapper methods.
        distance_path = self.find_shortest_distance_path(
            source, destination, hour, avoid_nodes, avoid_edges
        )
        time_path = self.find_shortest_time_path(
            source, destination, hour, avoid_nodes, avoid_edges
        )

        return distance_path, time_path
