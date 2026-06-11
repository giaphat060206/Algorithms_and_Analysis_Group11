"""
Performance testing utilities
"""

import time
import sys
from typing import List, Dict, Any

class PerformanceTester:
    """
    Measures and tracks algorithm performance.
    
    Provides comprehensive performance evaluation including:
    - Execution time measurement for pathfinding operations
    - Memory usage estimation for graph structures
    - Benchmarking across multiple scenarios and queries
    - Automated report generation with statistical analysis
    """
    
    @staticmethod
    def measure_pathfinding_time(pathfinder, query) -> float:
        """
        Measure time to find paths for a query.
        
        This method times the execution of the pathfinding algorithm
        for a single query, providing precise timing measurements
        in milliseconds. Useful for comparing algorithm performance
        across different scenarios and query types.
        
        Args:
            pathfinder: PathFinder object with find_paths method
            query: Query object containing source, destination, constraints
        
        Returns:
            Time in milliseconds (float)
        """
        start_time = time.time()
        # Call find_paths which returns (distance_path, time_path) tuple
        distance_path, time_path = pathfinder.find_paths(
            source=query.source,
            destination=query.destination,
            hour=query.hour,
            avoid_nodes=query.avoid_nodes,
            avoid_edges=query.avoid_edges
        )
        end_time = time.time()
        execution_time_ms = (end_time - start_time) * 1000  # Convert to milliseconds
        return execution_time_ms
    
    @staticmethod
    def measure_memory_usage(graph) -> float:
        """
        Estimate memory usage of graph.
        
        Provides an approximation of memory consumption by analyzing
        the graph's structure (nodes, edges, and associated data).
        This helps evaluate scalability and memory efficiency
        of different graph representations.
        
        Args:
            graph: Graph object with nodes and edges
        
        Returns:
            Memory usage in MB (float)
        """
        # Estimate memory usage based on graph components
        # This is a rough approximation - actual memory usage may vary
        
        # Base memory for the graph object itself
        base_memory = sys.getsizeof(graph)
        
        # Memory for nodes (assuming each node has some data)
        if hasattr(graph, 'nodes'):
            nodes_memory = sum(sys.getsizeof(node) for node in graph.nodes.values())
        else:
            nodes_memory = 0
        
        # Memory for edges (assuming edges are stored as dicts/lists)
        if hasattr(graph, 'edges'):
            edges_memory = sys.getsizeof(graph.edges)
            # Add memory for edge data structures
            for node_edges in graph.edges.values():
                edges_memory += sys.getsizeof(node_edges)
                for edge_data in node_edges.values():
                    edges_memory += sys.getsizeof(edge_data)
        else:
            edges_memory = 0
        
        total_bytes = base_memory + nodes_memory + edges_memory
        total_mb = total_bytes / (1024 * 1024)  # Convert to MB
        
        return total_mb
    
    @staticmethod
    def run_scenario_benchmark(pathfinder, queries: List) -> Dict[str, Any]:
        """
        Run benchmark on multiple queries.
        
        Executes the pathfinding algorithm across a set of queries
        and collects comprehensive timing statistics. This method
        provides aggregated performance metrics useful for
        evaluating algorithm behavior across different scenarios.
        
        Args:
            pathfinder: PathFinder object
            queries: List of Query objects to test
        
        Returns:
            Dictionary with timing results containing:
            - individual_times: List of execution times for each query
            - total_time: Sum of all execution times
            - average_time: Mean execution time
            - min_time: Fastest query time
            - max_time: Slowest query time
            - num_queries: Total number of queries tested
        """
        individual_times = []
        
        for query in queries:
            execution_time = PerformanceTester.measure_pathfinding_time(pathfinder, query)
            individual_times.append(execution_time)
        
        if individual_times:
            total_time = sum(individual_times)
            average_time = total_time / len(individual_times)
            min_time = min(individual_times)
            max_time = max(individual_times)
        else:
            total_time = 0.0
            average_time = 0.0
            min_time = 0.0
            max_time = 0.0
        
        results = {
            'individual_times': individual_times,
            'total_time': total_time,
            'average_time': average_time,
            'min_time': min_time,
            'max_time': max_time,
            'num_queries': len(queries)
        }
        
        return results
    
    @staticmethod
    def generate_report(results: Dict[str, Any]) -> str:
        """
        Generate performance report from results.
        
        Creates a formatted text report summarizing benchmark results.
        The report includes statistical analysis and key performance
        indicators for easy interpretation and comparison.
        
        Args:
            results: Dictionary from run_scenario_benchmark
        
        Returns:
            Formatted string report
        """
        report_lines = []
        report_lines.append("=== Performance Benchmark Report ===")
        report_lines.append("")
        
        if 'num_queries' in results:
            report_lines.append(f"Total Queries Tested: {results['num_queries']}")
        
        if 'total_time' in results:
            report_lines.append(f"Total Execution Time: {results['total_time']:.2f} ms")
        
        if 'average_time' in results:
            report_lines.append(f"Average Query Time: {results['average_time']:.2f} ms")
        
        if 'min_time' in results and 'max_time' in results:
            report_lines.append(f"Fastest Query: {results['min_time']:.2f} ms")
            report_lines.append(f"Slowest Query: {results['max_time']:.2f} ms")
            report_lines.append(f"Time Range: {results['max_time'] - results['min_time']:.2f} ms")
        
        if 'individual_times' in results and results['individual_times']:
            # Add some percentile information
            sorted_times = sorted(results['individual_times'])
            p50 = sorted_times[len(sorted_times) // 2]
            p95 = sorted_times[int(len(sorted_times) * 0.95)]
            report_lines.append("")
            report_lines.append("Percentiles:")
            report_lines.append(f"  50th percentile: {p50:.2f} ms")
            report_lines.append(f"  95th percentile: {p95:.2f} ms")
        
        report_lines.append("")
        report_lines.append("=== End Report ===")
        
        return "\n".join(report_lines)
