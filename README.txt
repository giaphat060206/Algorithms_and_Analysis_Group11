================================================================================
SMART PATH FINDER - README
================================================================================

PROJECT: Algorithms & Analysis 2026A - Undergraduate Project
IMPLEMENTATION: Python Pathfinding System with Distance & Time Optimization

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

BATCH MODE:
$ python main.py --batch

Processes multiple queries from data/queries.txt in sequence.

LOAD CUSTOM GRAPH:
$ python main.py --graph <path_to_graph_file>

Loads a pre-generated graph from a file instead of generating new one.

AVAILABLE GRAPH FILES:
- data/graphs/graph_100.txt     # 100 nodes (fast)
- data/graphs/graph_1000.txt    # 1,000 nodes (medium)
- data/graphs/graph_5000.txt    # 5,000 nodes (large)
- data/graphs/graph_10000.txt   # 10,000 nodes (very large)

EXAMPLES:
$ python main.py                              # Interactive with generated 4900-node graph
$ python main.py --batch                      # Batch mode with generated graph
$ python main.py --graph data/graphs/graph_100.txt    # Interactive with 100-node graph
$ python main.py --graph data/graphs/graph_5000.txt   # Interactive with 5000-node graph

================================================================================
3. INPUT FORMAT
================================================================================

INTERACTIVE MODE - Prompted Fields:

The program will prompt you one field at a time:

Field 1: Source node ID (required)
- Enter an integer from 0 to {max_node_id}
- Example: 1

Field 2: Destination node ID (required)
- Enter an integer from 0 to {max_node_id}
- Example: 10

Field 3: Hour (optional, default=0)
- Enter an integer from 0 to 23
- Represents hour of day (0=midnight, 12=noon, 18=evening)
- Example: 8 (for 8:00 AM)

Field 4: Nodes to avoid (optional)
- Comma-separated list of node IDs
- Example: 2,5,15
- Leave blank if none to avoid

Field 5: Edges to avoid (optional)
- Format: (from_node,to_node) with multiple pairs separated by commas
- Example: (5,10),(20,25),(100,200)
- Meaning: Blocks edge 5→10, edge 20→25, and edge 100→200
- Unlimited number of edges can be blocked
- Leave blank if none to avoid

SPECIAL COMMANDS:
- Type 'quit' or 'exit' at any prompt to exit the program

EXAMPLE INTERACTIVE SESSION:
---
Source node ID (0-4899): 1
Destination node ID (0-4899): 100
Hour (0-23, default=0): 8
Nodes to avoid (comma-separated integers 0-4899, or leave blank): 50,60
Edges to avoid (unlimited, e.g., (5,10) or (5,10),(20,25),(100,200), or leave blank): (50,51)
---

BATCH MODE (data/queries.txt):

File format: JSON-like query objects
Structure: Each query on a line or as JSON object with keys:
- source: node ID (integer)
- destination: node ID (integer)
- hour: hour of day 0-23 (optional, default=0)
- avoid_nodes: comma-separated list or array
- avoid_edges: list of [from,to] pairs

EXAMPLE queries.txt:
---
{"source": 1, "destination": 10, "hour": 0, "avoid_nodes": [], "avoid_edges": []}
{"source": 1, "destination": 4, "hour": 0, "avoid_nodes": [], "avoid_edges": []}
{"source": 2, "destination": 5, "hour": 0, "avoid_nodes": [], "avoid_edges": []}
---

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
  * 40% edge removal probability (creates sparse areas)
  * 15% highway probability (faster roads)
- Each edge has distance and 24 hourly travel times
- Hourly times vary to simulate rush hour effects

PATHFINDING ALGORITHMS:
- Dijkstra's algorithm with flexible weight functions
- Distance-optimized version (minimizes total distance)
- Time-optimized version (minimizes realistic travel time)
- Both use accumulated hour model for realism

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
- Run: python -m pytest tests/
- Or: python tests/test_algorithms.py
- 22 comprehensive tests covering:
  * Basic pathfinding
  * Constraint handling
  * Edge cases
  * Hour variations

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
  ├── data_loader.py - Graph I/O
  └── queries.txt - Sample batch queries
query/
  ├── query.py - Query representation
  └── query_processor.py - Query processing
utils/
  ├── constants.py - Configuration
  ├── helpers.py - MinHeap implementation
  └── io_handler.py - I/O & formatting
evaluation/
  ├── evaluation_runner.py - Benchmarking
  └── performance_tester.py - Performance measurement
tests/
  ├── test_algorithms.py - Unit tests (22 tests)
  └── test_queries.py - Query tests
main.py - Entry point
README.txt - This file

================================================================================
9. DEMO VIDEO
================================================================================

Link: [INSERT ONEDRIVE/YOUTUBE LINK HERE]

The demo video shows:
1. Environment setup and program launch
2. Running queries in interactive mode
3. Example queries with different hours and constraints
4. Batch mode execution
5. Performance evaluation results
6. All group members appear in the video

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
  * python main.py --graph data/graphs/graph_1000.txt (fast)
  * python main.py --graph data/graphs/graph_5000.txt (medium)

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

