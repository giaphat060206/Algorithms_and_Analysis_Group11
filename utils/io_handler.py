"""
Input/Output handling utilities
"""
import re
from utils.constants import (
    QUERY_FILE,
    RESULT_FILE,
    PATH_SEPARATOR,
    PRECISION_DECIMAL,
    QUERY_SEPARATOR,
    LIST_SEPARATOR,
    EDGE_FORMAT_LEFT,
    EDGE_FORMAT_RIGHT,
    NO_PATH_MESSAGE,
    ERROR_INVALID_INPUT,
    ERROR_FILE_READ,
    ERROR_FILE_WRITE
)
class IOHandler:
    """
    Handle file I/O and formatted output.
    
    TODO: Implement I/O utilities
    - Read input from user/file
    - Write output to console/file
    - Format results nicely
    - Handle errors gracefully
    
    Methods to implement:
    - read_query_from_input(): Get query from user
    - write_result_to_console(path): Display path result
    - write_result_to_file(path, filepath): Save result to file
    - format_result(path): Format result string
    """

    ANSI_RED = "\033[31m"
    ANSI_GREEN = "\033[32m"
    ANSI_RESET = "\033[0m"
    
    @staticmethod
    def read_interactive_query(max_node_id):
        """
        Read query from user interactively with individual prompt loops.
        
        Args:
            max_node_id: Maximum valid node ID in the graph.
            
        Returns:
            Dictionary with query parameters, or None if user exited.
        """
        # 1. Prompt for source
        while True:
            src_input = input(f"Source node ID (0-{max_node_id}) [Example: 10]: ").strip()
            if src_input.lower() in ['quit', 'exit']:
                return None
            try:
                src_node = int(src_input)
                if 0 <= src_node <= max_node_id:
                    break
                else:
                    print(f"Error: Source node {src_node} does not exist in the graph (0-{max_node_id}).")
            except ValueError:
                print("Error: Invalid input. Please enter an integer.")
        
        # 2. Prompt for destination
        while True:
            dest_input = input(f"Destination node ID (0-{max_node_id}) [Example: 50]: ").strip()
            if dest_input.lower() in ['quit', 'exit']:
                return None
            try:
                dest_node = int(dest_input)
                if 0 <= dest_node <= max_node_id:
                    break
                else:
                    print(f"Error: Destination node {dest_node} does not exist in the graph (0-{max_node_id}).")
            except ValueError:
                print("Error: Invalid input. Please enter an integer.")
        
        # 3. Prompt for hour
        while True:
            hour_input = input("Hour (0-23) [Example: 8, Default: 0]: ").strip()
            if hour_input.lower() in ['quit', 'exit']:
                return None
            if not hour_input:
                hour = 0
                break
            try:
                hour = int(hour_input)
                if 0 <= hour <= 23:
                    break
                else:
                    print(f"Error: Hour must be between 0 and 23.")
            except ValueError:
                print("Error: Invalid input. Please enter an integer.")
        
        # 4. Prompt for avoid nodes
        while True:
            prompt = f"Nodes to avoid (comma-separated IDs) [Example: 2,5,15] or leave blank: "
            avoid_nodes_input = input(prompt).strip()
            if avoid_nodes_input.lower() in ['quit', 'exit']:
                return None
            if not avoid_nodes_input:
                avoid_nodes = []
                break
            try:
                avoid_nodes = []
                valid = True
                for n in avoid_nodes_input.split(','):
                    n_int = int(n.strip())
                    if 0 <= n_int <= max_node_id:
                        avoid_nodes.append(n_int)
                    else:
                        print(f"Error: Avoid node {n_int} does not exist in the graph (0-{max_node_id}).")
                        valid = False
                        break
                if valid:
                    break
            except ValueError:
                print("Error: Invalid input. Please enter comma-separated integers.")
        
        # 5. Prompt for avoid edges
        while True:
            prompt = f"Edges to avoid [Example: (5,10),(20,25)] or leave blank: "
            avoid_edges_input = input(prompt).strip()
            if avoid_edges_input.lower() in ['quit', 'exit']:
                return None
            if not avoid_edges_input:
                avoid_edges = []
                break
            try:
                avoid_edges = []
                valid = True
                clean_input = avoid_edges_input.replace(' ', '')
                nums = clean_input.replace('(', '').replace(')', '').split(',')
                nums = [n for n in nums if n]
                if len(nums) % 2 != 0:
                    print("Error: Invalid edge format. Expected pairs of integers.")
                    valid = False
                else:
                    for i in range(0, len(nums), 2):
                        u, v = int(nums[i]), int(nums[i+1])
                        if 0 <= u <= max_node_id and 0 <= v <= max_node_id:
                            avoid_edges.append((u, v))
                        else:
                            print(f"Error: Avoid edge ({u}, {v}) has endpoints that do not exist in the graph.")
                            valid = False
                            break
                if valid:
                    break
            except ValueError:
                print("Error: Invalid input. Edges must be specified with integer node IDs.")
                
        return {
            "source": src_node,
            "destination": dest_node,
            "hour": hour,
            "avoid_nodes": avoid_nodes,
            "avoid_edges": avoid_edges
        }
    
    @staticmethod
    def read_query_from_file():
        """
        Read queries from queries.txt
        
        Returns:
            List of query dictionaries
        """
        queries = []

        try:
            with open(QUERY_FILE, "r") as file:
                for line_num, line in enumerate(file, start=1):
                    line = line.strip()

                    if not line or line.startswith("#") or re.match(r'^\w+:\s', line) or re.match(r'^\d+\.\s', line):
                        continue

                    try:
                        query = IOHandler._parse_query_line(line)
                        queries.append(query)

                    except Exception as e:
                        print(f"[Line {line_num}] {ERROR_INVALID_INPUT}: {e}")

        except Exception as e:
            print(f"{ERROR_FILE_READ}: {e}")

        return queries
    
    @staticmethod
    def _parse_query_line(line):
        """
        Internal helper to parse a single query line.
        """
        parts = [p.strip() for p in line.split(QUERY_SEPARATOR)]

        # source + destination
        src_dest = parts[0].split()
        if len(src_dest) != 2:
            raise ValueError("Invalid source/destination")

        source, destination = src_dest

        # avoid nodes
        avoid_nodes = []
        if len(parts) > 1 and parts[1]:
            avoid_nodes = [
                n.strip() for n in parts[1].split(LIST_SEPARATOR) if n.strip()
            ]

        # avoid edges
        avoid_edges = []
        if len(parts) > 2 and parts[2]:
            edges_raw = parts[2].split("),")

            for edge in edges_raw:
                edge = edge.replace(EDGE_FORMAT_LEFT, "").replace(EDGE_FORMAT_RIGHT, "").strip()

                if not edge:
                    continue

                u, v = edge.split(LIST_SEPARATOR)
                avoid_edges.append((u.strip(), v.strip()))

        return {
            "source": source,
            "destination": destination,
            "avoid_nodes": avoid_nodes,
            "avoid_edges": avoid_edges
        }

    @staticmethod
    def write_result_to_console(path, query_num=None, show_separator=True):
        """
        Write path result to console with enhanced formatting.
        
        Args:
            path: Path object to display
            query_num: Query number for batch mode (optional)
            show_separator: Whether to show visual separators
        """
        if show_separator:
            print("=" * 60)
        
        if query_num is not None:
            print(f"Query {query_num} Results:")
        
        formatted = IOHandler.format_result(path)
        print(formatted)
        
        if show_separator:
            print("=" * 60)
            print()
    
    @staticmethod
    def write_result_to_file(path, filepath=RESULT_FILE):
        """
        Write path result to file.
        
        Args:
            path: Path object
            filepath: Path to save to
        """
        try:
            with open(filepath, "a") as f:
                f.write(IOHandler.format_result(path) + "\n")
        except Exception as e:
            print(f"{ERROR_FILE_WRITE}: {e}")
    
    @staticmethod
    def format_result(path, nodes_visited=None, execution_time=None):
        """
        Format a path result into readable string with enhanced formatting.
        
        Args:
            path: Path object
            nodes_visited: Number of nodes visited during search (optional)
            execution_time: Time taken for computation in seconds (optional)
        
        Returns:
            Formatted string
        """
        if not path:
            return NO_PATH_MESSAGE

        try:
            path_str = PATH_SEPARATOR.join(map(str, path.nodes))
            
            result = []
            result.append(f"Optimization: {path.optimization_type.title()}")
            result.append(f"Path: {path_str}")
            result.append(f"Total Distance: {round(path.total_distance, PRECISION_DECIMAL)} units")
            result.append(f"Total Travel Time: {round(path.total_travel_time, PRECISION_DECIMAL)} minutes")
            
            # Add statistics if available
            if nodes_visited is not None:
                result.append(f"Nodes Visited: {nodes_visited}")
            if execution_time is not None:
                result.append(f"Execution Time: {round(execution_time * 1000, 2)} ms")
            
            return "\n".join(result)

        except Exception as e:
            return f"[ERROR] Formatting failed: {e}"
    
    @staticmethod
    def format_path_with_avoidance(path, avoided_nodes, avoided_edges):
        """
        Format a path highlighting avoided nodes and edges.
        
        Args:
            path: Path object
            avoided_nodes: List of node IDs that were avoided and appear in path
            avoided_edges: List of edge tuples that were avoided and appear in path
        
        Returns:
            Formatted string with highlighted avoided nodes/edges
        """
        if not path:
            return NO_PATH_MESSAGE
        
        try:
            # Create sets for faster lookup
            avoided_nodes_set = set(avoided_nodes)
            avoided_edges_set = {(u, v) for u, v in avoided_edges}
            
            # Build path string with highlighting
            path_parts = []
            for i, node in enumerate(path.nodes):
                if node in avoided_nodes_set:
                    # Highlight avoided nodes with [NODE]
                    path_parts.append(f"[{node}]")
                else:
                    path_parts.append(str(node))
            
            path_str = PATH_SEPARATOR.join(path_parts)
            
            # Highlight avoided edges
            edge_notes = []
            for i in range(len(path.nodes) - 1):
                u = path.nodes[i]
                v = path.nodes[i + 1]
                if (u, v) in avoided_edges_set:
                    edge_notes.append(f"({u}, {v})")
            
            result = []
            result.append(f"Optimization: {path.optimization_type.title()}")
            result.append(f"Path: {path_str}")
            result.append(f"Total Distance: {round(path.total_distance, PRECISION_DECIMAL)} units")
            result.append(f"Total Travel Time: {round(path.total_travel_time, PRECISION_DECIMAL)} minutes")
            
            # Add edge highlighting note if any edges were avoided
            if edge_notes:
                result.append(f"[Avoided Edges]: {', '.join(edge_notes)}")
            
            return "\n".join(result)
        
        except Exception as e:
            return f"[ERROR] Formatting failed: {e}"

    @staticmethod
    def format_path_with_red_highlights(path, avoided_nodes, avoided_edges):
        """
        Format a path using red ANSI coloring for avoided nodes and edges.

        Args:
            path: Path object
            avoided_nodes: Iterable of node IDs that should appear in red
            avoided_edges: Iterable of edge tuples that should appear in red

        Returns:
            Formatted string with ANSI red highlights
        """
        if not path:
            return NO_PATH_MESSAGE

        try:
            avoided_nodes_set = set(avoided_nodes)
            avoided_edges_set = {(u, v) for u, v in avoided_edges}

            # If an avoided edge appears in this path, highlight both endpoints as well.
            edge_endpoint_nodes = set()
            for index in range(len(path.nodes) - 1):
                u = path.nodes[index]
                v = path.nodes[index + 1]
                if (u, v) in avoided_edges_set or (v, u) in avoided_edges_set:
                    edge_endpoint_nodes.add(u)
                    edge_endpoint_nodes.add(v)

            nodes_to_highlight = avoided_nodes_set.union(edge_endpoint_nodes)

            path_parts = []
            for index, node in enumerate(path.nodes):
                node_text = str(node)
                if node in nodes_to_highlight:
                    node_text = f"{IOHandler.ANSI_RED}{node_text}{IOHandler.ANSI_RESET}"
                path_parts.append(node_text)

                if index < len(path.nodes) - 1:
                    next_node = path.nodes[index + 1]
                    separator = PATH_SEPARATOR
                    if (node, next_node) in avoided_edges_set or (next_node, node) in avoided_edges_set:
                        separator = f"{IOHandler.ANSI_RED}{PATH_SEPARATOR}{IOHandler.ANSI_RESET}"
                    path_parts.append(separator)

            path_str = "".join(path_parts)

            result = []
            result.append(f"Optimization: {path.optimization_type.title()}")
            result.append(f"Path: {path_str}")
            result.append(f"Total Distance: {round(path.total_distance, PRECISION_DECIMAL)} units")
            result.append(f"Total Travel Time: {round(path.total_travel_time, PRECISION_DECIMAL)} minutes")

            return "\n".join(result)

        except Exception as e:
            return f"[ERROR] Formatting failed: {e}"

    @staticmethod
    def format_path_with_green_replacements(path, original_path):
        """
        Format a path using green ANSI coloring for nodes and edges that replace the original route.

        Args:
            path: Modified Path object
            original_path: Original Path object used as comparison reference

        Returns:
            Formatted string with ANSI green highlights
        """
        if not path:
            return NO_PATH_MESSAGE

        try:
            original_nodes = set(original_path.nodes) if original_path else set()
            original_edges = set()
            if original_path:
                for index in range(len(original_path.nodes) - 1):
                    original_edges.add((original_path.nodes[index], original_path.nodes[index + 1]))

            path_parts = []
            for index, node in enumerate(path.nodes):
                node_text = str(node)
                if original_path and node not in original_nodes:
                    node_text = f"{IOHandler.ANSI_GREEN}{node_text}{IOHandler.ANSI_RESET}"
                path_parts.append(node_text)

                if index < len(path.nodes) - 1:
                    next_node = path.nodes[index + 1]
                    separator = PATH_SEPARATOR
                    if original_path and (node, next_node) not in original_edges:
                        separator = f"{IOHandler.ANSI_GREEN}{PATH_SEPARATOR}{IOHandler.ANSI_RESET}"
                    path_parts.append(separator)

            path_str = "".join(path_parts)

            result = []
            result.append(f"Optimization: {path.optimization_type.title()}")
            result.append(f"Path: {path_str}")
            result.append(f"Total Distance: {round(path.total_distance, PRECISION_DECIMAL)} units")
            result.append(f"Total Travel Time: {round(path.total_travel_time, PRECISION_DECIMAL)} minutes")

            return "\n".join(result)

        except Exception as e:
            return f"[ERROR] Formatting failed: {e}"
