"""
Input/Output handling utilities
"""

import os
from utils.constants import *
from query.query import Query


class IOHandler:
    """
    Handle file I/O and formatted output.
    """

    # INPUT METHODS
    @staticmethod
    def read_query_from_input():
        """
        Read query from user input (interactive mode).
        Returns:
            Query object or None if invalid
        """
        try:
            src = input("Source: ").strip()
            dest = input("Destination: ").strip()

            hour_input = input("Hour (0-23, default=0): ").strip()
            hour = int(hour_input) if hour_input else 0

            avoid_nodes_input = input("Avoid nodes (comma-separated): ").strip()
            avoid_nodes = [n.strip() for n in avoid_nodes_input.split(LIST_SEPARATOR) if n.strip()] if avoid_nodes_input else []

            avoid_edges_input = input("Avoid edges (e.g. (1,2),(3,4)): ").strip()
            avoid_edges = IOHandler._parse_edges(avoid_edges_input)

            return Query(src, dest, hour, avoid_nodes, avoid_edges)

        except Exception as e:
            print(f"{ERROR_INVALID_INPUT}: {e}")
            return None

    @staticmethod
    def read_query_from_file():
        """
        Read queries from file.

        Returns:
            List of Query objects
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
        Parse a query line.

        Format:
        source destination [hour] | avoid_nodes | avoid_edges
        """
        parts = [p.strip() for p in line.split(QUERY_SEPARATOR)]

        # --- Source, Destination, Hour ---
        src_dest = parts[0].split()
        if len(src_dest) < 2:
            raise ValueError("Invalid source/destination")

        source = src_dest[0]
        destination = src_dest[1]
        hour = int(src_dest[2]) if len(src_dest) > 2 else 0

        # --- Avoid nodes ---
        avoid_nodes = []
        if len(parts) > 1 and parts[1]:
            avoid_nodes = [
                n.strip()
                for n in parts[1].split(LIST_SEPARATOR)
                if n.strip()
            ]

        # --- Avoid edges ---
        avoid_edges = []
        if len(parts) > 2 and parts[2]:
            avoid_edges = IOHandler._parse_edges(parts[2])

        return Query(source, destination, hour, avoid_nodes, avoid_edges)

    @staticmethod
    def _parse_edges(edge_string):
        """
        Parse edge list: (1,2),(3,4)
        """
        edges = []
        if not edge_string:
            return edges

        raw_edges = edge_string.split("),")

        for edge in raw_edges:
            edge = edge.replace("(", "").replace(")", "").strip()
            if not edge:
                continue

            try:
                u, v = edge.split(",")
                edges.append((u.strip(), v.strip()))
            except ValueError:
                # Ignore malformed edges safely
                continue

        return edges

    # OUTPUT METHODS
    @staticmethod
    def write_result_to_console(path, show_separator=True, verbose=False):
        print(IOHandler.format_result(path, verbose))
        if show_separator:
            print("-" * 50)

    @staticmethod
    def write_result_to_file(path, filepath=RESULT_FILE):
        try:
            os.makedirs(os.path.dirname(filepath), exist_ok=True)

            with open(filepath, "a") as f:
                f.write(IOHandler.format_result(path) + "\n")

        except Exception as e:
            print(f"{ERROR_FILE_WRITE}: {e}")

    @staticmethod
    def format_result(path, verbose=False):
        if not path:
            return NO_PATH_MESSAGE

        path_str = PATH_SEPARATOR.join(map(str, path.nodes))

        result = (
            f"Route: {path_str}\n"
            f"Distance: {path.total_distance:.2f} meters\n"
            f"Travel Time: {path.total_travel_time:.2f} minutes"
        )

        if verbose:
            result += (
                f"\nOptimization: {path.optimization_type}"
                f"\nNodes count: {len(path.nodes)}"
            )

        return result