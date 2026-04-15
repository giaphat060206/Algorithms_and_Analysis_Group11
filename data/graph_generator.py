"""
Graph generation utilities for creating test graphs
"""

from core.graph import Graph
from utils.constants import MIN_DISTANCE, MAX_DISTANCE, MIN_TRAVEL_TIME, MAX_TRAVEL_TIME, HOURS_PER_DAY
import random

class GraphGenerator:
    """Generate large-scale test graphs for evaluation."""
    
    @staticmethod
    def generate_graph(num_nodes, edges_per_node=5):
        """
        Generate a random graph.
        
        Args:
            num_nodes: Number of nodes to create (thousands recommended)
            edges_per_node: Average number of edges per node (realistic: 5-10)
        
        Returns:
            Graph object
        """
        graph = Graph()
        GraphGenerator._add_nodes(graph, num_nodes)
        GraphGenerator._add_edges(graph, num_nodes, edges_per_node)
        return graph
    
    @staticmethod
    def _add_nodes(graph, num_nodes):
        """Add nodes to graph (node IDs 0 to num_nodes-1)."""
        for node_id in range(num_nodes):
            graph.add_node(node_id)
    
    @staticmethod
    def _add_edges(graph, num_nodes, edges_per_node):
        """Add bidirectional edges to graph with randomly selected neighbors.
        
        Each road (edge) can be traveled in both directions with the same distance
        and travel time profile, reflecting real-world road networks.
        """
        for node_id in range(num_nodes):
            num_neighbors = min(edges_per_node, num_nodes - 1)
            candidate_neighbors = [neighbor for neighbor in range(num_nodes) if neighbor != node_id]
            neighbors = random.sample(candidate_neighbors, num_neighbors)
            for neighbor in neighbors:
                distance, hourly_times = GraphGenerator._generate_edge_data()
                # Add bidirectional edges: roads connect in both directions
                graph.add_edge(node_id, neighbor, distance, hourly_times)      # A → B
                graph.add_edge(neighbor, node_id, distance, hourly_times)      # B → A
    
    @staticmethod
    def _generate_edge_data():
        """
        Generate random distance and hourly travel times.
        
        Returns:
            Tuple of (distance, [hourly_times_list])
        """
        distance = random.uniform(MIN_DISTANCE, MAX_DISTANCE)
        base_time = random.uniform(MIN_TRAVEL_TIME, MAX_TRAVEL_TIME)
        hourly_times = GraphGenerator._generate_travel_times(base_time)
        return distance, hourly_times
    
    @staticmethod
    def _generate_travel_times(base_time):
        """
        Generate 24-hour travel time profile with rush hour variations.
        All hourly values are clamped to [MIN_TRAVEL_TIME, MAX_TRAVEL_TIME] range.
        
        Args:
            base_time: Base travel time
        
        Returns:
            List of hourly travel time values, all within [MIN_TRAVEL_TIME, MAX_TRAVEL_TIME]
        """
        hourly_times = []
        for hour in range(HOURS_PER_DAY):
            # Morning rush hour (7-9 AM): hours 7, 8, 9 at 1.5x base_time
            if 7 <= hour <= 9:
                travel_time = base_time * 1.5
            # Evening rush hour (5-7 PM): hours 17, 18, 19 at 1.5x base_time
            elif 17 <= hour <= 19:
                travel_time = base_time * 1.5
            # Off-peak: 80%-120% variation around base_time
            else:
                variation = random.uniform(0.8, 1.2)
                travel_time = base_time * variation
            # Clamp all values to configured bounds
            travel_time = max(MIN_TRAVEL_TIME, min(travel_time, MAX_TRAVEL_TIME))
            hourly_times.append(travel_time)
        return hourly_times
