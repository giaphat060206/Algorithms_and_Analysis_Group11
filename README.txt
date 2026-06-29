================================================================================
SMART PATH FINDER - README
================================================================================

PROJECT: Algorithms & Analysis 2026A - Undergraduate Project
IMPLEMENTATION: Python Pathfinding System with Distance & Time Optimization

================================================================================
0. QUICK START GUIDE (GETTING STARTED FAST)
================================================================================

Step 1: Open your terminal and navigate to this folder.
Step 2: Run the program immediately with:
       $ python main.py

Step 3: Follow the on-screen prompts:
       - Source: Where you start (e.g., 0)
       - Destination: Where you want to go (e.g., 100)
       - Hour: The time of day (affects traffic/speed)
       - Avoidance: Block specific roads or locations

Step 4: View the results! The system shows both the shortest route (distance) 
       and the fastest route (time) side-by-side.

================================================================================
1. SETUP INSTRUCTIONS
================================================================================

SYSTEM REQUIREMENTS:
- Python 3.7 or higher
- No external libraries required (all built-in)
- Windows/Linux/macOS compatible

INSTALLATION STEPS:
1. Extract the project folder
2. Navigate to the project directory
3. No additional setup required - all code is self-contained

VERIFY INSTALLATION:
- Run: python main.py
- Should display interactive mode welcome message

================================================================================
2. HOW TO RUN
================================================================================

INTERACTIVE MODE (default):
$ python main.py

This launches interactive mode where you can input queries one at a time.
The system will guide you through each input with examples.

BATCH MODE:
$ python main.py --batch

Processes multiple queries from data/queries.txt in sequence. 
This is the fastest way to test many scenarios at once.

LOAD CUSTOM GRAPH:
$ python main.py --graph <path_to_graph_file>

Loads a pre-generated graph from a file instead of generating a new one.
If no graph is specified, the system automatically generates a 4,900-node 
grid to ensure you have a road network to test on.

AVAILABLE GRAPH FILES:
- data/graphs/graph_100.txt     # 100 nodes (fast)
- data/graphs/graph_961.txt    # 961 nodes (medium; 31×31 grid)
- data/graphs/graph_4900.txt    # 4,900 nodes (large; 70×70 grid)
- data/graphs/graph_10000.txt   # 10,000 nodes (very large; 100×100 grid)

CUSTOM GRAPH SIZE OPTIONS:
If you want a graph with a different size, there are two ways to do it:

1. Change the default graph size used by interactive mode
   - Edit `utils/constants.py`
   - Update `DEFAULT_NUM_NODES`
   - Use a perfect square value such as 100, 961, 4900, 10000, or any other square number
   - Example:
     `DEFAULT_NUM_NODES = 10000`

2. Add a new benchmark graph size
   - Edit `data/generate_benchmarks.py`
   - Add your new size to `BENCHMARK_SIZES`
   - Make sure the new value is a perfect square
   - Example:
     `(40000, "Extra Large (stress testing)")`

Important note:
- The graph generator only accepts perfect square node counts because it builds a square grid
- If you want the graph to be in a more readable format with indent, go to generate_benchmarks.py, at line 106, change the indent to 2: 
```
DataLoader.save_graph(graph, filepath, indent=None) # change from "None" to 2
```


EXAMPLES:
$ python main.py                              # Interactive with generated 4900-node graph
$ python main.py --batch                      # Batch mode with generated graph
$ python main.py --graph data/graphs/graph_100.txt    # Interactive with 100-node graph
$ python main.py --graph data/graphs/graph_4900.txt   # Interactive with 4900-node graph

================================================================================
3. INPUT FORMAT & PARAMETERS
================================================================================

What do these inputs mean?

• SOURCE & DESTINATION: 
  The starting and ending node IDs. IDs range from 0 to [Node Count - 1].

• HOUR OF DAY (0-23): 
  The time your journey begins. The system simulates rush hours (e.g., 7 AM, 5 PM) 
  where travel times on certain roads are significantly higher.

• NODES TO AVOID: 
  IDs of locations you want to skip entirely. The algorithm will find a 
  detour that does not pass through these points.

• EDGES TO AVOID: 
  Specific road segments you want to block. Format: (node1,node2).

--------------------------------------------------------------------------------
INTERACTIVE MODE - Prompts:

The program guides you with examples:
Source node ID (0-4899) [Example: 10]: 1
Destination node ID (0-4899) [Example: 50]: 100
Hour (0-23) [Example: 8, Default: 0]: 8
Nodes to avoid (comma-separated IDs) [Example: 2,5,15] or leave blank: 50,60
Edges to avoid [Example: (5,10),(20,25)] or leave blank: (50,51)

--------------------------------------------------------------------------------
BATCH MODE (data/queries.txt):

To run many queries at once, edit data/queries.txt. The file uses a pipe-delimited
format and may include comment or section header lines.

FORMAT:
source destination [hour] | avoid_nodes | avoid_edges

EXAMPLE queries.txt:
# Format:
# source destination | avoid_nodes | avoid_edges

1. Basic query (no constraints)
1 2 | |

2. Avoid one node
1 4 | 3 |

3. Avoid one edge
1 6 | | (2,3)

4. Avoid both nodes and edges
2 5 | 3,4 | (2,3),(4,5)

================================================================================
4. OUTPUT DESCRIPTION
================================================================================

GENERAL OUTPUT STRUCTURE:

For each query, the system returns TWO paths:

PATH 1: SHORTEST DISTANCE PATH
Optimizes to minimize total distance regardless of time.
Uses accumulated hour model: starts at given hour, updates as time passes.

PATH 2: FASTEST TIME PATH  
Optimizes to minimize total travel time considering traffic patterns.
Uses accumulated hour model: reflects realistic traffic changes during journey.

DETAILED OUTPUT FORMAT:

===================================================
Shortest Distance Path (minimizes distance):
Optimization: Distance
Hour Model: Accumulated (starting at provided hour, time accumulates with each leg)
Path: 1 -> 2 -> 3 -> 4
Total Distance: 542.50 units
Total Travel Time: 89.25 minutes

Fastest Time Path (minimizes realistic travel time):
Optimization: Time
Hour Model: Accumulated (starting at provided hour, time accumulates with each leg)
Path: 1 -> 5 -> 3 -> 4
Total Distance: 612.30 units
Total Travel Time: 78.50 minutes
===================================================

OUTPUT FIELDS EXPLAINED:

- Optimization: Shows which metric was optimized (Distance or Time)
- Hour Model: Explains how hours are calculated
  * Accumulated: Hour changes as you travel (realistic)
    - If you start at 8:00 AM and leg takes 30 min, next leg evaluates at 8:30 AM
- Path: Sequence of nodes from source to destination
- Total Distance: Sum of all edge distances (units)
- Total Travel Time: Sum of all edge travel times (minutes)

EDGE CASES:

If source == destination:
- Returns single-node path with 0 distance and 0 time

If no path exists:
- Shows error message indicating destination unreachable
- May happen with blocking constraints or disconnected graph

If invalid input:
- Shows error and prompts again

BATCH MODE OUTPUT:

========================================================================
Query 1:
  Shortest Distance Path (minimizes distance):
  Optimization: Distance
  Path: 1 -> 2 -> 3
  Total Distance: 100.50 units
  Total Travel Time: 45.00 minutes

  Fastest Time Path (minimizes realistic travel time):
  Optimization: Time
  Path: 1 -> 5 -> 3
  Total Distance: 120.00 units
  Total Travel Time: 40.00 minutes

------------------------------------------------------------------------
Query 2:
  ...
------------------------------------------------------------------------
========================================================================

================================================================================
5. PROGRAM FEATURES
================================================================================

GRAPH GENERATION:
- Generates 4900-node grid graph (70×70 perfect square)
- Simulates realistic road network with:
  * 25% edge removal probability (creates sparse areas)
  * 15% highway probability (faster roads)
- Each edge has distance and 24 hourly travel times
- Hourly times vary to simulate rush hour effects

PATHFINDING ALGORITHMS:
- Dijkstra's algorithm with flexible weight functions
- Distance-optimized version (minimizes total distance)
- Time-optimized version (minimizes realistic travel time)
- Both use accumulated hour model for realism
- `QueryProcessor.process_query(query, include_original=False)` skips baseline path
  computation unless comparison output is needed. Set `include_original=True` to
  populate `original_distance_path` and `original_time_path`.
Note: `QueryProcessor.process_query(query, include_original=False)` does not compute
unconstrained baseline paths by default to avoid extra work; set `include_original=True`
when you want `original_distance_path` and `original_time_path` returned for comparison.

CONSTRAINTS:
- Avoid specific nodes (blocks all paths through that node)
- Avoid specific edges (blocks individual roads)
- Unlimited number of constraints supported
- Gracefully handles infeasible constraints

DYNAMIC VALIDATION:
- Shows actual node ID ranges in prompts
- Validates input before processing
- Prevents invalid node/hour values

PERFORMANCE:
- Handles graphs up to 10,000 nodes
- Sub-second queries for small/medium graphs
- Scalable to large graphs with minor slowdown

================================================================================
6. TESTING & EVALUATION
================================================================================

UNIT TESTS:
- Install pytest package with 
$ pip install pytest
- Run: 
$ python -m pytest tests/
 - 57 comprehensive tests covering:
  * Basic pathfinding
  * Constraint handling
  * Edge cases
  * Hour variations
- Or if you want to test individual file (for example, test_algorithms.py):
$ python -m pytest tests/<test_file.py>
- For example, with test_algorithms.py:
$ python -m pytest tests/test_algorithms.py

PERFORMANCE EVALUATION:
- Run: python evaluation/evaluation_runner.py
- Tests system across scenarios:
  * Small graphs (100 nodes)
  * Medium graphs (1000 nodes)
  * Large graphs (5000-10000 nodes)
- Generates: evaluation_results.json, evaluation_report.txt

================================================================================
7. TECHNICAL DETAILS
================================================================================

DATA STRUCTURES:
- Graph: Adjacency list representation
  * Dict of node_id -> list of neighbors
  * Each neighbor: (neighbor_id, distance, [hourly_times])
- Priority Queue: Custom MinHeap implementation
  * Used by Dijkstra's algorithm
- Path: Object containing nodes, distance, time, optimization type

ALGORITHMS:
- Dijkstra's Algorithm
  * Parameterized weight function for distance vs time
  * Time complexity: O((V+E) log V) with MinHeap
  * Space complexity: O(V)

HOUR MODELS:
- Accumulated Hours (both paths):
  * Start at query hour
  * Hours update as you travel
  * Hour = hour + travel_time for each leg
  * Wraps around: if hour reaches 24+, use modulo 24
  * Reflects realistic changing traffic conditions

================================================================================
8. PROJECT STRUCTURE
================================================================================

algorithms/
  └── pathfinder.py - Dijkstra implementation
core/
  ├── graph.py - Graph data structure
  └── path.py - Path representation
data/
  ├── graph_generator.py - Graph generation
  ├── generate_benchmarks.py - Script for graph generation
  ├── data_loader.py - Graph I/O
  └── queries.txt - Sample batch queries
query/
  ├── __init__.py - Package marker
  ├── query.py - Query representation
  ├── query_processor.py - Query processing
  └── test_cases.py - Scenario definitions for examples and evaluation
utils/
  ├── constants.py - Configuration
  ├── helpers.py - MinHeap implementation
  └── io_handler.py - I/O & formatting
evaluation/
  ├── __init__.py - Package marker
  ├── analyze_results.py - Result analysis
  ├── evaluation_runner.py - Benchmarking
  ├── export_results_to_csv.py - CSV export helper
  ├── performance_tester.py - Performance measurement
  └── test_cases.py - Scenario definitions for evaluation scripts
tests/
  ├── __init__.py - Package marker
  ├── test_algorithms.py - Unit tests (22 tests)
  ├── test_edge_cases.py - Integration and edge case tests
  ├── test_evaluation.py - Evaluation runner script
  ├── test_examples.py - Example usage script
  ├── test_graph.py - Graph data structure tests
  ├── test_quick.py - Quick evaluation script
  ├── test_queries.py - Query tests
  └── test_time_dependent.py - Time-dependent pathfinding test
main.py - Entry point
README.txt - This file

================================================================================
9. DEMO VIDEO
================================================================================

Link: https://rmiteduau-my.sharepoint.com/:v:/g/personal/s4106116_rmit_edu_vn/IQB7iy8kSChMQacjCYJNH4MDAcgyZIbVBmFHTfUpW0PIC8Y?e=PanVwd

================================================================================
10. TROUBLESHOOTING
================================================================================

ISSUE: ModuleNotFoundError when running
SOLUTION: Ensure you're in the project root directory

ISSUE: Graph takes long to generate
SOLUTION: 
- First run generates 4900-node graph (takes ~1-2 seconds)
- Subsequent runs use cached graph
- Use pre-generated graph files for faster startup:
  * python main.py --graph data/graphs/graph_100.txt (fastest)
  * python main.py --graph data/graphs/graph_961.txt (fast)
  * python main.py --graph data/graphs/graph_4900.txt (medium)
  * python main.py --graph data/graphs/graph_10000.txt (longest)

ISSUE: Invalid node range errors
SOLUTION: Check the displayed max_node_id (should be one less than node count)

ISSUE: Unicode encoding errors in evaluation
SOLUTION: Ensure terminal supports UTF-8 or run with: python evaluation/evaluation_runner.py > output.txt

================================================================================
11. CONTACT & SUPPORT
================================================================================

For questions or issues:
- Review this README for troubleshooting
- Check docs/ folder for technical documentation
- Run tests to verify installation: python tests/test_algorithms.py

================================================================================
END OF README
================================================================================

