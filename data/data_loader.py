"""
Data loading and saving utilities
"""

import json
from core.graph import Graph

class DataLoader:
    """Load and save graph data to/from files (JSON format)."""
    
    @staticmethod
    def save_graph(graph, filepath, indent=None):
        """
        Save graph to file.
        
        Args:
            graph: Graph object to save
            filepath: Path to save to
            indent: Optional indentation level (None for compact, 2 for readable). Default: None
        """
        # Convert adjacency list to JSON-serializable format
        data = {}
        for node_id, edges in graph.adjacency_list.items():
            data[str(node_id)] = [
                {
                    'neighbor': neighbor,
                    'distance': distance,
                    'hourly_times': hourly_times
                }
                for neighbor, distance, hourly_times in edges
            ]
        
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=indent)
    
    @staticmethod
    def load_graph(filepath):
        """
        Load graph from file.
        
        Args:
            filepath: Path to load from
        
        Returns:
            Graph object
        """
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        graph = Graph()
        
        # Reconstruct adjacency list from JSON
        for node_id_str, edges in data.items():
            node_id = int(node_id_str)
            graph.add_node(node_id)
            
            for edge in edges:
                neighbor = edge['neighbor']
                distance = edge['distance']
                hourly_times = edge['hourly_times']
                graph.add_edge(node_id, neighbor, distance, hourly_times)
        
        return graph
    
    @staticmethod
    def export_for_evaluation(graph, filepath, indent=None):
        """Export graph statistics for evaluation
        
        Args:
            graph: Graph object to analyze
            filepath: Path to save statistics to
            indent: Optional indentation level (None for compact, 2 for readable). Default: None
        """
        stats = {
            'num_nodes': graph.get_node_count(),
            'num_edges': graph.get_edge_count(),
            'avg_edges_per_node': graph.get_edge_count() / max(graph.get_node_count(), 1)
        }
        
        with open(filepath, 'w') as f:
            json.dump(stats, f, indent=indent)
