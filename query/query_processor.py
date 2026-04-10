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
    
    def process_query(self, query):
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
        
        TODO: 1. Validate the query using query.is_valid(graph)
              2. If invalid, return dict with valid=False, error=message, paths=None
              3. If valid, call pathfinder.find_paths() with query parameters
              4. Check if paths were found
              5. Return result dict with valid=True, error='', and path objects
        """
        is_valid, error_msg = query.is_valid(self.graph)

        if not is_valid:
            return {
                'valid': False,
                'error': error_msg,
                'distance_path': None,
                'time_path': None
            }

        distance_path, time_path = self.pathfinder.find_paths(
            source=query.source,
            destination=query.destination,
            hour=query.hour,
            avoid_nodes=query.avoid_nodes,
            avoid_edges=query.avoid_edges
        )

        if distance_path is None and time_path is None:
            return {
                'valid': True,
                'error': "No valid path exists between the source and destination with the given constraints.",
                'distance_path': None,
                'time_path': None
            }

        return {
            'valid': True,
            'error': "",
            'distance_path': distance_path,
            'time_path': time_path
        }
    
    def process_batch_queries(self, queries):
        """
        Process multiple queries at once.
        
        Args:
            queries: List of Query objects
        
        Returns:
            List of result dictionaries (same format as process_query)
        
        TODO: Iterate through queries list.
              For each query, call process_query() and collect results.
              Return list of all result dictionaries.
        """

        return [self.process_query(query) for query in queries]
