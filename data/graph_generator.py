"""
Graph generation utilities for creating grid-based test graphs representing road networks.

The graph is generated on a 2D grid where:
- Nodes are placed at grid coordinates
- Edges connect orthogonal neighbors (up/down/left/right)
- Some edges are randomly removed for realism
- Some edges are marked as "highways" with faster travel times
"""

from core.graph import Graph
from utils.constants import MIN_DISTANCE, MAX_DISTANCE, MIN_TRAVEL_TIME, MAX_TRAVEL_TIME, HOURS_PER_DAY, HIGHWAY_DISTANCE_FACTOR, HIGHWAY_TIME_FACTOR, GRID_EDGE_REMOVAL_PROB, GRID_HIGHWAY_PROB
import random
import math
from collections import deque

class GraphGenerator:
    """Generate grid-based graphs representing realistic road networks."""
    
    @staticmethod
    def generate_graph(num_nodes, edge_removal_prob=None, highway_prob=None, edges_per_node=None):
        """
        Generate a grid-based graph with realistic road network topology.
        
        Args:
            num_nodes: Number of nodes to create (must be a perfect square: 100, 961, 4900, 10000)
            edge_removal_prob: Probability to remove each orthogonal edge (default: GRID_EDGE_REMOVAL_PROB)
            highway_prob: Probability to mark an edge as highway (default: GRID_HIGHWAY_PROB)
            edges_per_node: Deprecated parameter for backward compatibility (ignored)
        
        Returns:
            Graph object representing a realistic road network
        
        Example:
            graph = GraphGenerator.generate_graph(10000)  # Uses defaults from constants
            graph = GraphGenerator.generate_graph(100, edge_removal_prob=0.3, highway_prob=0.2)
        
        Raises:
            ValueError: If num_nodes is not a perfect square
        """
        # Default values - use constants for centralized configuration
        if edge_removal_prob is None:
            edge_removal_prob = GRID_EDGE_REMOVAL_PROB
        if highway_prob is None:
            highway_prob = GRID_HIGHWAY_PROB
        # (no global seed) allow RNG to vary per run for natural graphs
        
        # Calculate grid size from node count
        grid_size = int(math.sqrt(num_nodes))
        actual_num_nodes = grid_size * grid_size
        
        # Validate that num_nodes is a perfect square
        if actual_num_nodes != num_nodes:
            raise ValueError(
                f"num_nodes must be a perfect square. Requested {num_nodes}, "
                f"but {actual_num_nodes} ({grid_size}×{grid_size}) is the closest perfect square."
            )
        
        graph = Graph()
        
        # Step 1: Add all nodes
        GraphGenerator._add_nodes(graph, actual_num_nodes)
        
        # Step 2: Add orthogonal edges (4-connected grid)
        GraphGenerator._add_grid_edges(graph, grid_size, edge_removal_prob, highway_prob)
        
        # Step 3: Ensure connectivity (add back edges if needed)
        GraphGenerator._ensure_connectivity(graph, grid_size)
        
        return graph
    
    @staticmethod
    def _node_id_to_grid(node_id, grid_size):
        """Convert node ID to (row, col) grid coordinates.
        
        Args:
            node_id: Node ID (0 to grid_size² - 1)
            grid_size: Size of grid (e.g., 100 for 100×100)
        
        Returns:
            Tuple (row, col)
        """
        row = node_id // grid_size
        col = node_id % grid_size
        return row, col
    
    @staticmethod
    def _grid_to_node_id(row, col, grid_size):
        """Convert (row, col) grid coordinates to node ID.
        
        Args:
            row: Row coordinate
            col: Column coordinate
            grid_size: Size of grid
        
        Returns:
            Node ID
        """
        return row * grid_size + col
    
    @staticmethod
    def _add_nodes(graph, num_nodes):
        """Add all nodes to graph (node IDs 0 to num_nodes-1)."""
        for node_id in range(num_nodes):
            graph.add_node(node_id)
    
    @staticmethod
    def _add_grid_edges(graph, grid_size, edge_removal_prob, highway_prob):
        """Add orthogonal edges on a 2D grid with random removals and highways.
        
        Each node connects to up to 4 orthogonal neighbors (up, down, left, right).
        Some edges are randomly removed for realism.
        Some edges are marked as highways with faster travel times.
        """
        # Orthogonal directions: (row_delta, col_delta)
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right
        
        for node_id in range(grid_size * grid_size):
            row, col = GraphGenerator._node_id_to_grid(node_id, grid_size)
            
            for row_delta, col_delta in directions:
                neighbor_row = row + row_delta
                neighbor_col = col + col_delta
                
                # Check grid bounds
                if 0 <= neighbor_row < grid_size and 0 <= neighbor_col < grid_size:
                    neighbor_id = GraphGenerator._grid_to_node_id(neighbor_row, neighbor_col, grid_size)
                    
                    # Only add edge if we haven't already (avoid duplicates in undirected graph)
                    # Add edge only from node_id to neighbor_id (will add reverse later)
                    if node_id < neighbor_id:
                        # Randomly decide to remove this edge
                        if random.random() > edge_removal_prob:
                            # Generate edge data
                            is_highway = random.random() < highway_prob
                            distance, hourly_times = GraphGenerator._generate_edge_data(is_highway)
                            
                            # Add bidirectional edges (roads go both ways)
                            graph.add_edge(node_id, neighbor_id, distance, hourly_times)
                            graph.add_edge(neighbor_id, node_id, distance, hourly_times)
    
    @staticmethod
    def _ensure_connectivity(graph, grid_size):
        """
        Ensure graph is fully connected by adding bridges between isolated components.
        Uses BFS to find connected components and adds edges as needed.
        
        Args:
            graph: Graph object to repair
            grid_size: Size of grid (for coordinate calculations)
        """
        all_nodes = set(range(grid_size * grid_size))
        visited = set()
        components = []
        
        # Find all connected components
        for start_node in all_nodes:
            if start_node not in visited:
                # BFS to find component
                component = set()
                queue = deque([start_node])
                visited.add(start_node)
                component.add(start_node)
                
                while queue:
                    node_id = queue.popleft()
                    neighbors = graph.get_neighbors(node_id)
                    for neighbor_id, _, _ in neighbors:
                        if neighbor_id not in visited:
                            visited.add(neighbor_id)
                            component.add(neighbor_id)
                            queue.append(neighbor_id)
                
                components.append(component)
        
        # If only 1 component, graph is already connected
        if len(components) <= 1:
            return
        
        # Bridge isolated components to the main component
        main_component = max(components, key=len)  # Largest component is main
        
        for component in components:
            if component != main_component:
                # Find a node in small component and main component
                small_node = list(component)[0]
                main_node = list(main_component)[0]
                
                # Add edge between them
                distance, hourly_times = GraphGenerator._generate_edge_data(is_highway=False)
                graph.add_edge(small_node, main_node, distance, hourly_times)
                graph.add_edge(main_node, small_node, distance, hourly_times)
                
                # Update components
                main_component.update(component)

    
    @staticmethod
    def _generate_edge_data(is_highway=False):
        """
        Generate distance and hourly travel times for an edge.
        Highway edges have shorter distances and faster travel times.
        
        Args:
            is_highway: If True, generate highway edge (faster)
        
        Returns:
            Tuple of (distance, [hourly_times_list])
        """
        if is_highway:
            # Highway: shorter distance and faster travel times (from constants)
            distance = random.uniform(MIN_DISTANCE, MAX_DISTANCE * HIGHWAY_DISTANCE_FACTOR)
            base_time = random.uniform(MIN_TRAVEL_TIME, MAX_TRAVEL_TIME * HIGHWAY_TIME_FACTOR)
        else:
            # Regular road: full range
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
            base_time: Base travel time for this edge
        
        Returns:
            List of 24 hourly travel time values
        """
        hourly_times = []
        for hour in range(HOURS_PER_DAY):
            # Morning rush hour (7-9 AM): 1.5x base_time
            if 7 <= hour <= 9:
                travel_time = base_time * 1.5
            # Evening rush hour (5-7 PM): 1.5x base_time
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
    
    @staticmethod
    def validate_graph(graph):
        """
        Validate that graph is fully connected using BFS from node 0.
        
        Args:
            graph: Graph object to validate
        
        Returns:
            Tuple of (is_connected: bool, num_reachable: int, total_nodes: int)
            
        Example:
            is_connected, reachable, total = GraphGenerator.validate_graph(graph)
            if is_connected:
                print(f"✓ Graph is connected ({reachable}/{total} nodes reachable)")
            else:
                print(f"✗ Graph has isolated nodes ({reachable}/{total} nodes reachable)")
        """
        if graph.get_node_count() == 0:
            return True, 0, 0
        
        # BFS from node 0
        visited = set()
        queue = deque([0])
        visited.add(0)
        
        while queue:
            node_id = queue.popleft()
            neighbors = graph.get_neighbors(node_id)
            
            for neighbor_id, _, _ in neighbors:
                if neighbor_id not in visited:
                    visited.add(neighbor_id)
                    queue.append(neighbor_id)
        
        total_nodes = graph.get_node_count()
        num_reachable = len(visited)
        is_connected = num_reachable == total_nodes
        
        return is_connected, num_reachable, total_nodes
    
    @staticmethod
    def analyze_edge_degrees(graph):
        """
        Analyze the distribution of node degrees in the graph using BFS.
        
        Returns histogram of edge degrees (how many nodes have 0 edges, 1 edge, 2 edges, etc.)
        and comprehensive statistics.
        
        Args:
            graph: Graph object to analyze
        
        Returns:
            Dictionary with:
                'histogram': {degree: count} - distribution of node degrees
                'min_degree': minimum degree
                'max_degree': maximum degree
                'avg_degree': average degree (total_edges / num_nodes)
                'median_degree': median degree
                'total_edges': total number of edges in adjacency list
                'unique_edges': estimated unique edge count (total_edges / 2 for bidirectional)
                'degree_list': sorted list of all node degrees
        
        Example:
            stats = GraphGenerator.analyze_edge_degrees(graph)
            print(f"Min degree: {stats['min_degree']}, Max: {stats['max_degree']}")
            print(f"Average degree: {stats['avg_degree']:.2f}")
            print("Degree distribution:")
            for degree, count in sorted(stats['histogram'].items()):
                print(f"  {degree} edges: {count} nodes")
        """
        if graph.get_node_count() == 0:
            return {
                'histogram': {},
                'min_degree': 0,
                'max_degree': 0,
                'avg_degree': 0,
                'median_degree': 0,
                'total_edges': 0,
                'unique_edges': 0,
                'degree_list': []
            }
        
        # Count outgoing edges for each node
        degree_list = []
        histogram = {}
        total_edges = 0
        
        for node_id in graph.get_all_nodes():
            neighbors = graph.get_neighbors(node_id)
            degree = len(neighbors)
            degree_list.append(degree)
            total_edges += degree
            
            # Update histogram
            if degree not in histogram:
                histogram[degree] = 0
            histogram[degree] += 1
        
        # Calculate statistics
        min_degree = min(degree_list) if degree_list else 0
        max_degree = max(degree_list) if degree_list else 0
        avg_degree = total_edges / graph.get_node_count() if graph.get_node_count() > 0 else 0
        
        # Calculate median
        sorted_degrees = sorted(degree_list)
        n = len(sorted_degrees)
        if n % 2 == 0:
            median_degree = (sorted_degrees[n//2 - 1] + sorted_degrees[n//2]) / 2.0
        else:
            median_degree = sorted_degrees[n//2]
        
        # Estimate unique edges (bidirectional edges stored twice)
        unique_edges = total_edges // 2
        
        return {
            'histogram': histogram,
            'min_degree': min_degree,
            'max_degree': max_degree,
            'avg_degree': avg_degree,
            'median_degree': median_degree,
            'total_edges': total_edges,
            'unique_edges': unique_edges,
            'degree_list': degree_list
        }
    
    @staticmethod
    def print_degree_analysis(graph, title="Degree Distribution Analysis"):
        """
        Print a formatted analysis of the graph's edge degree distribution.
        
        Args:
            graph: Graph object to analyze
            title: Optional title for the output
        
        Example:
            GraphGenerator.print_degree_analysis(graph, "My Graph Analysis")
        """
        stats = GraphGenerator.analyze_edge_degrees(graph)
        
        print(f"\n{'='*60}")
        print(f"{title.center(60)}")
        print(f"{'='*60}")
        
        print(f"\nGraph Size:")
        print(f"  Total nodes: {graph.get_node_count()}")
        print(f"  Total edges (stored): {stats['total_edges']}")
        print(f"  Unique edges: {stats['unique_edges']}")
        
        print(f"\nDegree Statistics:")
        print(f"  Min degree: {stats['min_degree']}")
        print(f"  Max degree: {stats['max_degree']}")
        print(f"  Average degree: {stats['avg_degree']:.2f}")
        print(f"  Median degree: {stats['median_degree']:.1f}")
        
        print(f"\nDegree Distribution Histogram:")
        for degree in sorted(stats['histogram'].keys()):
            count = stats['histogram'][degree]
            percentage = (count / graph.get_node_count() * 100) if graph.get_node_count() > 0 else 0
            bar_length = max(1, int(count / max(stats['histogram'].values()) * 30))
            bar = "█" * bar_length
            print(f"  Degree {degree:2d}: {count:5d} nodes ({percentage:5.1f}%) {bar}")
        
        print(f"{'='*60}\n")
