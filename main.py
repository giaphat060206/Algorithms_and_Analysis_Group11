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
        print(f"Loading graph from {graph_file}...")
        graph = DataLoader.load_graph(graph_file)
        print(f"Loaded graph with {graph.get_node_count()} nodes and {graph.get_edge_count()} edges.")
    else:
        print(f"Generating new graph with {DEFAULT_NUM_NODES} nodes...")
        graph = GraphGenerator.generate_graph(DEFAULT_NUM_NODES, DEFAULT_EDGES_PER_NODE)
        print(f"Generated graph with {graph.get_node_count()} nodes and {graph.get_edge_count()} edges.")
    
    return graph

def interactive_mode(query_processor):
    """
    Run interactive mode where user inputs queries manually.
    
    Args:
        query_processor: QueryProcessor instance
    """
    print("\n=== Smart Path Finder - Interactive Mode ===")
    print("Enter queries in format: source destination | avoid_nodes | avoid_edges")
    print("Example: 1 5 | 2,3 | (1,2),(3,4)")
    print("Type 'quit' or 'exit' to end.\n")
    
    while True:
        try:
            # Prompt for source and destination
            src_input = input("Enter source node: ").strip()
            if src_input.lower() in ['quit', 'exit']:
                break
            
            dest_input = input("Enter destination node: ").strip()
            if dest_input.lower() in ['quit', 'exit']:
                break
            
            # Prompt for hour
            hour_input = input("Enter hour (0-23, default 0): ").strip()
            hour = int(hour_input) if hour_input else 0
            
            # Prompt for avoid nodes
            avoid_nodes_input = input("Enter nodes to avoid (comma-separated, optional): ").strip()
            avoid_nodes = [n.strip() for n in avoid_nodes_input.split(',')] if avoid_nodes_input else []
            
            # Prompt for avoid edges
            avoid_edges_input = input("Enter edges to avoid (format: (u,v),(x,y), optional): ").strip()
            avoid_edges = []
            if avoid_edges_input:
                edges_raw = avoid_edges_input.split('),')
                for edge in edges_raw:
                    edge = edge.replace('(', '').replace(')', '').strip()
                    if edge:
                        u, v = edge.split(',')
                        avoid_edges.append((u.strip(), v.strip()))
            
            # Create query
            query = Query(src_input, dest_input, hour, avoid_nodes, avoid_edges)
            
            # Process query
            result = query_processor.process_query(query)
            
            # Display result
            print("\n" + "="*50)
            if not result['valid']:
                print(f"❌ Error: {result['error']}")
            else:
                if result['distance_path']:
                    print("📏 Shortest Distance Path:")
                    IOHandler.write_result_to_console(result['distance_path'], show_separator=False)
                if result['time_path']:
                    print("⏱️  Shortest Time Path:")
                    IOHandler.write_result_to_console(result['time_path'], show_separator=False)
                if not result['distance_path'] and not result['time_path']:
                    print(f"❌ {result['error']}")
            print("="*50 + "\n")
            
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
        print(f"🔍 Query {i}:")
        if not result['valid']:
            print(f"  ❌ Error: {result['error']}")
        else:
            if result['distance_path']:
                print("  📏 Shortest Distance Path:")
                print("  " + IOHandler.format_result(result['distance_path']).replace('\n', '\n  ').rstrip())
            if result['time_path']:
                print("  ⏱️  Shortest Time Path:")
                print("  " + IOHandler.format_result(result['time_path']).replace('\n', '\n  ').rstrip())
            if not result['distance_path'] and not result['time_path']:
                print(f"  ❌ {result['error']}")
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
