"""
Smart Path Finder - Main entry point
This module serves as the command-line interface for the Smart Path Finder system.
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
from query.query import Query
from utils.io_handler import IOHandler
from utils.constants import DEFAULT_NUM_NODES, DEFAULT_EDGES_PER_NODE, QUERY_FILE

def initialize_graph(graph_file=None):
    """
    Initialize the graph by loading from file or generating a new one.
    
    Args:
        graph_file: Path to graph file (optional)
    
    Returns:
        Graph object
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
    Run interactive mode where user inputs queries manually.
    
    Args:
        query_processor: QueryProcessor instance
    """
    # Get graph info for validation message
    graph = query_processor.graph
    node_count = graph.get_node_count()
    max_node_id = node_count - 1
    edge_count = graph.get_edge_count()
    
    print("\n" + "="*80)
    print("                SMART PATH FINDER - INTERACTIVE MODE")
    print("="*80)
    print("Input Guide & Parameter Explanations:")
    print("  • Source & Destination : The start and end points of your journey.")
    print("  • Hour (0-23)          : Simulates traffic conditions (0=midnight, 8=rush hour).")
    print("  • Avoid Nodes          : Specific locations to completely bypass (e.g., accidents).")
    print("  • Avoid Edges          : Specific roads to block (e.g., construction).")
    print("\nCurrent Graph Status:")
    print(f"  Nodes: {node_count} (IDs: 0 to {max_node_id}) | Edges: {edge_count}")
    print("-" * 80)
    print("Type 'quit' or 'exit' at any prompt to return to menu.\n")
    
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
            
            # Process query
            result = query_processor.process_query(query)
            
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
        except Exception as e:
            print(f"Error processing query: {e}")
            print("Please try again.\n")

def batch_mode(query_processor):
    """
    Run batch mode processing queries from queries.txt.
    
    Args:
        query_processor: QueryProcessor instance
    """
    print("\n=== Smart Path Finder - Batch Mode ===")
    print(f"Processing queries from {QUERY_FILE}...\n")
    
    queries = IOHandler.read_query_from_file()
    if not queries:
        print(f"No valid queries found in {QUERY_FILE}")
        return
    
    # Convert dict queries to Query objects
    query_objects = []
    for q_dict in queries:
        try:
            query = Query(
                source=q_dict["source"],
                destination=q_dict["destination"],
                hour=0,  # Default hour, could be extended to parse from file
                avoid_nodes=q_dict["avoid_nodes"],
                avoid_edges=q_dict["avoid_edges"]
            )
            query_objects.append(query)
        except Exception as e:
            print(f"Error creating query from {q_dict}: {e}")
    
    results = query_processor.process_batch_queries(query_objects)
    
    print(f"Processed {len(results)} queries:\n")
    print("="*80)
    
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
        print("-"*60)
    
    print("="*80)
    print("Batch processing complete.")

def main():
    """
    Main function that:
    1. Parses command-line arguments
    2. Initializes the graph
    3. Runs interactive or batch mode
    """
    parser = argparse.ArgumentParser(description="Smart Path Finder - Find optimal paths in graphs")
    parser.add_argument('--batch', action='store_true', help='Run in batch mode (process queries.txt)')
    parser.add_argument('--graph', type=str, help='Path to graph file to load (optional)')
    
    args = parser.parse_args()
    
    # Initialize graph
    graph = initialize_graph(args.graph)
    
    # Initialize query processor
    query_processor = QueryProcessor(graph)
    
    # Run mode
    if args.batch:
        batch_mode(query_processor)
    else:
        interactive_mode(query_processor)

if __name__ == "__main__":
    main()
