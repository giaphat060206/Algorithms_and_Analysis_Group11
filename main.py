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
from query.query import Query
from query.query_processor import QueryProcessor
from utils.io_handler import IOHandler
from utils.constants import DEFAULT_NUM_NODES, DEFAULT_EDGES_PER_NODE, QUERY_FILE


def initialize_graph(graph_file=None):
    """
    Initialize the graph by loading from file or generating a new one.
    """
    if graph_file and os.path.exists(graph_file):
        print(f"[*] Process: Loading existing graph data from '{graph_file}'...")
        graph = DataLoader.load_graph(graph_file)
        print(f"[+] Success: Loaded graph with {graph.get_node_count()} nodes and {graph.get_edge_count()} edges.")
    else:
        # Explain why we are generating a new graph
        reason = "No graph file provided" if not graph_file else f"File '{graph_file}' not found"
        print(f"[*] Process: {reason}. Generating a new synthetic graph...")
        print(f"[*] Action: Creating a {DEFAULT_NUM_NODES}-node grid network with realistic traffic variations...")
        
        graph = GraphGenerator.generate_graph(
            num_nodes=DEFAULT_NUM_NODES,
            edges_per_node=DEFAULT_EDGES_PER_NODE
        )
        print(f"[+] Success: New graph generated ({graph.get_node_count()} nodes, {graph.get_edge_count()} edges).")
    
    return graph


def interactive_mode(query_processor):
    """
    Interactive CLI mode.
    """
    graph_nodes = query_processor.graph.get_all_nodes()
    if not graph_nodes:
        print("Error: Graph is empty.")
        return

    graph = query_processor.graph
    node_count = graph.get_node_count()
    max_node_id = node_count - 1
    edge_count = graph.get_edge_count()

    print("\n=== Smart Path Finder - Interactive Mode ===")
    print("Enter path queries with the following fields (prompted one at a time):")
    print(f"  1. Source node ID (required) - integer from 0 to {max_node_id}")
    print(f"  2. Destination node ID (required) - integer from 0 to {max_node_id}")
    print(f"  3. Hour of day (optional, default=0) - integer from 0 to 23")
    print(f"  4. Nodes to avoid (optional) - comma-separated integers, e.g., 2,3,5 (max {max_node_id})")
    print(f"  5. Edges to avoid (optional) - specify edges as (from_node,to_node)")
    print(f"     Single edge: (5,10) blocks 5→10")
    print(f"     Multiple edges: (5,10),(20,25),(100,200) blocks 5→10, 20→25, and 100→200")
    print(f"\nCurrent graph: {node_count} nodes, {edge_count} edges")
    print("Type 'quit' or 'exit' at any prompt to end.\n")

    while True:
        try:
            # Read query interactively via IOHandler
            query_dict = IOHandler.read_interactive_query(max_node_id)
            if query_dict is None:
                break
                
            # Create query
            query = Query(
                query_dict['source'], 
                query_dict['destination'], 
                query_dict['hour'], 
                query_dict['avoid_nodes'], 
                query_dict['avoid_edges']
            )
            
            # Process query (compute original baselines only if user supplied constraints)
            include_original = bool(query.avoid_nodes) or bool(query.avoid_edges)
            result = query_processor.process_query(query, include_original=include_original)
            
            # Display result
            print("\n" + "="*80)
            if not result['valid']:
                print(f"Error: {result['error']}")
            else:
                has_constraints = result['has_constraints']
                # Check if avoided items are actually in the original path
                has_impact = bool(result['avoided_nodes_in_path']) or bool(result['avoided_edges_in_path'])
                show_comparison = has_constraints and has_impact
                
                # Show original paths ONLY if constraints have impact
                if show_comparison and (result['original_distance_path'] or result['original_time_path']):
                    print("ORIGINAL ROUTE (without any constraints):")
                    print("-" * 80)
                    if result['original_distance_path']:
                        print("Shortest Distance Path:")
                        print(IOHandler.format_path_with_red_highlights(
                            result['original_distance_path'],
                            result['distance_avoided_nodes_in_path'],
                            result['distance_avoided_edges_in_path']
                        ))
                        print()
                    if result['original_time_path']:
                        print("Fastest Time Path:")
                        print(IOHandler.format_path_with_red_highlights(
                            result['original_time_path'],
                            result['time_avoided_nodes_in_path'],
                            result['time_avoided_edges_in_path']
                        ))
                        print()
                    print()
                
                # Show modified paths label only if showing comparison
                if show_comparison:
                    print("MODIFIED ROUTE (with your constraints):")
                    print("-" * 80)
                
                if result['distance_path']:
                    print("Shortest Distance Path (minimizes distance):")
                    if show_comparison:
                        print(IOHandler.format_path_with_green_replacements(
                            result['distance_path'],
                            result['original_distance_path']
                        ))
                    else:
                        IOHandler.write_result_to_console(result['distance_path'], show_separator=False)
                    print()
                
                if result['time_path']:
                    print("Fastest Time Path (minimizes realistic travel time):")
                    if show_comparison:
                        print(IOHandler.format_path_with_green_replacements(
                            result['time_path'],
                            result['original_time_path']
                        ))
                    else:
                        IOHandler.write_result_to_console(result['time_path'], show_separator=False)
                    print()

                # Always show notes when avoided items were not part of the original route
                notes = []
                if result['avoided_nodes_not_in_path']:
                    nodes_str = ", ".join(map(str, sorted(result['avoided_nodes_not_in_path'])))
                    notes.append(f"Note: Node(s) to be avoided {nodes_str} was/were not in original path")
                if result['avoided_edges_not_in_path']:
                    edges_str = ", ".join([f"({u}, {v})" for u, v in sorted(result['avoided_edges_not_in_path'])])
                    notes.append(f"Note: Edge(s) to be avoided {edges_str} was/were not in original path")

                if notes:
                    print("-" * 80)
                    for note in notes:
                        print(note)
                
                if not result['distance_path'] and not result['time_path']:
                    print(f"No path found: {result['error']}")
            print("="*80 + "\n")
            
        except KeyboardInterrupt:
            print("\nExiting interactive mode...")
            break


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

    # Process each query and request original baselines per-query when constraints exist
    results = []
    for q in queries:
        include_original = bool(q.avoid_nodes) or bool(q.avoid_edges)
        results.append(query_processor.process_query(q, include_original=include_original))

    print(f"Processed {len(results)} queries\n")
    print("=" * 80)

    for i, result in enumerate(results, 1):
        print(f"Query {i}:")

        if not result['valid']:
            print(f"  Error: {result['error']}")
        else:
            has_constraints = result['has_constraints']
            # Check if avoided items are actually in the original path
            has_impact = bool(result['avoided_nodes_in_path']) or bool(result['avoided_edges_in_path'])
            show_comparison = has_constraints and has_impact
            
            # Show original paths ONLY if constraints have impact
            if show_comparison and (result['original_distance_path'] or result['original_time_path']):
                print("  ORIGINAL ROUTE (without any constraints):")
                if result['original_distance_path']:
                    print("    Shortest Distance Path:")
                    print("    " + IOHandler.format_path_with_red_highlights(
                        result['original_distance_path'],
                        result['distance_avoided_nodes_in_path'],
                        result['distance_avoided_edges_in_path']
                    ).replace('\n', '\n    ').rstrip())
                    print()
                if result['original_time_path']:
                    print("    Fastest Time Path:")
                    print("    " + IOHandler.format_path_with_red_highlights(
                        result['original_time_path'],
                        result['time_avoided_nodes_in_path'],
                        result['time_avoided_edges_in_path']
                    ).replace('\n', '\n    ').rstrip())
                    print()
                print()
            
            # Show modified paths label only if showing comparison
            if show_comparison:
                print("  MODIFIED ROUTE (with your constraints):")
            
            if result['distance_path']:
                print("  Shortest Distance Path (minimizes distance):")
                if show_comparison:
                    formatted = IOHandler.format_path_with_green_replacements(
                        result['distance_path'],
                        result['original_distance_path']
                    )
                    print("  " + formatted.replace('\n', '\n  ').rstrip())
                else:
                    print("  " + IOHandler.format_result(result['distance_path']).replace('\n', '\n  ').rstrip())
                print()
            
            if result['time_path']:
                print("  Fastest Time Path (minimizes realistic travel time):")
                if show_comparison:
                    formatted = IOHandler.format_path_with_green_replacements(
                        result['time_path'],
                        result['original_time_path']
                    )
                    print("  " + formatted.replace('\n', '\n  ').rstrip())
                else:
                    print("  " + IOHandler.format_result(result['time_path']).replace('\n', '\n  ').rstrip())
                print()

            # Always show notes when avoided items were not part of the original route
            notes = []
            if result['avoided_nodes_not_in_path']:
                nodes_str = ", ".join(map(str, sorted(result['avoided_nodes_not_in_path'])))
                notes.append(f"Note: Node(s) to be avoided {nodes_str} was/were not in original path")
            if result['avoided_edges_not_in_path']:
                edges_str = ", ".join([f"({u}, {v})" for u, v in sorted(result['avoided_edges_not_in_path'])])
                notes.append(f"Note: Edge(s) to be avoided {edges_str} was/were not in original path")

            if notes:
                for note in notes:
                    print(f"  {note}")
            
            if not result['distance_path'] and not result['time_path']:
                print(f"  No path found: {result['error']}")

        print("-" * 60)

    print("=" * 80)
    print("Batch processing complete.")


def main():
    parser = argparse.ArgumentParser(description="Smart Path Finder")
    parser.add_argument('--batch', action='store_true', help='Run batch mode')
    parser.add_argument('--graph', type=str, help='Load graph from file')

    args = parser.parse_args()

    graph = initialize_graph(args.graph)
    query_processor = QueryProcessor(graph)

    if args.batch:
        batch_mode(query_processor)
    else:
        interactive_mode(query_processor)


if __name__ == "__main__":
    main()