"""
Generate benchmark graphs of various sizes for testing and evaluation.

This script generates 4 test graphs:
- graphs/graph_100.txt: 100 nodes (10×10 grid)
- graphs/graph_961.txt: 961 nodes (31×31 grid)
- graphs/graph_4900.txt: 4,900 nodes (70×70 grid)
- graphs/graph_10000.txt: 10,000 nodes (100×100 grid)

Note: Grid-based generation uses perfect square node counts (n = grid_size²).
For non-perfect squares, actual node count = floor(sqrt(n))²

Each graph uses:
- Grid-based topology (realistic road networks)
- Orthogonal edges (4-connected)
- 40% edge removal (for sparsity)
- 15% highways (fast routes)
- Bidirectional edges (roads go both ways)
- Connectivity validation (all nodes reachable)

Usage:
    python generate_benchmarks.py

Output:
    data/graphs/graph_100.txt (small test)
    data/graphs/graph_961.txt (integration test)
    data/graphs/graph_4900.txt (performance test)
    data/graphs/graph_10000.txt (full scale evaluation)
"""

import os
import sys
import time

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data.graph_generator import GraphGenerator
from data.data_loader import DataLoader
from utils.constants import GRID_EDGE_REMOVAL_PROB, GRID_HIGHWAY_PROB

# Test graph sizes - all must be perfect squares (n = grid_size²)
BENCHMARK_SIZES = [
    (100, "Small (unit testing)"),        # 10×10
    (961, "Medium (integration testing)"), # 31×31
    (4900, "Large (performance testing)"), # 70×70
    (10000, "Very Large (full evaluation)") # 100×100
]

DATA_DIR = "data/graphs"

def format_file_size(bytes_size):
    """Format byte size to human-readable string."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes_size < 1024:
            return f"{bytes_size:.1f} {unit}"
        bytes_size /= 1024
    return f"{bytes_size:.1f} TB"

def generate_and_save_benchmark(num_nodes, description):
    """
    Generate a benchmark graph and save it to file.
    
    Args:
        num_nodes: Number of nodes to generate
        description: Description of the graph (for output)
    
    Returns:
        Tuple of (success: bool, file_path: str, stats: dict)
    """
    print(f"\n{'='*70}")
    print(f"Generating {description} graph ({num_nodes:,} nodes)")
    print(f"{'='*70}")
    
    try:
        # Generate graph
        print(f"  [1/4] Creating graph structure...", end=" ", flush=True)
        start_time = time.time()
        graph = GraphGenerator.generate_graph(
            num_nodes,
            edge_removal_prob=GRID_EDGE_REMOVAL_PROB,
            highway_prob=GRID_HIGHWAY_PROB
        )
        generation_time = time.time() - start_time
        print(f"✓ ({generation_time:.2f}s)")
        
        # Validate connectivity
        print(f"  [2/4] Validating connectivity...", end=" ", flush=True)
        is_connected, reachable, total = GraphGenerator.validate_graph(graph)
        status = "✓" if is_connected else "✗"
        print(f"{status} ({reachable}/{total} nodes reachable)")
        
        if not is_connected:
            print(f"\n  WARNING: Graph has {total - reachable} isolated nodes!")
            print(f"  This could cause Dijkstra to fail for some queries.")
        
        # Analyze degree distribution
        print(f"  [2.5/4] Analyzing edge degree distribution...")
        GraphGenerator.print_degree_analysis(graph, f"Degree Distribution - {description}")
        
        # Save to file
        filepath = os.path.join(DATA_DIR, f"graph_{num_nodes}.txt")
        print(f"  [3/4] Saving to {filepath}...", end=" ", flush=True)
        
        save_start = time.time()
        DataLoader.save_graph(graph, filepath, indent=None)  # Compact format
        save_time = time.time() - save_start
        print(f"✓ ({save_time:.2f}s)")
        
        # Load and verify round-trip
        print(f"  [4/4] Verifying save/load round-trip...", end=" ", flush=True)
        loaded_graph = DataLoader.load_graph(filepath)
        
        if (loaded_graph.get_node_count() == graph.get_node_count() and
            loaded_graph.get_edge_count() == graph.get_edge_count()):
            print(f"✓")
        else:
            print(f"✗ MISMATCH!")
            return False, filepath, None
        
        # Collect statistics
        file_size = os.path.getsize(filepath)
        stats = {
            'num_nodes': graph.get_node_count(),
            'num_edges': graph.get_edge_count(),
            'edges_per_node': graph.get_edge_count() / max(graph.get_node_count(), 1),
            'is_connected': is_connected,
            'generation_time': generation_time,
            'save_time': save_time,
            'file_size': file_size,
            'file_size_human': format_file_size(file_size)
        }
        
        # Print summary
        print(f"\n  Summary:")
        print(f"    Nodes:           {stats['num_nodes']:,}")
        print(f"    Edges:           {stats['num_edges']:,}")
        print(f"    Edges/Node:      {stats['edges_per_node']:.2f}")
        print(f"    Connected:       {'Yes ✓' if is_connected else 'No ✗'}")
        print(f"    Generation:      {stats['generation_time']:.2f}s")
        print(f"    File Size:       {stats['file_size_human']}")
        
        return True, filepath, stats
        
    except Exception as e:
        print(f"✗ ERROR")
        print(f"\n  Exception: {str(e)}")
        return False, "", None

def main():
    """Generate all benchmark graphs."""
    print("\n" + "="*70)
    print("BENCHMARK GRAPH GENERATION")
    print("="*70)
    print(f"Settings:")
    print(f"  Edge Removal Probability: {GRID_EDGE_REMOVAL_PROB*100:.0f}%")
    print(f"  Highway Probability:      {GRID_HIGHWAY_PROB*100:.0f}%")
    print(f"  Grid Topology:            Yes (orthogonal 4-connected)")
    print(f"  Bidirectional Edges:      Yes (roads go both ways)")
    
    # Ensure output directory exists
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        print(f"\n  Created directory: {DATA_DIR}")
    
    results = []
    start_time = time.time()
    
    # Generate each benchmark
    for num_nodes, description in BENCHMARK_SIZES:
        success, filepath, stats = generate_and_save_benchmark(num_nodes, description)
        results.append({
            'num_nodes': num_nodes,
            'description': description,
            'success': success,
            'filepath': filepath,
            'stats': stats
        })
    
    total_time = time.time() - start_time
    
    # Final summary
    print(f"\n{'='*70}")
    print("GENERATION COMPLETE")
    print(f"{'='*70}")
    
    successful = sum(1 for r in results if r['success'])
    print(f"\nResults: {successful}/{len(BENCHMARK_SIZES)} graphs generated successfully")
    
    if successful == len(BENCHMARK_SIZES):
        print(f"\n✓ All benchmark graphs ready for evaluation!")
        print(f"  Total time: {total_time:.2f}s")
        print(f"\n  Generated files:")
        for result in results:
            if result['success']:
                size_human = result['stats']['file_size_human']
                print(f"    - {result['filepath']} ({size_human})")
    else:
        print(f"\n✗ Some graphs failed to generate. See errors above.")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
