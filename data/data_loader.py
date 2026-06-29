"""
Data loading and saving utilities
"""

import json
import os
from core.graph import Graph
from utils.constants import HOURS_PER_DAY

class DataLoader:
    """Load and save graph data to/from files (JSON format)."""

    @staticmethod
    def _validate_and_convert_edge(edge):
        """
        Validate raw edge data from JSON and convert to internal tuple format.

        Returns:
            Tuple (neighbor:int, distance:float|int, hourly_times:list)
        """
        if not isinstance(edge, dict):
            raise ValueError("Edge must be an object")

        try:
            neighbor = int(edge['neighbor'])
            distance = float(edge['distance'])
            hourly_times = edge['hourly_times']
        except KeyError as e:
            raise ValueError(f"Missing edge field: {str(e)}")
        except (TypeError, ValueError) as e:
            raise ValueError(f"Invalid edge field type: {str(e)}")

        if not isinstance(hourly_times, list):
            raise ValueError("hourly_times must be a list")
        if len(hourly_times) != HOURS_PER_DAY:
            raise ValueError(f"hourly_times must have exactly {HOURS_PER_DAY} values")
        if distance <= 0:
            raise ValueError("distance must be positive")
        try:
            hourly_times = [float(t) for t in hourly_times]
        except (TypeError, ValueError) as e:
            raise ValueError(f"Invalid hourly time value: {str(e)}")
        if any(t <= 0 for t in hourly_times):
            raise ValueError("all hourly times must be positive")

        return (neighbor, distance, hourly_times)
    
    @staticmethod
    def save_graph(graph, filepath, indent=None):
        """
        Save graph to file.
        
        Args:
            graph: Graph object to save
            filepath: Path to save to
            indent: Optional indentation level (None for compact, 2 for readable). Default: None
        
        Raises:
            IOError: If file cannot be written
        """
        # Create directory if it doesn't exist
        directory = os.path.dirname(filepath)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        
        try:
            with open(filepath, 'w') as f:
                # Pretty mode: preserve readability with standard json.dump behavior
                if indent is not None:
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
                    json.dump(data, f, indent=indent)
                    return

                # Compact mode: stream JSON directly to reduce peak memory usage
                f.write('{')
                first_node = True
                for node_id, edges in graph.adjacency_list.items():
                    if not first_node:
                        f.write(',')
                    first_node = False

                    f.write(json.dumps(str(node_id)))
                    f.write(':[')

                    first_edge = True
                    for neighbor, distance, hourly_times in edges:
                        if not first_edge:
                            f.write(',')
                        first_edge = False
                        f.write(json.dumps(
                            {
                                'neighbor': neighbor,
                                'distance': distance,
                                'hourly_times': hourly_times
                            },
                            separators=(',', ':')
                        ))

                    f.write(']')

                f.write('}')
        except (IOError, OSError) as e:
            raise IOError(f"Failed to save graph to {filepath}: {str(e)}")
    
    @staticmethod
    def load_graph(filepath):
        """
        Load graph from file.
        
        Args:
            filepath: Path to load from
        
        Returns:
            Graph object
        
        Raises:
            IOError: If file cannot be read
            ValueError: If file format is invalid
        """
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
        except FileNotFoundError:
            raise IOError(f"Graph file not found: {filepath}")
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in graph file {filepath}: {str(e)}")
        except IOError as e:
            raise IOError(f"Failed to read graph from {filepath}: {str(e)}")
        
        try:
            if not isinstance(data, dict):
                raise ValueError("Graph JSON root must be an object")

            # Fast-path reconstruction: build adjacency_list directly to avoid
            # per-edge method calls and repeated list copying overhead.
            adjacency = {}
            all_nodes = set()

            for node_id_str, edges in data.items():
                node_id = int(node_id_str)
                all_nodes.add(node_id)

                if not isinstance(edges, list):
                    raise ValueError(f"Edges for node {node_id} must be a list")

                parsed_edges = []
                for edge in edges:
                    neighbor, distance, hourly_times = DataLoader._validate_and_convert_edge(edge)
                    parsed_edges.append((neighbor, distance, hourly_times))
                    all_nodes.add(neighbor)

                adjacency[node_id] = parsed_edges

            # Ensure neighbor-only nodes still exist as graph nodes with empty adjacency.
            for node_id in all_nodes:
                adjacency.setdefault(node_id, [])

            graph = Graph()
            graph.adjacency_list = adjacency
        except (KeyError, ValueError) as e:
            raise ValueError(f"Invalid graph data format: {str(e)}")
        
        return graph
    
    @staticmethod
    def export_for_evaluation(graph, filepath, indent=None):
        """Export graph statistics for evaluation
        
        Args:
            graph: Graph object to analyze
            filepath: Path to save statistics to
            indent: Optional indentation level (None for compact, 2 for readable). Default: None
        
        Raises:
            IOError: If file cannot be written
        """
        # Create directory if it doesn't exist
        directory = os.path.dirname(filepath)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        
        stats = {
            'num_nodes': graph.get_node_count(),
            'num_edges': graph.get_edge_count(),
            'avg_edges_per_node': graph.get_edge_count() / max(graph.get_node_count(), 1)
        }
        
        try:
            with open(filepath, 'w') as f:
                json.dump(stats, f, indent=indent)
        except (IOError, OSError) as e:
            raise IOError(f"Failed to export evaluation data to {filepath}: {str(e)}")
