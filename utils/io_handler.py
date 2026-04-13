"""
Input/Output handling utilities
"""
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

                    if not line or line.startswith("#"):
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
    def write_result_to_console(path):
        """
        Write path result to console.
        
        Args:
            path: Path object to display
        """
        print(IOHandler.format_result(path))
    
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
    def format_result(path):
        """
        Format a path result into readable string.
        
        Args:
            path: Path object
        
        Returns:
            Formatted string
        """
        if not path:
            return NO_PATH_MESSAGE + "\n"

        try:
            path_str = PATH_SEPARATOR.join(map(str, path.nodes))

            return (
                f"Optimization: {path.optimization_type}\n"
                f"Path: {path_str}\n"
                f"Total Distance: {round(path.total_distance, PRECISION_DECIMAL)}\n"
                f"Total Time: {round(path.total_travel_time, PRECISION_DECIMAL)}\n"
            )

        except Exception as e:
            return f"[ERROR] Formatting failed: {e}\n"
