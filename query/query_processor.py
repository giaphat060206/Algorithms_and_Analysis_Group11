"""
Query processor - executes queries against the graph.
"""

from .query import Query
from algorithms import PathFinder

class QueryProcessor:
    """
    Processes user queries and returns path results.
    
    Coordinates query validation, pathfinding, and result formatting.
    """
    
    def __init__(self, graph):
        """
        Initialize QueryProcessor.
        
        Args:
            graph: Graph object to search on
        """
        self.graph = graph
        self.pathfinder = PathFinder(graph)
    
    def process_query(self, query, include_original=False):
        """
        Process a query and return both shortest distance and time paths.
        
        Args:
            query: Query object containing source, destination, hour, and avoidances
        
        Returns:
            Dictionary with keys:
                - 'valid': bool indicating if query was valid
                - 'error': error message if invalid
                - 'distance_path': Path object (or None)
                - 'time_path': Path object (or None)
                - 'original_distance_path': Path without constraints (or None)
                - 'original_time_path': Path without constraints (or None)
                - 'has_constraints': bool indicating if user specified avoidances
                - 'avoided_nodes_in_path': list of avoided nodes that were in original path
                - 'avoided_edges_in_path': list of avoided edges that were in original path
                - 'avoided_nodes_not_in_path': list of avoided nodes not in original path
                - 'avoided_edges_not_in_path': list of avoided edges not in original path
                - 'distance_avoided_nodes_in_path': avoided nodes found in original distance path
                - 'distance_avoided_edges_in_path': avoided edges found in original distance path
                - 'time_avoided_nodes_in_path': avoided nodes found in original time path
                - 'time_avoided_edges_in_path': avoided edges found in original time path
        """
        # 1. Validate the query against the graph
        is_valid, error_msg = query.is_valid(self.graph)

        if not is_valid:
            return {
                'valid': False,
                'error': error_msg,
                'distance_path': None,
                'time_path': None,
                'original_distance_path': None,
                'original_time_path': None,
                'has_constraints': False,
                'avoided_nodes_in_path': [],
                'avoided_edges_in_path': [],
                'avoided_nodes_not_in_path': [],
                'avoided_edges_not_in_path': [],
                'distance_avoided_nodes_in_path': [],
                'distance_avoided_edges_in_path': [],
                'time_avoided_nodes_in_path': [],
                'time_avoided_edges_in_path': []
            }

        # 2. Check if there are any constraints
        has_constraints = len(query.avoid_nodes) > 0 or len(query.avoid_edges) > 0

        # 3. First, optionally get the original path (without constraints) if constraints exist
        # and the caller requested it. Making this optional avoids unnecessary work for
        # performance-sensitive callers.
        original_distance_path = None
        original_time_path = None
        if has_constraints and include_original:
            original_distance_path, original_time_path = self.pathfinder.find_paths(
                source=query.source,
                destination=query.destination,
                hour=query.hour,
                avoid_nodes=set(),  # No constraints
                avoid_edges=set()
            )

        # 4. Call pathfinder to search for paths with constraints
        distance_path, time_path = self.pathfinder.find_paths(
            source=query.source,
            destination=query.destination,
            hour=query.hour,
            avoid_nodes=query.avoid_nodes,
            avoid_edges=query.avoid_edges
        )

        # 5. Analyze which avoided items were in the original paths
        avoided_nodes_in_path = []
        avoided_edges_in_path = []
        avoided_nodes_not_in_path = []
        avoided_edges_not_in_path = []
        distance_avoided_nodes_in_path = []
        distance_avoided_edges_in_path = []
        time_avoided_nodes_in_path = []
        time_avoided_edges_in_path = []

        if include_original and has_constraints and (original_distance_path or original_time_path):
            avoided_nodes_not_in_path = list(query.avoid_nodes)
            avoided_edges_not_in_path = list(query.avoid_edges)
            # Build per-route references for accurate route-specific highlighting,
            # and a combined reference for user-facing note messages.
            distance_nodes = set(original_distance_path.nodes) if original_distance_path else set()
            time_nodes = set(original_time_path.nodes) if original_time_path else set()
            distance_edges = set()
            time_edges = set()

            if original_distance_path:
                for i in range(len(original_distance_path.nodes) - 1):
                    distance_edges.add((original_distance_path.nodes[i], original_distance_path.nodes[i + 1]))

            if original_time_path:
                for i in range(len(original_time_path.nodes) - 1):
                    time_edges.add((original_time_path.nodes[i], original_time_path.nodes[i + 1]))

            original_nodes = distance_nodes.union(time_nodes)
            original_edges = distance_edges.union(time_edges)

            for node in query.avoid_nodes:
                if node in distance_nodes:
                    distance_avoided_nodes_in_path.append(node)
                if node in time_nodes:
                    time_avoided_nodes_in_path.append(node)

            for u, v in query.avoid_edges:
                if (u, v) in distance_edges or (v, u) in distance_edges:
                    distance_avoided_edges_in_path.append((u, v))
                if (u, v) in time_edges or (v, u) in time_edges:
                    time_avoided_edges_in_path.append((u, v))
            
            # Check which avoided nodes were in the original path
            for node in query.avoid_nodes:
                if node in original_nodes:
                    avoided_nodes_in_path.append(node)
                    avoided_nodes_not_in_path.remove(node)
            
            # Check which avoided edges were in the original path
            for edge in query.avoid_edges:
                u, v = edge
                if (u, v) in original_edges or (v, u) in original_edges:
                    avoided_edges_in_path.append(edge)
                    avoided_edges_not_in_path.remove(edge)

        # 6. Check if any paths were found with constraints
        if distance_path is None and time_path is None:
            return {
                'valid': True,
                'error': "The destination is unreachable with the given constraints.",
                'distance_path': None,
                'time_path': None,
                'original_distance_path': original_distance_path,
                'original_time_path': original_time_path,
                'has_constraints': has_constraints,
                'avoided_nodes_in_path': avoided_nodes_in_path,
                'avoided_edges_in_path': avoided_edges_in_path,
                'avoided_nodes_not_in_path': avoided_nodes_not_in_path,
                'avoided_edges_not_in_path': avoided_edges_not_in_path,
                'distance_avoided_nodes_in_path': distance_avoided_nodes_in_path,
                'distance_avoided_edges_in_path': distance_avoided_edges_in_path,
                'time_avoided_nodes_in_path': time_avoided_nodes_in_path,
                'time_avoided_edges_in_path': time_avoided_edges_in_path
            }

        # 7. Return successful result
        return {
            'valid': True,
            'error': "",
            'distance_path': distance_path,
            'time_path': time_path,
            'original_distance_path': original_distance_path,
            'original_time_path': original_time_path,
            'has_constraints': has_constraints,
            'avoided_nodes_in_path': avoided_nodes_in_path,
            'avoided_edges_in_path': avoided_edges_in_path,
            'avoided_nodes_not_in_path': avoided_nodes_not_in_path,
            'avoided_edges_not_in_path': avoided_edges_not_in_path,
            'distance_avoided_nodes_in_path': distance_avoided_nodes_in_path,
            'distance_avoided_edges_in_path': distance_avoided_edges_in_path,
            'time_avoided_nodes_in_path': time_avoided_nodes_in_path,
            'time_avoided_edges_in_path': time_avoided_edges_in_path
        }
    
    def process_batch_queries(self, queries):
        """
        Process multiple queries at once.
        
        Args:
            queries: List of Query objects
        
        Returns:
            List of result dictionaries (same format as process_query)
        """

        return [self.process_query(query) for query in queries]
