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
    
    def dijkstra(self, source, destination, weight_fn, avoid_nodes=None, avoid_edges=None, hour=0, use_fixed_hour=False, time_sensitive=False):
        if avoid_nodes is None: 
            avoid_nodes = set()

        if avoid_edges is None: 
            avoid_edges = set()
        
        # Initialize
        # distances semantics:
        # - If time_sensitive is False: distances stores cumulative "cost" as defined by weight_fn (e.g., distance)
        # - If time_sensitive is True: distances stores cumulative travel time (in the same units as time arrays)
        distances = {source: 0} # Store the shortest distance/travel-time from source to each node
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
                    
                edge_data = (distance, times)

                # Determine weight depending on mode. For time-sensitive searches, the travel
                # time for an edge depends on the arrival hour at the current node. We use the
                # provided `hour` (starting hour) plus the cumulative travel time to current_node
                # to compute the arrival hour and then look up the travel time from the edge's
                # hourly times array.
                if time_sensitive:
                    if use_fixed_hour:
                        arrival_index = int(hour) % 24
                    else:
                        arrival_index = int((hour + distances.get(current_node, 0) / 60.0) % 24)

                    # Safely clamp index
                    arrival_index = max(0, min(23, arrival_index))

                    weight = times[arrival_index]
                else:
                    # Non-time-sensitive: use provided weight function (e.g., distance)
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

        # If we ran a time-sensitive search, the distances[destination] already represents
        # the cumulative travel time to reach the destination. Otherwise we must compute the
        # total travel time by simulating accumulation across edges (using the starting hour).
        if time_sensitive and destination in distances:
            total_time = distances[destination]
            # Compute total distance by summing edge distances along path
            for i in range(len(path_sequence) - 1):
                u = path_sequence[i]
                v = path_sequence[i+1]
                edge_data = self.graph.get_edge_data(u, v)
                total_dist += edge_data[0]
        else:
            # Non-time-sensitive path: simulate accumulated-hour model to compute total_time
            current_hour = hour  # Use the passed hour parameter as starting point
            fixed_hour = hour if use_fixed_hour else None  # Set for time-optimized searches

            for i in range(len(path_sequence) - 1):
                u = path_sequence[i]
                v = path_sequence[i+1]
                edge_data = self.graph.get_edge_data(u, v)
                dist = edge_data[0]
                time_array = edge_data[1]

                if fixed_hour is not None:
                    travel_time = time_array[fixed_hour]
                else:
                    travel_time = time_array[int(current_hour) % 24]

                total_dist += dist
                total_time += travel_time

                if fixed_hour is None:
                    # Travel time is stored in minutes, so advance the clock in hours.
                    current_hour += travel_time / 60.0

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
        # time_sensitive=True ensures the dijkstra uses arrival-time lookups rather than
        # a static per-edge lookup at the start hour.
        path = self.dijkstra(source, destination, weight_fn, avoid_nodes, avoid_edges, hour=safe_hour, use_fixed_hour=False, time_sensitive=True)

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
