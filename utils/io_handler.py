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
    
    @staticmethod
    def read_query_from_input():
        """
        Read query from user input.

        Format:
        A B | C,D | (A,B),(B,C)

        Returns:
            Query object
        """
        try:
            line = input("Enter query: ").strip()
            return IOHandler._parse_query_line(line)

        except Exception as e:
            print(f"{ERROR_INVALID_INPUT}: {e}")
            return None
    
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

                    if not line or line.startswith("#") or re.match(r'^\d+\.', line):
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
        
        if query_num:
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
            return "❌ No path found between the specified nodes with given constraints.\n"

        try:
            path_str = PATH_SEPARATOR.join(map(str, path.nodes))
            
            result = []
            result.append(f"🎯 Optimization: {path.optimization_type.title()}")
            result.append(f"🛤️  Path: {path_str}")
            result.append(f"📏 Total Distance: {round(path.total_distance, PRECISION_DECIMAL)} units")
            result.append(f"⏱️  Total Travel Time: {round(path.total_travel_time, PRECISION_DECIMAL)} minutes")
            
            # Add statistics if available
            if nodes_visited is not None:
                result.append(f"🔍 Nodes Visited: {nodes_visited}")
            if execution_time is not None:
                result.append(f"⚡ Execution Time: {round(execution_time * 1000, 2)} ms")
            
            return "\n".join(result) + "\n"

        except Exception as e:
            return f"❌ [ERROR] Formatting failed: {e}\n"
