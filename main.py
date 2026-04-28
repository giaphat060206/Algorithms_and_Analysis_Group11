"""
Smart Path Finder - Main entry point
"""

import argparse
import sys
import os

# Add paths for imports
sys.path.insert(0, os.path.dirname(__file__))

from core.graph import Graph
from data.graph_generator import GraphGenerator
from data.data_loader import DataLoader
from query.query_processor import QueryProcessor
from utils.io_handler import IOHandler
from utils.constants import DEFAULT_NUM_NODES, DEFAULT_EDGES_PER_NODE, QUERY_FILE, RESULT_FILE


def initialize_graph(graph_file=None, num_nodes=DEFAULT_NUM_NODES):
    """
    Initialize the graph by loading from file or generating a new one.
    """
    if graph_file and os.path.exists(graph_file):
        print(f"Loading graph from {graph_file}...")
        graph = DataLoader.load_graph(graph_file)
    else:
        print(f"Generating graph with {num_nodes} nodes...")
        graph = GraphGenerator.generate_graph(
            num_nodes=num_nodes,
            edges_per_node=DEFAULT_EDGES_PER_NODE
        )

    print(f"Graph ready: {graph.get_node_count()} nodes, {graph.get_edge_count()} edges")
    return graph


def interactive_mode(query_processor):
    """
    Interactive CLI mode.
    """
    print("\n=== Interactive Mode ===")
    print("Enter queries or type 'exit' to quit.\n")

    while True:
        query = IOHandler.read_query_from_input()

        if query is None:
            continue

        # Exit condition
        if str(query.source).lower() in ['exit', 'quit']:
            break

        result = query_processor.process_query(query)

        print("\n" + "=" * 50)

        if not result['valid']:
            print(f"Error: {result['error']}")
        else:
            if result['distance_path']:
                print("Shortest Distance Path:")
                IOHandler.write_result_to_console(result['distance_path'], False)
                print()

            if result['time_path']:
                print("Fastest Time Path:")
                IOHandler.write_result_to_console(result['time_path'], False)
                print()

            if not result['distance_path'] and not result['time_path']:
                print(f"No path found: {result['error']}")

        print("=" * 50 + "\n")


def batch_mode(query_processor):
    """
    Batch processing mode.
    """
    print("\n=== Batch Mode ===")
    print(f"Reading from {QUERY_FILE}...\n")

    queries = IOHandler.read_query_from_file()

    if not queries:
        print("No valid queries found.")
        return

    # Clear previous results file (for 10k nodes test)
    open(RESULT_FILE, "w").close()

    results = query_processor.process_batch_queries(queries)

    print(f"Processed {len(results)} queries\n")
    print("=" * 80)

    for i, result in enumerate(results, 1):
        print(f"Query {i}:")

        if not result['valid']:
            print(f"  Error: {result['error']}")
        else:
            if result['distance_path']:
                print("  Shortest Distance Path:")
                formatted = IOHandler.format_result(result['distance_path'])
                print("  " + formatted.replace("\n", "\n  "))
                IOHandler.write_result_to_file(result['distance_path'])  # 10k nodes test
                print()

            if result['time_path']:
                print("  Fastest Time Path:")
                formatted = IOHandler.format_result(result['time_path'])
                print("  " + formatted.replace("\n", "\n  "))
                IOHandler.write_result_to_file(result['time_path'])  # 10k nodes test
                print()

            if not result['distance_path'] and not result['time_path']:
                print(f"  No path found: {result['error']}")

        print("-" * 60)

    print("=" * 80)
    print(f"Results written to {RESULT_FILE}")  # 10k nodes test
    print("Batch processing complete.")


def main():
    parser = argparse.ArgumentParser(description="Smart Path Finder")
    parser.add_argument('--batch', action='store_true', help='Run batch mode')
    parser.add_argument('--graph', type=str, help='Load graph from file')

    # Support large graph testing (e.g. 10,000 nodes)
    parser.add_argument('--nodes', type=int, help='Number of nodes to generate')

    args = parser.parse_args()

    num_nodes = args.nodes if args.nodes else DEFAULT_NUM_NODES

    graph = initialize_graph(args.graph, num_nodes)
    query_processor = QueryProcessor(graph)

    if args.batch:
        batch_mode(query_processor)
    else:
        interactive_mode(query_processor)


if __name__ == "__main__":
    main()